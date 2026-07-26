"""
Muhcar Motors — Turkish group-chat message generator.

Organisational context
──────────────────────
Company   : Muhcar (Otomotiv · Turizm · Yazılım · Aracılık Hizmetleri)
Owner     : Ömer abi
GM        : Leyla Arpa (Leyla Hanım)
Branches  : Ataşehir (Müdür: Emre Acar) · Eyüpsultan
Yazılım   : Cemal Cankurt
Konsinye  : Fatih Uçkan
"""
import random, re

# ── Shared micro-pools ─────────────────────────────────────────────────────────
_HIT   = ["", "", "", "ya", "be", "ya be", "lan"]
_ADDR  = ["abi", "kanka", "hocam", "bro", "kardeş", ""]
_YES   = ["tmm", "tamam", "tmbm", "olur", "ok", "ok abi", "tamam tamam"]
_ATA   = ["ataşehir", "ataşehirde", "ataşehire", "atadan", "ataşehir şubesi"]
_EYU   = ["eyüpsultan", "eyüpsultanda", "eyüpsultana", "eyüpten", "eyüp şubesi"]

def _a()  -> str: return random.choice(_ADDR)
def _h()  -> str: return random.choice(_HIT)
def _y()  -> str: return random.choice(_YES)

def _clean(s: str) -> str:
    return re.sub(r" {2,}", " ", s).strip()

# ── Morning open (Emre Acar / Ataşehir) ───────────────────────────────────────
_M_GREET = ["günaydın", "günaydın herkese", "günaydın beyler",
            "günaydın arkadaşlar", "günaydın hocam", "günaydın leyla hanım"]
_M_ACT   = ["ataşehiri açtım", "ofisi açtım", "ataşehir açtım",
            "kapıları açtım", "açık burası", "ataşehir hazır",
            "buradayım, açık", "geldim açtım", "ataşehir açıldı",
            "şubeyi açtım", "ofis açık gelebilirsiniz"]
_M_EXTRA = ["", "", "", "herşey tamam", "sorun yok",
            "araçlar dışarıda", "içeride bekliyorum",
            "biraz geciktim ama açtım", "trafikte takıldım ama geldim"]

def morning_open() -> str:
    g, a, e = random.choice(_M_GREET), random.choice(_M_ACT), random.choice(_M_EXTRA)
    core = f"{g}, {a}" if random.random() < .5 else f"{g}. {a}"
    return _clean(core + (f", {e}" if e else ""))

# ── Morning response ───────────────────────────────────────────────────────────
_MR_BASE = ["günaydın", "günaydın emre", "günaydın emre abi",
            "hayırlı olsun", "günaydın hayırlı olsun",
            "günaydın iyi çalışmalar", "günaydın kanka",
            "günaydın hocam", "günaydın abi", "günaydın :)",
            "iyi çalışmalar", "hayırlısı", "günaydın hayırlısı",
            "günaydın leyla hanım", "günaydın arkadaşlar"]
_MR_TAIL = ["", "", "", "iyi çalışmalar", "kolay gelsin",
            "hayırlı olsun", "güzel bir gün olsun", "bereketli olsun"]

def morning_response() -> str:
    b, t = random.choice(_MR_BASE), random.choice(_MR_TAIL)
    return _clean(f"{b}, {t}" if t and t not in b else b)

# ── Ömer abi ──────────────────────────────────────────────────────────────────
_OA_SUBJ = ["ömer abi", "ömer abi", "abi", "patron", "ömer bey"]
_OA_Q    = ["nerede", "nerededir", "nerede şu an", "ofiste mi",
            "geliyor mu bugün", "ne zaman geliyor",
            "ataşehirde mi", "eyüpsultanda mı",
            "görüşmesi var mı bugün", "dışarıda mı",
            "arayanlar vardı nerede o", "ne yapıyor",
            "geçti mi oradan", "müşteri soruyor onu",
            "onay verdİ mi", "imza attı mı o sözleşmeye"]
_OA_PRE  = ["", "", "", "bir sorayım,", "bilen var mı,",
            "arkadaşlar,", "hocam,", "leyla hanım,"]

def omer() -> str:
    pre = random.choice(_OA_PRE)
    subj = random.choice(_OA_SUBJ)
    q = random.choice(_OA_Q)
    h = _h()
    core = _clean(f"{subj} {q}{(' ' + h) if h else ''}")
    return _clean(f"{pre} {core}" if pre else core)

