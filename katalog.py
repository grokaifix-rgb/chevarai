# -*- coding: utf-8 -*-
"""
Chevar AI — kataloglar:
  🧵 Milliy matolar  — xususiyatlari va qaysi kiyimga mosligi; «shu matodan buyurtma»
  📐 O'lchamlar      — ayollar, erkaklar, bolalar o'lcham jadvali + o'lcham bo'yicha maslahat
  🎓 Akademiya       — faqat mato va tikuvchilikka oid 9 yo'nalish: darslar, asboblar, videolar

Muallif: Mirzabek Shukurullayev · Tel: +998910964410 · Telegram: @diumuser
"""

import re
import urllib.parse

from core import (DATA, admin_mi, holat, holat_ol, holat_tozala, saqla, tugmalar, vaqt, yubor)

# =====================  Milliy matolar  =====================

MATOLAR = [
    {"kod": "atlas", "qalinlik": "yupqa–o'rta", "mavsum": "bahor, yoz, bayramlar", "ranglar": "yorqin rang-barang abrband naqshlar: sariq, qizil, yashil, ko'k, pushti", "rasm": "rasmlar/matolar/atlas.jpg", "nom": "Atlas (xon atlas)", "tarkib": "100% ipak",
     "xususiyat": "Abrbandi usulida to'qiladi: iplar to'qishdan oldin bo'yaladi, shuning uchun naqsh "
                  "chetlari «yoyilgan» ko'rinadi. Yaltiroq, sirpanchiq, yengil.",
     "mos": "ayollar ko'ylagi, lozim, to'y va bayram libosi, ro'mol",
     "parvarish": "qo'lda, sovuq suvda; burab siqmang, teskari tomonidan dazmollang"},
    {"kod": "adras", "qalinlik": "o'rta", "mavsum": "bahor, kuz, qishda astar bilan", "ranglar": "abrband naqshlar; qizil, ko'k, firuza, sariq, jigarrang va boshqalar", "rasm": "rasmlar/matolar/adras.jpg", "nom": "Adras", "tarkib": "ipak tanda + paxta arqoq",
     "xususiyat": "Atlasdan qalinroq va chidamliroq, yaltirashi xiraroq. Abrband naqshlari bilan. "
                  "Zamonaviy kiyimlarda eng ko'p ishlatiladigan milliy mato.",
     "mos": "ko'ylak, chapan, nimcha, kurtka, yubka, sumka, yostiq jildi",
     "parvarish": "qo'lda yoki yumshoq rejimda 30°C, alohida yuving (rang berishi mumkin)"},
    {"kod": "beqasam", "qalinlik": "o'rta–qalin", "mavsum": "kuz, qish", "ranglar": "yo'l-yo'l: qizil, to'q ko'k, yashil, bordo", "rasm": "rasmlar/matolar/beqasam.jpg", "nom": "Beqasam", "tarkib": "ipak va paxta aralash",
     "xususiyat": "Zich, qalin, ko'pincha yo'l-yo'l (polosali) naqshli. Shakl saqlaydi, uzoq yaraydi.",
     "mos": "erkaklar chaponi va to'ni, kamzul, ko'rpacha jildi",
     "parvarish": "kimyoviy tozalash yoki qo'lda yuvish"},
    {"kod": "shoyi", "qalinlik": "yupqa", "mavsum": "yoz, bahor", "ranglar": "bir xil rangli yoki bosma naqshli, har xil rangda", "rasm": "rasmlar/matolar/shoyi.jpg", "nom": "Shoyi", "tarkib": "100% ipak",
     "xususiyat": "Yupqa, mayin, havo o'tkazadi, tanaga yoqimli. Bir xil rangli yoki bosma naqshli.",
     "mos": "ro'mol, bluzka, ko'ylak, kiyim astari",
     "parvarish": "qo'lda, sovuq suvda, ipak uchun vosita bilan"},
    {"kod": "baxmal", "qalinlik": "qalin", "mavsum": "kuz, qish, kechki tadbirlar", "ranglar": "to'q rangli: qora, bordo, to'q ko'k, yashil, firuza", "rasm": "rasmlar/matolar/baxmal.jpg", "nom": "Baxmal", "tarkib": "ipak yoki paxta asosida tukli mato",
     "xususiyat": "Tukli, og'ir, issiq, nur tushganda tovlanadi. Zardo'zi va kashta uchun ajoyib asos.",
     "mos": "kelin do'ppisi, nimcha, chapan, yoqa, kechki libos",
     "parvarish": "faqat kimyoviy tozalash; dazmolni tegizmay bug' bilan"},
    {"kod": "alacha", "qalinlik": "o'rta", "mavsum": "barcha fasl", "ranglar": "yo'l-yo'l, ko'pincha ko'k, qizil, oq", "rasm": "rasmlar/matolar/alacha.jpg", "nom": "Alacha", "tarkib": "paxta (ba'zan ipak qo'shilgan)",
     "xususiyat": "Yo'l-yo'l, pishiq, kundalik foydalanishga chidamli an'anaviy mato.",
     "mos": "erkaklar to'ni, yaktak, ko'rpacha, sumka",
     "parvarish": "mashinada 30–40°C"},
    {"kod": "chit", "qalinlik": "yupqa", "mavsum": "yoz", "ranglar": "bosma gulli, rang-barang", "rasm": "rasmlar/matolar/chit.jpg", "nom": "Chit", "tarkib": "100% paxta",
     "xususiyat": "Yengil, arzon, bosma gulli. Issiq kunlar uchun qulay.",
     "mos": "kundalik ko'ylak, lozim, ro'mol, bolalar kiyimi",
     "parvarish": "mashinada 40°C"},
    {"kod": "movut", "qalinlik": "qalin", "mavsum": "kuz, qish", "ranglar": "qizil (an'anaviy), qora, to'q ko'k", "rasm": "rasmlar/matolar/movut.jpg", "nom": "Qizil movut / jun mato", "tarkib": "jun",
     "xususiyat": "Qalin, issiq, shakl saqlaydi. Qoraqalpoq an'anaviy kiyimlarida qizil mato ustiga "
                  "kashta tikiladi.",
     "mos": "qoraqalpoq kashtali libosi, chapan, nimcha, palto, belbog'",
     "parvarish": "kimyoviy tozalash"},
]


