import os
import random
import logging
import asyncio
from zoneinfo import ZoneInfo

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from telegram import Bot, Update
from telegram.constants import ParseMode
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

from templates import generate, DAYTIME_TOPICS, expense_fuel, expense_meal, expense_other
from keep_alive import keep_alive

# ── Configuration ──────────────────────────────────────────────────────────────
BOT_TOKEN = "".join(ch for ch in os.environ["BOT_TOKEN"] if ch.isprintable() and ord(ch) > 31)
GROUP_CHAT_ID = -1004422014323
TZ = ZoneInfo("Europe/Istanbul")

FAKE_PROFILES = [
    "Baran Oglum",
    "Emre Acar",
    "Fatih Uçkan",
    "Baran Hancıoğlu",
    "Cemal Cankurt",
    "Yaşar Yüksek",
    "Muhcar Ataşehir",
    "Muhasebe Gülçin",
    "Avukat Mehmet",
    "Hatice Tezgelen",
    "Yücel Balçık",
    "Samet Belen",
    "Ahmet Keskin",
    "Muhammed Abdullah Vas",
    "Veysel Can",
]

# Key personnel who submit daily fuel + meal expenses
KEY_EXPENSE_PROFILES = [
    "Emre Acar",
    "Cemal Cankurt",
    "Yaşar Yüksek",
    "Baran Hancıoğlu",
    "Fatih Uçkan",
]

# Everyone else — occasional spontaneous transport / meal expenses
OTHER_EXPENSE_PROFILES = [p for p in FAKE_PROFILES if p not in KEY_EXPENSE_PROFILES]

logging.basicConfig(
    format="%(asctime)s  %(levelname)-8s  %(name)s — %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


# ── Helpers ────────────────────────────────────────────────────────────────────

async def send_as(bot: Bot, profile: str, text: str) -> None:
    msg = f"👤 <b>{profile}</b>:\n{text}"
    await bot.send_message(chat_id=GROUP_CHAT_ID, text=msg, parse_mode=ParseMode.HTML)
    logger.info("Sent as %-25s | %s", profile, text[:60])


def other_than(exclude: str) -> str:
    """Pick a random profile that is not `exclude`."""
    return random.choice([p for p in FAKE_PROFILES if p != exclude])


# ── Scheduled jobs ─────────────────────────────────────────────────────────────

async def job_morning_open(bot: Bot) -> None:
    """Emre Acar opens Ataşehir (08:30 + 0-15 min offset), then a teammate replies."""
    await asyncio.sleep(random.randint(0, 900))          # 0–15 min random offset

    await send_as(bot, "Emre Acar", generate("morning_open"))

    await asyncio.sleep(random.randint(120, 300))         # 2–5 min before reply

    responder = other_than("Emre Acar")
    await send_as(bot, responder, generate("morning_response"))


async def job_daytime_chat(bot: Bot, window_id: int) -> None:
    """Probabilistic conversation burst inside a 45-min daytime window."""
    if random.random() > 0.60:                            # ~40 % skip rate
        logger.debug("Window %d skipped", window_id)
        return

    await asyncio.sleep(random.randint(0, 2700))          # spread within window

    topic   = random.choice(DAYTIME_TOPICS)
    speaker = random.choice(FAKE_PROFILES)
    await send_as(bot, speaker, generate(topic))

    if random.random() < 0.65:                            # ~65 % chance of reply
        await asyncio.sleep(random.randint(60, 240))
        replier = other_than(speaker)
        await send_as(bot, replier, generate("response"))

        if random.random() < 0.30:                        # occasional 3rd message
            await asyncio.sleep(random.randint(30, 120))
            third = other_than(replier)
            await send_as(bot, third, generate("response"))


# ── Expense jobs ───────────────────────────────────────────────────────────────

async def job_daily_expenses(bot: Bot) -> None:
    """
    Fires at 11:30 Istanbul time.
    Each key-person gets one fuel report (11:30-16:00) and one meal report
    (12:00-19:30), all sent as background tasks so the job returns immediately.
    Other-staff spontaneous expenses are also scattered across the day.
    """
    # Window sizes (seconds from 11:30 base = 0)
    FUEL_WINDOW  = 16_200   # 4.5 h  → 11:30–16:00
    MEAL_START   =  1_800   # 0.5 h  → earliest 12:00
    MEAL_WINDOW  = 28_800   # 8.0 h  → 12:00–19:30
    OTHER_WINDOW = 28_800   # 8.0 h  → 11:30–19:30

    async def _send(delay: int, person: str, kind: str) -> None:
        await asyncio.sleep(delay)
        if kind == "fuel":
            text = expense_fuel(person)
        elif kind == "meal":
            text = expense_meal(person)
        else:
            text = expense_other()
        await send_as(bot, person, text)

    # Key personnel: one fuel + one meal each, at independent random offsets
    for person in KEY_EXPENSE_PROFILES:
        asyncio.create_task(_send(random.randint(0, FUEL_WINDOW), person, "fuel"))
        asyncio.create_task(_send(random.randint(MEAL_START, MEAL_WINDOW), person, "meal"))

    # Other staff: 3-5 spontaneous expense reports spread across the day
    n_other = random.randint(3, 5)
    reporters = random.sample(OTHER_EXPENSE_PROFILES, min(n_other, len(OTHER_EXPENSE_PROFILES)))
    for person in reporters:
        asyncio.create_task(_send(random.randint(0, OTHER_WINDOW), person, "other"))


# ── Scheduler setup ────────────────────────────────────────────────────────────

def setup_scheduler(bot: Bot) -> AsyncIOScheduler:
    sched = AsyncIOScheduler(timezone=TZ)

    sched.add_job(
        job_morning_open,
        CronTrigger(hour=8, minute=30, timezone=TZ),
        args=[bot], id="morning_open", replace_existing=True,
    )

    for i, (h, m) in enumerate([(9, 30), (11, 0), (12, 30), (14, 0), (15, 30), (17, 0)]):
        sched.add_job(
            job_daytime_chat,
            CronTrigger(hour=h, minute=m, timezone=TZ),
            args=[bot, i], id=f"daytime_{i}", replace_existing=True,
        )

    # Expense reports: fires at 11:30, scatters individual messages across the day
    sched.add_job(
        job_daily_expenses,
        CronTrigger(hour=11, minute=30, timezone=TZ),
        args=[bot], id="daily_expenses", replace_existing=True,
    )

    return sched


# ── Telegram handlers ──────────────────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Merhaba! Bana bir mesaj yaz, onu gruba anonim olarak ileteyim. 👤\n\n"
        "Belirli bir profil kullanmak için:\n"
        "<code>!Profil Adı: mesajın</code>",
        parse_mode=ParseMode.HTML,
    )