# ── Leyla Hanım / GM ──────────────────────────────────────────────────────────
_LH_NAME = ["leyla hanım", "leyla hanım", "leyla arpa", "genel müdür"]
_LH_Q    = ["onay verdi mi", "haberdar mı bu konudan",
            "ne dedi", "görüştünüz mü", "bilgi verdiniz mi",
            "toplantı var mı bugün", "raporları istedi mi",
            "ne zaman ofiste", "ulaşabildiniz mi",
            "sözleşmeyi imzaladı mı", "müsait mi şu an",
            "onayı geldi mi", "mail attı mı size"]
_LH_SUBJ = ["o konuyu", "o teklifi", "bütçeyi", "yeni projeyi",
            "konsinye durumunu", "yazılım güncellemesini",
            "sözleşmeyi", "fiyat listesini"]

def leyla() -> str:
    name = random.choice(_LH_NAME)
    roll = random.random()
    if roll < .45:
        return _clean(f"{name} {random.choice(_LH_Q)}")
    else:
        return _clean(f"{name} {random.choice(_LH_SUBJ)} onayladı mı")

# ── Konsinye araç / Fatih Uçkan ───────────────────────────────────────────────
_FU_NAME  = ["fatih", "fatih abi", "fatih uçkan", "fatih bro"]
_KON_ACT  = ["o konsinye araç ne oldu", "konsinye listesi güncellendi mi",
             "yeni konsinye araç var mı", "sahibi geri aldı mı",
             "konsinye sözleşmesi imzalandı mı", "araç depoda mı hala",
             "konsinye fiyatı uygun mu", "sahibi fiyatı düşürür mü",
             "konsinye aracı gösterdik müşteriye",
             "o araç için teklif geldi mi", "fotoğraflar yüklendi mi",
             "konsinye araç için müşteri var", "konsinye aracın km doğru mu",
             "sahibiyle görüştün mü fatih", "konsinye listesini paylaşır mısın"]
_FU_STAT  = ["bakıyorum", "sahibiyle görüşeceğim", "listeyi güncelledim",
             "araç depoda", "sözleşme hazır", "fotoğraflar yüklendi",
             "fiyatı düşürmek istemiyor abi"]

def konsinye() -> str:
    roll = random.random()
    if roll < .6:
        name = random.choice(_FU_NAME)
        act  = random.choice(_KON_ACT)
        return _clean(f"{name}, {act}" if random.random() < .5 else act)
    else:
        return random.choice(_KON_ACT)

# ── Yazılım / Cemal Cankurt ───────────────────────────────────────────────────
_CC_NAME  = ["cemal", "cemal abi", "cemal cankurt", "yazılım ekibi"]
_YAZ_ACT  = ["yazılım güncellemesi ne zaman çıkıyor", "sistem güncellendi mi",
             "yazılım tarafında sorun var mı", "uygulamada hata var",
             "yeni modül hazır mı", "crm sistemi çalışıyor mu",
             "veritabanı güncellendi mi", "test ortamı hazır mı",
             "yazılım toplantısı ne zaman", "api entegrasyonu tamam mı",
             "mobil uygulama güncellendi mi", "panel çalışıyor mu",
             "sunucu sorunu var mı", "yazılım teslim tarihi ne",
             "demo versiyonu hazır mı", "müşteri paneli açık mı"]
_YAZ_RESP = ["bakıyorum şimdi", "güncelleme yarın çıkacak",
             "test ortamında sorun yok", "canlıya aldık",
             "ekip çalışıyor üzerinde", "bu hafta teslim ederiz",
             "sunucu sorunu hallettik", "revizyon istendi tekrar"]

def yazilim() -> str:
    roll = random.random()
    if roll < .55:
        name = random.choice(_CC_NAME)
        act  = random.choice(_YAZ_ACT)
        return _clean(f"{name}, {act}" if random.random() < .5 else f"{name} {act}")
    else:
        return random.choice(_YAZ_ACT)

# ── Turizm sektörü ────────────────────────────────────────────────────────────
_TUR_ACT  = ["turizm tarafında ne var bu hafta", "tur rezervasyonu geldi mi",
             "turizm grubuna baktınız mı", "araç transferi var mı bu hafta",
             "vip transfer için araç ayarlandı mı",
             "turizm sözleşmesi imzalandı mı", "yeni tur firması bağlantısı var",
             "transfer aracı hazır mı", "turizm için kaç araç lazım",
             "havalimanı transferi var mı bugün", "tur şirketi aradı mı",
             "sezon açıldı mı turizm tarafı"]

def turizm() -> str:
    return random.choice(_TUR_ACT)