def matolar_royxati(uid):
    q = [[(m["nom"], "mt_" + m["kod"])] for m in MATOLAR]
    yubor(uid, "🧵 <b>Milliy matolar katalogi</b>\n\nMatoni tanlang — xususiyati va qaysi kiyimga "
               "mosligini ko'rasiz:", kb=tugmalar(q))


def media_id(uid, kalit, yol):
    """Diskdagi rasmni bir marta Telegramga yuklab, file_id ni saqlaydi. Xatoda None."""
    import os
    from core import log, rasm_yuklash
    m = DATA.setdefault("media", {})
    if m.get(kalit):
        return m[kalit]
    toliq = os.path.join(os.path.dirname(os.path.abspath(__file__)), yol)
    if not os.path.exists(toliq):
        return None
    try:
        m[kalit] = rasm_yuklash(uid, toliq)
        saqla()
        return m[kalit]
    except Exception as e:
        log("Rasm yuklanmadi (" + kalit + "): " + type(e).__name__)
        return None


def mato_korsat(uid, kod):
    from core import rasm_yubor
    m = next((x for x in MATOLAR if x["kod"] == kod), None)
    if not m:
        return
    matn = ("🧵 <b>" + m["nom"] + "</b>\n\n"
            "<b>Tarkibi:</b> " + m["tarkib"] + "\n"
            "<b>Qalinligi:</b> " + m.get("qalinlik", "") + " · <b>Fasli:</b> " + m.get("mavsum", "") + "\n"
            "<b>Xususiyati:</b> " + m["xususiyat"] + "\n"
            "🎨 <b>Rang va naqshlar:</b> " + m.get("ranglar", "") + "\n\n"
            "✂️ <b>Mos kiyimlar:</b> " + m["mos"] + "\n"
            "🧼 <b>Parvarish:</b> " + m["parvarish"] + "\n"
            "<i>Rasm — naqsh namunasi (illustratsiya); aniq rang va sifatni usta ko'rsatadi.</i>")
    kb = tugmalar([[("🤖 Shu matodan buyurtma berish", "mtb_" + kod)], [("⬅️ Boshqa matolar", "kt_mato")]])
    fid = media_id(uid, "mato_" + kod, m.get("rasm", ""))
    if not fid or not rasm_yubor(uid, fid, matn, kb):
        yubor(uid, matn, kb=kb)


def mato_nomi(kod):
    m = next((x for x in MATOLAR if x["kod"] == kod), None)
    return (m["kod"] if m else kod)


# =====================  O'lchamlar  =====================

# (o'lcham, xalqaro, ko'krak, bel, son) — sm
AYOL = [("42", "XS", 84, 66, 92), ("44", "S", 88, 70, 96), ("46", "M", 92, 74, 100),
        ("48", "L", 96, 78, 104), ("50", "XL", 100, 82, 108), ("52", "XXL", 104, 86, 112),
        ("54", "3XL", 108, 90, 116), ("56", "4XL", 112, 94, 120)]
ERKAK = [("46", "S", 92, 80, 96), ("48", "M", 96, 84, 100), ("50", "L", 100, 88, 104),
         ("52", "XL", 104, 92, 108), ("54", "XXL", 108, 96, 112), ("56", "3XL", 112, 100, 116)]