async def liste(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    lines = "\n".join(f"{i+1}. {name}" for i, name in enumerate(FAKE_PROFILES))
    await update.message.reply_text(
        f"👥 <b>Profil Listesi:</b>\n\n{lines}",
        parse_mode=ParseMode.HTML,
    )


def resolve_profile(name: str) -> str:
    """
    Resolve a typed name to a full profile name using this priority:
      1. Exact match (case-insensitive)
      2. Profile whose first name matches (case-insensitive)
      3. Any profile that contains the typed string (case-insensitive)
      4. Fallback: use the typed string as-is
    """
    needle = name.strip().lower()

    # 1. Exact match
    for p in FAKE_PROFILES:
        if p.lower() == needle:
            return p

    # 2. First-name match  (e.g. "emre" → "Emre Acar")
    for p in FAKE_PROFILES:
        if p.split()[0].lower() == needle:
            return p

    # 3. Substring match
    matches = [p for p in FAKE_PROFILES if needle in p.lower()]
    if matches:
        return matches[0]

    # 4. Fallback — use as typed (allows ad-hoc names outside the list)
    return name.strip()


async def relay_private_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Forward a private message to the group.
      !ProfileName: message  → sends as matched/resolved profile name
      anything else          → sends as a random profile from the list
    """
    message = update.effective_message
    if message is None or message.text is None:
        return

    raw = message.text
    if raw.startswith("!") and ": " in raw:
        header, _, body = raw[1:].partition(": ")
        profile = resolve_profile(header)
        content = body.strip()
    else:
        profile = random.choice(FAKE_PROFILES)
        content = raw

    await send_as(context.bot, profile, content)
    await update.message.reply_text("✅ Mesajın iletildi!")


# ── App lifecycle ──────────────────────────────────────────────────────────────

async def post_init(app: Application) -> None:
    sched = setup_scheduler(app.bot)
    sched.start()
    app.bot_data["scheduler"] = sched
    logger.info(
        "Scheduler started — morning 08:30 (+0-15 min), "
        "daytime windows 09:30 11:00 12:30 14:00 15:30 17:00 (Istanbul)"
    )


async def post_stop(app: Application) -> None:
    sched: AsyncIOScheduler | None = app.bot_data.get("scheduler")
    if sched:
        sched.shutdown(wait=False)
        logger.info("Scheduler stopped")


# ── Entry point ────────────────────────────────────────────────────────────────

def main() -> None:
    app = (
        Application.builder()
        .token(BOT_TOKEN)
        .post_init(post_init)
        .post_stop(post_stop)
        .build()
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler(["liste", "profiles"], liste))
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND & filters.ChatType.PRIVATE,
            relay_private_message,
        )
    )

    keep_alive()          # start Flask ping-server before polling begins
    logger.info("Bot starting — polling…")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


# --- PATRONUN NOTLARI ZAMANLAYICISI ---

async def send_morning_notes(app):
    text = (
        "📌 *- PATRONUN NOTLARI -*\n\n"
        "Arkadaşlar Günaydın..! ☀️\n\n"
        "1- Güncel Araç Stok Listemize göz atalım.\n"
        "2- Müşteri listelerimizi ve takipteki süreçlerimizi kontrol edelim.\n"
        "3- Günlük yapılan harcamaları ve giderlerimizi yazmayı unutmayalım.\n"
        "4- Araçlarımızın temizliğine ve showroom düzenine dikkat edelim.\n"
        "5- Teknik destek bekleyen müşterilerimize olabildiğince erken dönüş yapalım.\n"
        "6- Sorunlarımızı öncelikle kendimiz çözmeye çalışalım, çözemezsek yöneticilerimize başvuralım.\n"
        "7- Kılık, kıyafetimize, kişisel bakımımıza ve kurumsal temsil gücümüze dikkat edelim.\n"
        "8- Müşteri memnuniyeti için her zaman güler yüzlü ve çözüm odaklı iletişim kuralım.\n"
        "9- Ofis ve çalışma alanlarımızın tertip ve düzenini koruyalım.\n\n"
        "Hepimize hayırlı ve bereketli işler dilerim! 💼🚗"
    )
    try:
        await app.bot.send_message(chat_id=GROUP_CHAT_ID, text=text, parse_mode="Markdown")
    except Exception as e:
        print(f"Hata oluştu: {e}")

async def send_evening_notes(app):
    text = (
        "📌 *- PATRONUN NOTLARI -*\n\n"
        "Değerli Ekibimiz, Gün Sonu Hatırlatması: 🌙\n\n"
        "1- Bugünün giderlerini ve kasa hareketlerini yazmayan şirket ve şube yetkililerimiz lütfen gider bilgilerini yazalım.\n"
        "2- Isıtıcı, çaycı, kettle, kahve makinesi vs. gibi tüm elektrikli cihazlarımızın fişlerini çekelim.\n"
        "3- Dükkan/ofis sigortalarımızı kapatalım ve ışıkları kontrol edelim.\n"
        "4- Kapı, pencere, kasa ve güvenlik sistemlerinin kilitli/aktif olduğundan emin olalım.\n"
        "5- Yarınki randevu, araç teslimat ve müşteri planlamalarımızı gözden geçirelim.\n\n"
        "Günün tüm emekleri için teşekkür eder, iyi akşamlar dilerim! 🏢🔑"
    )
    try:
        await app.bot.send_message(chat_id=GROUP_CHAT_ID, text=text, parse_mode="Markdown")
    except Exception as e:
        print(f"Hata oluştu: {e}")
# Zamanlayıcı Tanımlamaları ve Saat Ayarları
try:
    tz = ZoneInfo("Europe/Istanbul")
    scheduler = AsyncIOScheduler(timezone=tz)
    
    # Her gün 09:00 Sabah Mesajı
    scheduler.add_job(
        send_morning_notes,
        CronTrigger(hour=9, minute=0, timezone=tz),
        args=[app]
    )
    
    # Her gün 18:30 Akşam Mesajı
    scheduler.add_job(
        send_evening_notes,
        CronTrigger(hour=18, minute=30, timezone=tz),
        args=[app]
    )
    
    scheduler.start()
except Exception as e:
    print(f"Scheduler hatası: {e}")


if __name__ == "__main__":
    main()