# ── Aracılık / intermediary ───────────────────────────────────────────────────
_ARA_ACT  = ["aracılık komisyonu netleşti mi", "aracı firma onayladı mı",
             "aracılık sözleşmesi hazır mı", "komisyon oranı uygun mu",
             "alıcı ile satıcı anlaştı mı", "tapu işlemi tamam mı",
             "aracılık işlemlerinde gecikme var mı", "noter randevusu alındı mı",
             "aracılık için evraklar tamam mı", "referans müşteri geldi mi",
             "yönlendirdiğim müşteri aradı mı", "anlaşma sağlandı mı"]

def aracilik() -> str:
    return random.choice(_ARA_ACT)

# ── Muko / Muhcar check-in ────────────────────────────────────────────────────
_MK_NAME = ["muko", "muhcar", "muko abi", "muhcar abi", "muko bro", "muhcar kanka"]
_MK_Q    = ["neredesin", "nerede", "ataşehirde misin", "eyüpsultanda mısın",
            "ne yapıyorsun", "geldin mi daha", "ofistesin mi",
            "ne zaman geliyorsun", "gelecek misin bugün",
            "bir müşteri soruyor seni", "dur mu araçlar",
            "halletti mi o işi", "ulaşamıyorum sana",
            "bir bak şuraya", "görüştün mü onlarla",
            "ataşehir açık mı sende"]

def muko() -> str:
    name = random.choice(_MK_NAME)
    q = random.choice(_MK_Q)
    h = _h()
    return _clean(f"{name} {q}{(' ' + h) if h else ''}")

# ── Şube durumu ───────────────────────────────────────────────────────────────
_BR_Q    = ["kim var", "kimler var", "kim baktı bugün", "açık mı",
            "açıldı mı", "kaç araç var", "boş mu",
            "müşteri var mı", "kalabalık mı", "yalnız mısın orada",
            "kim gidecek", "kim açacak bugün", "biri gidecek mi",
            "emre abi orada mı", "şube müdürü ofiste mi"]
_BR_PRE  = ["", "", "", "arkadaşlar", "beyler", "biri bilir mi", "hocam"]

def branch() -> str:
    which = random.choice([random.choice(_ATA), random.choice(_EYU)])
    q     = random.choice(_BR_Q)
    pre   = random.choice(_BR_PRE)
    h     = _h()
    core  = _clean(f"{which} {q}{(' ' + h) if h else ''}")
    return _clean(f"{pre}, {core}" if pre else core)

# ── Araç / müşteri ────────────────────────────────────────────────────────────
_CAR_MAKE  = ["o civic", "passat", "o bmw", "golf", "o corolla",
              "o suv", "o sedan", "tiguan", "o clio", "megane",
              "transit", "o doblo", "kamyonet", "o hatchback"]
_CAR_STATE = ["hala duruyur mu", "gitti mi", "satıldı mı",
              "fiyatı ne oldu", "ruhsatı tamam mı",
              "sigortası bitti mi", "boyası var mı",
              "km'si kaç", "kaça çıktı sonunda",
              "test sürüşü istiyor müşteri",
              "trafikte sorun var mı", "ekspertiz yapıldı mı"]
_CUST_Q    = ["müşteri geldi mi", "müşteri bakıyor", "arayanlar çok bugün",
              "müşteri yarın geliyor", "teklife baktı mı",
              "senetle almak istiyor ne yapacaz",
              "müşteri fiyat tartışıyor", "kredi çıktı mı",
              "kapora aldık mı", "takas istiyor", "referans müşteri geldi mi"]
_CAR_NEW   = ["yeni araç geldi mi", "stoka ne aldık", "yeni mal var mı",
              "araç fotoğrafları yüklendi mi", "ilan güncellendi mi"]

def car() -> str:
    roll = random.random()
    if roll < .35:
        return _clean(f"{random.choice(_CAR_MAKE)} {random.choice(_CAR_STATE)}")
    elif roll < .70:
        return random.choice(_CUST_Q)
    else:
        return random.choice(_CAR_NEW)

# ── Çay / mola ────────────────────────────────────────────────────────────────
_TEA_D   = ["çay", "kahve", "bir çay"]
_TEA_A   = ["içelim mi", "söyleyeyim mi", "ister misin",
            "geldi", "koydurdum", "var mı orada",
            "söyledim gelecek", "aldım gelirken"]
_FOOD    = ["simit aldım gelirken", "poğaça var içeride",
            "börek getirdim", "tatlı var bugün",
            "kurabiye getirdi biri", "çikolata var içeride"]
_BREAK   = ["öğle arası ne yapıyorsunuz", "öğle yemeği nereye",
            "öğlene çıkıyorum 30 dk", "öğlen yemek yedik mi",
            "kahvaltı ettiniz mi", "ara verelim mi biraz",
            "öğle arası ne yesek"]