# (bo'y, ko'krak, bel, son)
BOLA = [(104, 56, 53, 60), (110, 58, 54, 62), (116, 60, 55, 64), (122, 62, 56, 66),
        (128, 64, 57, 68), (134, 66, 58, 71), (140, 70, 60, 74), (146, 72, 61, 77), (152, 76, 63, 80)]

OLCHASH = ("📏 <b>O'zingizni qanday o'lchaysiz</b> (hammasi sm)\n"
           "• <b>Ko'krak</b> — eng bo'rtgan joyidan, lenta pol bilan parallel\n"
           "• <b>Bel</b> — eng ingichka joyidan (kindikdan biroz yuqori)\n"
           "• <b>Son (bo'ksa)</b> — eng keng joyidan\n"
           "• <b>Yelka kengligi</b> — orqadan, bir yelka uchidan ikkinchisigacha\n"
           "• <b>Yeng uzunligi</b> — yelka uchidan bilakkacha, qo'l biroz bukilgan\n"
           "• <b>Kiyim uzunligi</b> — yelkaning bo'yinga yaqin nuqtasidan kerakli joygacha\n"
           "• <b>Bo'y</b> — tovondan boshning tepasigacha, poyabzalsiz\n"
           "<i>Lentani tortmang va bo'sh ham qo'ymang. Yupqa kiyimda, tik turib o'lchang.</i>")


def _jadval(nom, qator):
    if nom == "bola":
        return "\n".join("<code>" + str(b).rjust(3) + " sm │ " + str(k).rjust(3) + " │ " + str(be).rjust(3)
                         + " │ " + str(s).rjust(3) + "</code>" for b, k, be, s in qator)
    return "\n".join("<code>" + o.rjust(2) + " " + x.ljust(4) + "│ " + str(k).rjust(3) + " │ "
                     + str(b).rjust(3) + " │ " + str(s).rjust(3) + "</code>" for o, x, k, b, s in qator)


def olchamlar(uid, tur=None):
    if tur is None:
        yubor(uid, "📐 <b>O'lchamlar katalogi</b>\n\nQaysi jadval kerak?",
              kb=tugmalar([[("👩 Ayollar", "oj_ayol"), ("👨 Erkaklar", "oj_erkak"), ("🧒 Bolalar", "oj_bola")],
                           [("📏 O'zimni qanday o'lchayman?", "oj_qanday")]]))
        return
    if tur == "qanday":
        from core import rasm_yubor
        fid = media_id(uid, "olchov_qollanma", "rasmlar/olchov/qollanma.png")
        if not fid or not rasm_yubor(uid, fid, OLCHASH):
            yubor(uid, OLCHASH)
        return
    if tur == "bola":
        yubor(uid, "🧒 <b>Bolalar o'lchami</b> (sm)\n<code>Bo'y    │ Ko'k│ Bel │ Son</code>\n"
              + _jadval("bola", BOLA) + "\n\n<i>Bolalarda o'lcham asosan bo'yga qarab tanlanadi.</i>")
        return
    qator = AYOL if tur == "ayol" else ERKAK
    yubor(uid, ("👩 <b>Ayollar" if tur == "ayol" else "👨 <b>Erkaklar") + " o'lchami</b> (sm)\n"
          "<code>O'lchm │ Ko'k│ Bel │ Son</code>\n" + _jadval(tur, qator)
          + "\n\n<i>Ikki o'lcham oralig'ida bo'lsangiz — kattasini tanlang, usta toraytiradi.</i>",
          kb=tugmalar([[("📏 O'zimni qanday o'lchayman?", "oj_qanday")]]))


# ---------- raqamlarni o'qish (168 / 1.68 / 1,68 / "168 sm")

CHEGARA = {  # (min, max, birlik, misol, nomi)
    "boy": (50, 230, "sm", "168", "Bo'y"),
    "vazn": (10, 250, "kg", "59", "Vazn"),
    "kokrak": (40, 200, "sm", "92", "Ko'krak aylanasi"),
    "bel": (35, 200, "sm", "74", "Bel aylanasi"),
    "son": (40, 210, "sm", "100", "Son (bo'ksa) aylanasi"),
    "yelka": (25, 70, "sm", "40", "Yelka kengligi"),
    "yeng": (20, 95, "sm", "60", "Yeng uzunligi"),
    "uzunlik": (20, 200, "sm", "110", "Kiyim uzunligi"),
}