def tea() -> str:
    roll = random.random()
    if roll < .45:
        d, a, addr = random.choice(_TEA_D), random.choice(_TEA_A), _a()
        return _clean(f"{d} {a}{(', ' + addr) if addr else ''}")
    elif roll < .70:
        return random.choice(_FOOD)
    else:
        return random.choice(_BREAK)

# ── Genel sohbet ──────────────────────────────────────────────────────────────
_GEN = ["nasılsınız beyler", "ne var ne yok", "nasıl gidiyor",
        "her şey yolunda mı", "bugün nasıl", "iyi misiniz",
        "bugün kalabalık mı", "sabah yoğun muydu",
        "arayanlar var mı", "işler nasıl bugün",
        "bugün trafikler nasıl", "müşteri kalabalık mı",
        "herkese kolay gelsin", "iyi çalışmalar beyler",
        "hayırlı günler", "kolay gelsin arkadaşlar",
        "biri internette baktı mı o araca",
        "ekstra mesai olacak mı bu hafta",
        "hafta sonu açık mıyız",
        "bu ay hedefi tutturduk mu",
        "reklam yayında mı",
        "sahibinden ilanı güncellendi mi",
        "yeni sektörde ne var bu hafta",
        "muhcar büyüyor iyi gidiyor",
        "leyla hanım toplantıda mı",
        "ömer abi onayladı mı o projeyi"]

def general() -> str:
    return random.choice(_GEN)

# ── Yanıt ─────────────────────────────────────────────────────────────────────
_REP_S = ["tamam", "tmbm", "ok", "tmm", "anladım", "biliyorum",
          "bakıyorum", "bakıyorum şimdi", "hemen bakıyorum",
          "haber veririm", "dur sorayım", "evet",
          "bilmiyorum abi", "yok bilmiyorum", "sordum bekliyorum",
          "iletiyorum", "not aldım"]
_REP_D = ["evet buradayım", "şu an ofisteyim", "az sonra geliyor",
          "müşteri dışarıda bekliyor", "arayanlar çok oldu bugün",
          "gelmedi daha", "evet geldi", "bende bilgi var hallederiz",
          "sorun değil halledelim", "iletiyorum sana",
          "mesajı gördüm bakıyorum", "ekran görüntüsünü attım",
          "leyla hanıma ilettim", "ömer abiye sordum bekle"]

def response() -> str:
    return random.choice(_REP_S if random.random() < .55 else _REP_D)

# ── Expense helpers ────────────────────────────────────────────────────────────

def _fuel_amt() -> int:
    """Fuel: 250–1500 TL, biased toward mid-range, rounded to nearest 25."""
    # weighted: 60 % chance of 400-1000 range, 40 % full range
    if random.random() < 0.60:
        raw = random.randint(400, 1000)
    else:
        raw = random.randint(250, 1500)
    return round(raw / 25) * 25

def _meal_amt() -> int:
    """Meal: 150–750 TL, rounded to nearest 10."""
    return round(random.randint(150, 750) / 10) * 10

def _other_amt() -> int:
    """Other staff spontaneous: 500–1000 TL, rounded to nearest 25."""
    return round(random.randint(500, 1000) / 25) * 25

# ── Fuel expense (key personnel) ───────────────────────────────────────────────
_FUEL_TEMPLATES = [
    # location-prefixed
    "ataşehir dönüşü yakıt aldım {amt} tl",
    "eyüpsultan dönüşü benzin aldım {amt} tl",
    "müşteriden dönerken yakıt aldım {amt} tl",
    "işe gelirken depo yaptım {amt} tl",
    "ataşehire giderken benzin aldım {amt} tl",
    "sabah giderken yakıt {amt} tl aldım",
    "eyüpe geçerken depoyu doldurdum {amt} tl",
    "müşteriye giderken benzin {amt} tl",
    "dışarı çıktım benzin aldım {amt} tl",
    "ataşehir dönüşü depo {amt} tl oldu",
    # receipt/cash phrases
    "benzin {amt} tl aldım",
    "yakıt {amt} tl aldım",
    "benzin {amt} tl",
    "yakıt {amt} tl",
    "benzin fişi {amt} tl kasanın yanına bıraktım",
    "yakıt fişi {amt} tl var kasada",
    "akaryakıt {amt} tl fişi bende",
    "depoyu doldurdum {amt} tl tuttu",
    "benzin aldım {amt} tl ödedim",
    "yakıt masrafı {amt} tl bugün",
    # with action
    "benzin aldım {amt} tl fişini ofise bırakacağım",
    "yakıt {amt} tl, fişi yarın getiririm",
    "depo yaptırdım {amt} tl oldu",
    "benzin {amt} tl aldım fişi var",
    "akaryakıt masrafı {amt} tl, fişi kasada",
]