def son_oqi(matn, kalit):
    """(qiymat, xato_matni). Bo'y uchun 1.68 / 1,68 metr → 168 sm. Faqat raqam qabul qilinadi."""
    mn, mx, birlik, misol, nom = CHEGARA[kalit]
    s = str(matn if matn is not None else "").strip().lower().replace(",", ".").replace(" ", "")
    if not s:
        return None, nom + " kiritilmadi. Raqam bilan yozing, masalan: " + misol + " " + birlik + "."
    s = re.sub(r"(sm|cm|см|kg|кг|m|м)\.?$", "", s)
    if not re.fullmatch(r"\d{1,3}(\.\d{1,2})?", s):
        return None, ("Faqat raqam yozing — harf yoki belgilar qabul qilinmaydi. Masalan: " + misol
                      + (" yoki 1.68" if kalit == "boy" else "") + ".")
    v = float(s)
    if kalit == "boy" and 0.5 <= v <= 2.3:  # metrda yozilgan
        v = v * 100
    v = int(round(v))
    if not mn <= v <= mx:
        return None, (nom + " " + str(mn) + "–" + str(mx) + " " + birlik + " oralig'ida bo'lishi kerak. "
                      "Qayta yozing, masalan: " + misol + ".")
    return v, None


def _vazndan(jins, vazn):
    chegaralar = ([50, 56, 62, 68, 74, 80, 88] if jins == "ayol" else [62, 70, 78, 86, 95])
    qator = AYOL if jins == "ayol" else ERKAK
    i = sum(1 for c in chegaralar if vazn > c)
    return min(i, len(qator) - 1)


def olchamdan(jins, kokrak=0, bel=0, son=0):
    """O'lchamlar bo'yicha (RU va xalqaro jadval): har o'lchovga sig'adigan eng kichik o'lcham.
    Qaytaradi: (indeks, {kalit: indeks}, jadvaldan_katta_mi)."""
    qator = AYOL if jins == "ayol" else ERKAK
    natija, katta = {}, False
    for kalit, ustun, qiymat in (("kokrak", 2, kokrak), ("bel", 3, bel), ("son", 4, son)):
        if not qiymat:
            continue
        j = next((k for k, q in enumerate(qator) if q[ustun] >= qiymat), None)
        if j is None:
            j, katta = len(qator) - 1, True
        natija[kalit] = j
    if not natija:
        return None, {}, False
    return max(natija.values()), natija, katta


ESLATMA = ("Yakuniy o'lcham fason, mato va tikish usuliga ham bog'liq — usta primerkada aniqlashtiradi.")


def tavsiya(jins, boy, vazn=0, kokrak=0, bel=0, son=0):
    """Ilova va bot uchun umumiy: (izoh, [variantlar]) — har variant {indeks, nom, tavsiya, olcham{}}.
    O'lchovlar berilsa — ular bo'yicha (aniqroq), aks holda bo'y+vazn bo'yicha (taxminiy)."""
    if jins == "bola":
        i = min(range(len(BOLA)), key=lambda k: abs(BOLA[k][0] - boy))
        v = []
        for j in [j for j in (i, i + 1) if j < len(BOLA)]:
            b, kk, be, s = BOLA[j]
            v.append({"indeks": j, "nom": "bolalar " + str(b), "tavsiya": j == i,
                      "olcham": {"boy": boy, "kokrak": kokrak or kk, "bel": bel or be, "son": son or s}})
        return ("Bo'yi " + str(boy) + " sm — eng yaqin o'lcham " + str(BOLA[i][0])
                + ". Bolalarda o'lcham asosan bo'yga qarab tanlanadi. " + ESLATMA), v
    qator = AYOL if jins == "ayol" else ERKAK
    i, har, katta = olchamdan(jins, kokrak, bel, son)
    nomi = {"kokrak": "ko'krak", "bel": "bel", "son": "son"}
    if i is None:
        i = _vazndan(jins, vazn)
        r, x = qator[i][0], qator[i][1]
        izoh = ("Bo'y " + str(boy) + " sm, vazn " + str(vazn) + " kg bo'yicha TAXMINAN " + r + " (" + x
                + "). Bu faqat taxmin — aniqroq tavsiya uchun ko'krak, bel va son aylanasini kiriting.")
    else:
        r, x = qator[i][0], qator[i][1]
        izoh = ("O'lchovlaringiz bo'yicha mos o'lcham: " + r + " (RU) / " + x + " (xalqaro).")
        if len(set(har.values())) > 1:
            izoh += (" Diqqat: o'lchovlaringiz turli o'lchamlarga to'g'ri keldi (" + ", ".join(
                nomi[k] + " — " + qator[j][0] for k, j in har.items())
                + "). Eng kattasi tanlandi; ustangiz bilan aniqlashtirishni maslahat beramiz.")
        if katta:
            izoh += " O'lchovingiz jadvaldan katta — usta individual andaza oladi."
    izoh += " " + ESLATMA
    v = []
    for j in [j for j in (i - 1, i, i + 1) if 0 <= j < len(qator)]:
        r2, x2, kk, be, s = qator[j]
        v.append({"indeks": j, "nom": r2 + " (" + x2 + ")" + (" ayollar" if jins == "ayol" else " erkaklar"),
                  "tavsiya": j == i, "olcham": {"boy": boy, "kokrak": kokrak or kk, "bel": bel or be,
                                                "son": son or s}})
    return izoh, v


# ---------- maslahat (bot: jins → bo'y → vazn → ko'krak → bel → son)

SORALAR = [("boy", "📏 Bo'yi necha sm? (masalan: 168 yoki 1.68)"),
           ("vazn", "⚖️ Vazni taxminan necha kg? (masalan: 59)"),
           ("kokrak", "📐 Ko'krak aylanasi necha sm? (eng bo'rtgan joyidan, masalan: 92)"),
           ("bel", "📐 Bel aylanasi necha sm? (eng ingichka joyidan, masalan: 74)"),
           ("son", "📐 Son (bo'ksa) aylanasi necha sm? (eng keng joyidan, masalan: 100)")]


def maslahat_boshla(uid):
    h = holat_ol(uid)
    h["maslahat"] = {}
    holat(uid, "maslahat")
    saqla()
    yubor(uid, "🤖 Yaxshi, o'lchamni birga tanlaymiz.\nKim uchun tikiladi?",
          kb=tugmalar([[("👩 Ayol", "ms_ayol"), ("👨 Erkak", "ms_erkak"), ("🧒 Bola", "ms_bola")]]))


def _keyingi(uid):
    """Navbatdagi savol yoki natija."""
    m = holat_ol(uid)["maslahat"]
    for k, savol in SORALAR:
        if k in m:
            continue
        if m["jins"] == "bola" and k != "boy":
            break
        if k in ("kokrak", "bel", "son"):
            yubor(uid, savol + "\n<i>Bilmasangiz «O'tkazib yuborish»ni bosing — unda o'lcham taxminiy bo'ladi.</i>",
                  kb=tugmalar([[("⏭ O'tkazib yuborish", "ms_otkaz")], [("📏 Qanday o'lchanadi?", "oj_qanday")]]))
        else:
            yubor(uid, savol)
        return
    _variantlar(uid)


def maslahat_jins(uid, jins):
    h = holat_ol(uid)
    if h.get("bosqich") != "maslahat":
        return
    if jins == "otkaz":
        m = h.get("maslahat") or {}
        if not m.get("jins") or "vazn" not in m:
            return
        for k in ("kokrak", "bel", "son"):
            m.setdefault(k, 0)
        saqla()
        _variantlar(uid)
        return
    if jins not in ("ayol", "erkak", "bola"):
        return
    h["maslahat"] = {"jins": jins}
    saqla()
    _keyingi(uid)


def maslahat_matn(uid, matn):
    h = holat_ol(uid)
    m = h.setdefault("maslahat", {})
    if not m.get("jins"):
        yubor(uid, "Kim uchun tikilishini tugma bilan tanlang.")
        return
    kalit = next((k for k, _ in SORALAR if k not in m), None)
    if kalit is None:
        _variantlar(uid)
        return
    v, xato = son_oqi(matn, kalit)
    if xato:
        yubor(uid, "⚠️ " + xato)
        return
    if kalit == "vazn" and v < 25:
        yubor(uid, "⚠️ Kattalar uchun vazn 25–250 kg oralig'ida bo'lishi kerak. Qayta yozing, masalan: 59.")
        return
    m[kalit] = v
    saqla()
    _keyingi(uid)


def _variantlar(uid):
    h = holat_ol(uid)
    m = h["maslahat"]
    izoh, v = tavsiya(m["jins"], m.get("boy", 0), m.get("vazn", 0), m.get("kokrak", 0), m.get("bel", 0), m.get("son", 0))
    m["natija"] = {str(x["indeks"]): x["olcham"] for x in v}
    saqla()
    tugma = [[(x["nom"] + (" — tavsiya" if x["tavsiya"] else ""), "mv_" + str(x["indeks"]))] for x in v]
    yubor(uid, "🤖 " + izoh + "\n\nVariantlardan birini tanlang — kartaga yozib qo'yaman.",
          kb=tugmalar(tugma + [[("📏 O'zim o'lchab yozaman", "mv_qol")]]))