def expense_fuel(person: str = "") -> str:
    amt = _fuel_amt()
    return random.choice(_FUEL_TEMPLATES).format(amt=amt)

# ── Meal expense (key personnel) ───────────────────────────────────────────────
_MEAL_TEMPLATES = [
    # bare amount
    "yemek {amt} tl",
    "öğle yemeği {amt} tl",
    "yemek {amt} tl tuttu",
    "öğlen yedik {amt} tl oldu",
    # receipt phrasing
    "yemek {amt} tl fişi kasanın oraya bıraktım",
    "yemek fişi {amt} tl bıraktım kasaya",
    "öğle yemeği {amt} tl fişi var",
    "yemek {amt} tl fiş masada duruyor",
    "yemek fişi {amt} tl, kasada",
    # location context
    "ataşehirde yedik {amt} tl oldu",
    "eyüpsultanda öğle yemeği {amt} tl",
    "dışarıda yedik {amt} tl",
    "müşteri görüşmesi sonrası yemek {amt} tl",
    "öğle arası çıktık yemek {amt} tl tuttu",
    "yanındaki lokantada yedik {amt} tl",
    # casual
    "yemek {amt} tl ödedim",
    "öğlen yemek masrafı {amt} tl",
    "restoran {amt} tl oldu",
    "öğle {amt} tl yemek",
    "yedik {amt} tl tuttu",
    "bugünlük yemek {amt} tl",
    "yemek çıktı {amt} tl",
    "öğle yemeği masrafı {amt} tl",
    "restoranda yedik {amt} tl",
    "yemek {amt} tl fişi bende",
]

def expense_meal(person: str = "") -> str:
    amt = _meal_amt()
    return random.choice(_MEAL_TEMPLATES).format(amt=amt)

# ── Spontaneous expense (other staff) ─────────────────────────────────────────
# Covers both meal and transport — randomly picks one category per call
_OTHER_TRANSPORT = [
    "müşteriye geçtim taksi {amt} tl",
    "taksi {amt} tl tuttu",
    "servis yok geldim taksiyle {amt} tl",
    "ulaşım {amt} tl oldu",
    "yol masrafı {amt} tl",
    "ataşehire geçtim ulaşım {amt} tl",
    "eyüpsultana gittim yol {amt} tl tuttu",
    "müşteriye gittim taksi {amt} tl",
    "uber {amt} tl tuttu gidiş dönüş",
    "taksiyle geldim {amt} tl ödedim",
    "ulaşım masrafı {amt} tl",
    "toplu taşıma olmadı taksi {amt} tl",
    "müşteri ziyareti ulaşım {amt} tl",
    "gidip geldim yol {amt} tl tuttu",
]

_OTHER_MEAL = [
    "öğle yemeği {amt} tl harcama",
    "yemek {amt} tl",
    "öğlen yedik {amt} tl",
    "yemek masrafı {amt} tl",
    "öğle arası yemek {amt} tl",
    "restoran {amt} tl oldu",
    "dışarıda yedik {amt} tl tuttu",
    "öğle yemeği masrafı {amt} tl",
    "yemek fişi {amt} tl",
    "kahve ve yemek {amt} tl",
]

def expense_other() -> str:
    amt = _other_amt()
    pool = _OTHER_TRANSPORT if random.random() < 0.55 else _OTHER_MEAL
    return random.choice(pool).format(amt=amt)

# ── Public API ─────────────────────────────────────────────────────────────────
DAYTIME_TOPICS = [
    "omer", "muko", "branch", "car", "tea", "general",
    "leyla", "konsinye", "yazilim", "turizm", "aracilik",
    "expense_other",
]

_GENERATORS = {
    "morning_open":     morning_open,
    "morning_response": morning_response,
    "omer":             omer,
    "leyla":            leyla,
    "konsinye":         konsinye,
    "yazilim":          yazilim,
    "turizm":           turizm,
    "aracilik":         aracilik,
    "muko":             muko,
    "branch":           branch,
    "car":              car,
    "tea":              tea,
    "general":          general,
    "response":         response,
    "expense_fuel":     expense_fuel,
    "expense_meal":     expense_meal,
    "expense_other":    expense_other,
}

def generate(key: str) -> str:
    """Return a freshly assembled message for the given scenario key."""
    fn = _GENERATORS.get(key)
    if fn is None:
        raise KeyError(f"Unknown template key: {key!r}")
    return fn()