def variant_tanlandi(uid, indeks):
    """Tanlangan o'lchamni buyurtmaga yozadi. True — o'lcham yozildi."""
    h = holat_ol(uid)
    m = h.get("maslahat") or {}
    if h.get("bosqich") != "maslahat" or "jins" not in m:
        return False
    if indeks == "qol":
        return False
    j = int(indeks)
    o = h.setdefault("olcham", {})
    kerak = h.get("olcham_royxat", [])
    if m["jins"] == "bola":
        b, k, be, s = BOLA[j]
        o["razmer"] = "bolalar " + str(b)
        qiymat = {"boy": m.get("boy", b), "kokrak": k, "bel": be, "son": s}
    else:
        qator = AYOL if m["jins"] == "ayol" else ERKAK
        r, x, k, be, s = qator[j]
        o["razmer"] = r + " (" + x + ")" + (" ayollar" if m["jins"] == "ayol" else " erkaklar")
        qiymat = {"boy": m.get("boy"), "kokrak": k, "bel": be, "son": s}
    for kalit in ("kokrak", "bel", "son"):
        if m.get(kalit):
            qiymat[kalit] = m[kalit]
    for kalit in kerak:
        if qiymat.get(kalit):
            oz = kalit == "boy" or m.get(kalit)
            o[kalit] = str(qiymat[kalit]) if oz else str(qiymat[kalit]) + " (jadvaldan)"
    saqla()
    yubor(uid, "✅ Yozib qo'ydim: <b>" + o["razmer"] + "</b>")
    return True


# =====================  Hunarmandchilik akademiyasi  =====================
# Faqat mato, tikuvchilik, kashta va to'qimachilikka bevosita oid yo'nalishlar (texnik topshiriq 7-bo'lim).
# Naqqoshlik, gilamdo'zlik, misgarlik, kulolchilik, yog'och o'ymakorligi — KIRITILMAYDI.

YT = "https://www.youtube.com/results?search_query="
YO_NALISHLAR = [
    {"kod": "tikuvchilik", "nom": "Tikuvchilik",
     "tanishtiruv": "Kiyim bichish, andaza olish, tikuv mashinasida tikish va kiyimni ta'mirlash asoslari.",
     "buyumlar": "ko'ylak, yubka, shim, bluzka, bolalar kiyimi",
     "asboblar": "tikuv mashinasi, santimetr lenta, bichish qaychisi, bo'r yoki sovun, to'g'nag'ichlar, andaza qog'ozi",
     "qidiruv": ["tikuvchilik boshlang'ich dars", "andaza olish darsi", "tikuv mashinasida tikish o'rganish"]},
    {"kod": "milliy", "nom": "Milliy kiyim tikish",
     "tanishtiruv": "Ko'ylak, nimcha, kamzul, chopon va boshqa milliy kiyimlarni bichish va tikish.",
     "buyumlar": "milliy ko'ylak, nimcha, kamzul, chopon, lozim",
     "asboblar": "tikuv mashinasi, adras yoki atlas, astar mato, jiyak (tasma), santimetr lenta, andaza",
     "qidiruv": ["milliy ko'ylak tikish", "nimcha tikish darsi", "chopon tikish"]},
    {"kod": "kashta", "nom": "Kashtachilik",
     "tanishtiruv": "Qo'lda va mashinada kashta tikish, milliy naqshlarni matoga tushirish.",
     "buyumlar": "so'zana, kashtali ko'ylak yoqasi, yostiq jildi, ro'mol, do'ppi",
     "asboblar": "chambarak (pyalcha), kashta ignasi, ipak yoki muline ip, naqsh nusxasi, mato",
     "qidiruv": ["kashta tikish boshlang'ich", "so'zana kashta tikish", "mashinada kashta tikish"]},
    {"kod": "zardozlik", "nom": "Zardo'zlik",
     "tanishtiruv": "Zar ip va bezaklar bilan kiyim hamda mato buyumlarini bezash.",
     "buyumlar": "zardo'zi do'ppi, nimcha, chopon, yoqa, sumka",
     "asboblar": "zar ip, baxmal, chambarak (kargah), igna, karton andaza, munchoq va toshlar",
     "qidiruv": ["zardo'zlik darsi", "zardo'zi tikish o'rganish", "zar ip bilan tikish"]},
    {"kod": "korpacha", "nom": "Ko'rpachado'zlik",
     "tanishtiruv": "Ko'rpacha, yostiq, bolish va matodan uy-ro'zg'or buyumlarini tikish.",
     "buyumlar": "ko'rpacha, yostiq, bolish, ko'rpa",
     "asboblar": "paxta yoki sintepon, beqasam yoki atlas jild, katta igna, pishiq ip, qaychi",
     "qidiruv": ["ko'rpacha tikish", "ko'rpacha qavish", "bolish tikish"]},
    {"kod": "doppi", "nom": "Do'ppido'zlik",
     "tanishtiruv": "Do'ppi bichish, tikish, kashta va bezaklarini ishlash.",
     "buyumlar": "chust do'ppi, kelin do'ppisi, bolalar do'ppisi",
     "asboblar": "qalin mato yoki baxmal, astar, qog'oz qolip, ipak ip, igna, kashta chambaragi",
     "qidiruv": ["do'ppi tikish", "do'ppi bichish", "chust do'ppi tikish"]},
    {"kod": "quroq", "nom": "Quroqchilik",
     "tanishtiruv": "Turli mato bo'laklarini uyg'unlashtirib ko'rpa, sumka va bezak buyumlari tayyorlash.",
     "buyumlar": "quroq ko'rpa, sumka, yostiq jildi, devoriy bezak",
     "asboblar": "mato bo'laklari, qaychi yoki rolikli pichoq, chizg'ich, tikuv mashinasi, dazmol",
     "qidiruv": ["quroq tikish", "quroq ko'rpa tikish", "patchwork boshlang'ich"]},
    {"kod": "toquv", "nom": "To'quvchilik",
     "tanishtiruv": "Ipdan mato to'qish, to'qima tuzilishi va an'anaviy mato tayyorlash usullari.",
     "buyumlar": "adras, atlas, alacha, beqasam kabi kiyimbop matolar",
     "asboblar": "to'quv dastgohi, tanda va arqoq iplari, moki, taroq",
     "qidiruv": ["adras to'qish", "atlas to'qish jarayoni", "qo'l dastgohida mato to'qish"]},
    {"kod": "bezash", "nom": "Mato bezash",
     "tanishtiruv": "Mato yuzasiga naqsh, rang va bezak berish; matoga ishlov berish usullari.",
     "buyumlar": "bosma naqshli mato, abrband (iplarni bo'yab naqsh), qo'lda bo'yalgan ro'mol",
     "asboblar": "mato bo'yoqlari, qolip (bosma taxta), cho'tka, abrband uchun iplar va bog'ich",
     "qidiruv": ["abrband usuli", "matoga naqsh bosish", "mato bo'yash usullari"]},
]
DARAJALAR = ["Boshlang'ich", "O'rta", "Murakkab"]
# Texnik topshiriq: mato-tikuvchilikka bevosita aloqasi yo'q hunarlar kiritilmaydi
TAQIQLANGAN = ("naqqosh", "gilam", "misgar", "miskor", "kulol", "yog'och", "o'ymakor", "zargar", "temir")


def yonalishlar(hammasi=False):
    """Admin o'zgartirishlari (nom, yashirish, yangi yo'nalish) qo'llangan ro'yxat."""
    soz = DATA.setdefault("akademiya", {"nomlar": {}, "yashirin": [], "qoshimcha": []})
    q = []
    for y in YO_NALISHLAR + soz.get("qoshimcha", []):
        y = dict(y, nom=soz["nomlar"].get(y["kod"], y["nom"]))
        y["yashirin"] = y["kod"] in soz.get("yashirin", [])
        if hammasi or not y["yashirin"]:
            q.append(y)
    return q


def yonalish(kod):
    return next((y for y in yonalishlar(True) if y["kod"] == kod), None)


def yonalish_darslari(y):
    """Admin qo'shgan darslar (eski yozuvlar nom bo'yicha ham topiladi), darajasi bo'yicha tartiblangan."""
    ds = [d for d in DATA.get("darslar", []) if d.get("hunar") in (y["kod"], y["nom"]) and not d.get("yashirin")]
    return sorted(ds, key=lambda d: DARAJALAR.index(d.get("daraja")) if d.get("daraja") in DARAJALAR else 0)


def video_havolalar(y):
    """Ishlaydigan YouTube qidiruv havolalari: har daraja uchun to'liq videolar va Shorts."""
    q = []
    for i, soz in enumerate(y.get("qidiruv", [y["nom"]])):
        d = DARAJALAR[min(i, 2)]
        q.append({"daraja": d, "nom": soz, "url": YT + urllib.parse.quote(soz), "tur": "video"})
    q.append({"daraja": "Shorts", "nom": y["nom"] + " — Shorts",
              "url": YT + urllib.parse.quote(y.get("qidiruv", [y["nom"]])[0] + " shorts") + "&sp=EgIYAQ%253D%253D",
              "tur": "shorts"})
    return q


# eski nomlar bilan moslik (bot menyusi va ilova)
HUNARLAR = [y["nom"] for y in YO_NALISHLAR]
QIDIRUV = {y["nom"]: y["qidiruv"][0] for y in YO_NALISHLAR}


def akademiya(uid):
    q = [[(y["nom"] + " (" + str(len(yonalish_darslari(y))) + ")", "ak_" + y["kod"])] for y in yonalishlar()]
    yubor(uid, "🎓 <b>Hunarmandchilik akademiyasi</b>\n\nMato, tikuvchilik, kashta va to'qimachilik "
               "bo'yicha darslar. Yo'nalishni tanlang:", kb=tugmalar(q))


def hunar_darslari(uid, kod):
    y = yonalish(kod)
    if not y:
        return
    from core import api
    yubor(uid, "🎓 <b>" + y["nom"] + "</b>\n" + y["tanishtiruv"] + "\n\n"
               "🧵 <b>Nimalar tayyorlanadi:</b> " + y["buyumlar"] + "\n"
               "🧰 <b>Kerakli asbob va materiallar:</b> " + y["asboblar"])
    ds = yonalish_darslari(y)
    for d in ds[:15]:
        izoh = "▶️ <b>" + d["nom"] + "</b> · " + d.get("daraja", "") + ("\n" + d["tavsif"] if d.get("tavsif") else "")
        if d.get("video"):
            api("sendVideo", chat_id=uid, video=d["video"], caption=izoh, parse_mode="HTML")
        else:
            yubor(uid, izoh + "\n" + d.get("havola", ""))
    yubor(uid, "📺 <b>YouTube'dagi darslar</b> (darajalar bo'yicha):\n" + "\n".join(
        "• " + v["daraja"] + ": " + v["url"] for v in video_havolalar(y)))
    ustalar = [(u, (p.get("ustaxona") or "").strip("-") or p.get("ism") or "Hunarmand")
               for u, p in DATA["foydalanuvchilar"].items()
               if p.get("rol") == "usta" and p.get("tasdiq") and not p.get("bloklangan")
               and y["nom"].lower()[:5] in ((p.get("ixtisos") or "") + " " + (p.get("yonalish") or "")).lower()]
    if ustalar:
        yubor(uid, "🪡 Shu yo'nalishdagi Chevar AI hunarmandlari:",
              kb=tugmalar([[(n, "upr_" + u)] for u, n in ustalar[:10]]))


def dars_qosh_boshla(uid):
    holat(uid, "dars", dars={})
    saqla()
    yubor(uid, "🎓 <b>Yangi dars</b> — qaysi yo'nalish?",
          kb=tugmalar([[(y["nom"], "dq_" + y["kod"])] for y in yonalishlar(True)]))


def dars_hunar(uid, kod):
    h = holat_ol(uid)
    if h.get("bosqich") != "dars" or not yonalish(kod):
        return
    h["dars"] = {"hunar": kod}
    saqla()
    yubor(uid, "📶 Darajasi?", kb=tugmalar([[(d, "dd_" + str(i))] for i, d in enumerate(DARAJALAR)]))


def dars_daraja(uid, i):
    h = holat_ol(uid)
    if h.get("bosqich") != "dars" or "hunar" not in h.get("dars", {}):
        return
    h["dars"]["daraja"] = DARAJALAR[int(i)]
    saqla()
    yubor(uid, "📝 Dars nomi? (masalan: «Zardo'zlik: 1-dars, asboblar»)")


def dars_davom(uid, msg, matn):
    """Admin: yo'nalish → daraja → nom → tavsif → video (fayl) yoki havola."""
    h = holat_ol(uid)
    d = h.get("dars", {})
    if "hunar" not in d or "daraja" not in d:
        yubor(uid, "Avval yo'nalish va darajani tugma bilan tanlang.")
        return
    if "nom" not in d:
        d["nom"] = matn[:120]
        saqla()
        yubor(uid, "✏️ Qisqa tavsif? (yo'q bo'lsa «-»)")
        return
    if "tavsif" not in d:
        d["tavsif"] = "" if matn.strip() == "-" else matn[:400]
        saqla()
        yubor(uid, "🎬 Endi videoni yuboring yoki havola (YouTube va h.k.) yozing.")
        return
    video = (msg.get("video") or msg.get("document") or {}).get("file_id", "")
    havola = matn if matn.startswith("http") else ""
    if not video and not havola:
        yubor(uid, "Video fayl yuboring yoki http bilan boshlanadigan havola yozing.")
        return
    d.update({"video": video, "havola": havola, "id": len(DATA.setdefault("darslar", [])) + 1,
              "qoshildi": vaqt()})
    DATA["darslar"].append(d)
    holat_tozala(uid)
    saqla()
    yubor(uid, "✅ Dars qo'shildi: <b>" + d["nom"] + "</b> (" + yonalish(d["hunar"])["nom"] + ", " + d["daraja"] + ")")


# =====================  Kataloglar menyusi  =====================

def kataloglar(uid):
    q = [[("🧵 Milliy matolar", "kt_mato")], [("📐 O'lchamlar", "kt_olcham")],
         [("🎓 Hunarmandchilik akademiyasi", "kt_akad")]]
    if admin_mi(uid):
        q.append([("➕ Akademiyaga dars qo'shish", "kt_dq")])
    yubor(uid, "📚 <b>Kataloglar</b>", kb=tugmalar(q))
