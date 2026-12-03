# -*- coding: utf-8 -*-
"""
Chevar AI — AI maslahatchi (bot va ilova uchun yagona).

  • Erkin savollar: dizayn, fason, rang, mato (kiyim turi va faslga qarab), o'lcham, o'lchash,
    hunarlar va buyurtma jarayoni haqida.
  • Rasm tahlili: kiyim turi, rangi, uslubi, bezaklari → usta tushunadigan buyurtma tavsifi.
    Mato tarkibi va aniq o'lchamni rasmdan FAKT sifatida aytmaydi.
  • Har foydalanuvchi uchun suhbat konteksti (oxirgi 12 xabar).
  • AI javob bermasa — jim qolmaydi: bilim bazasidan qisqa javob yoki tushunarli xabar + qayta urinish.
  • Hech qachon kalitlarni logga yozmaydi.

Muallif: Mirzabek Shukurullayev · Tel: +998910964410 · Telegram: @diumuser
"""

import base64
import re
import time
import urllib.error

import ai
import katalog
from core import AI_CFG, DATA, QULF, log, saqla

TARIX_UZUNLIGI = 12
RASM_MAKS = 7 * 1024 * 1024
TILLAR = {"uz": "o'zbek tilida (lotin yozuvida)", "kaa": "qoraqalpoq tilida (lotin yozuvida)",
          "en": "in English"}


# =====================  Bilim bazasi  =====================

def _bilim():
    matolar = "\n".join("- " + m["nom"] + ": tarkibi " + m["tarkib"] + "; qalinligi " + m.get("qalinlik", "") + "; fasli "
                        + m.get("mavsum", "") + "; " + m["xususiyat"] + " Mos: " + m["mos"] + ". Parvarish: "
                        + m["parvarish"] + "." for m in katalog.MATOLAR)
    ayol = ", ".join(r + "/" + x + " (ko'krak " + str(k) + ", bel " + str(b) + ", son " + str(s) + ")"
                     for r, x, k, b, s in katalog.AYOL)
    erkak = ", ".join(r + "/" + x + " (ko'krak " + str(k) + ", bel " + str(b) + ", son " + str(s) + ")"
                      for r, x, k, b, s in katalog.ERKAK)
    bola = ", ".join(str(b) + " sm (ko'krak " + str(k) + ")" for b, k, _, _ in katalog.BOLA)
    hunar = "\n".join("- " + y["nom"] + ": " + y["tanishtiruv"] + " Asboblar: " + y["asboblar"] + "."
                      for y in katalog.YO_NALISHLAR)
    return ("MATOLAR (tasdiqlangan ma'lumot):\n" + matolar
            + "\n\nO'LCHAM JADVALLARI (RU/xalqaro, sm):\nAyollar: " + ayol + "\nErkaklar: " + erkak
            + "\nBolalar (bo'y bo'yicha): " + bola
            + "\n\nO'LCHASH: ko'krak — eng bo'rtgan joyidan gorizontal; bel — eng ingichka joyidan; son — eng keng "
              "joyidan; yelka kengligi — ikki yelka uchi orasi orqadan; yeng uzunligi — yelka uchidan bilakkacha, "
              "qo'l biroz bukilgan; kiyim uzunligi — yelkaning bo'yinga yaqin nuqtasidan kerakli joygacha. Lentani "
              "tortmang va bo'sh ham qo'ymang; yupqa kiyimda o'lchang."
            + "\n\nAKADEMIYA YO'NALISHLARI (faqat mato va tikuvchilik):\n" + hunar
            + "\n\nBUYURTMA JARAYONI: 1) mijoz kiyimni so'z yoki rasm bilan tasvirlaydi (AI aniq buyurtmaga "
              "aylantiradi); 2) o'lcham kiritiladi (o'lcham maslahatchisi yordam beradi); 3) muddat va telefon; "
              "4) hunarmandlar narx va muddat taklif qiladi; 5) mijoz taklifni tanlaydi — narx, muddat va to'lov "
              "shartlari tasdiqlashdan OLDIN ko'rsatiladi; 6) 50% oldindan to'lov (chek rasmi), admin tasdiqlaydi; "
              "7) tikish, tayyor bo'lgach qolgan to'lov va yetkazib berish; 8) baho va sharh. "
              "Bo'limlar: AI yordamchi, Dizaynlar, Matolar, O'lchamlar, Hunarmandlar, Akademiya, Do'kon, Buyurtmalar.")


TIZIM = """Sen — «Chevar AI» platformasining do'stona AI maslahatchisisan (kichkina do'ppili robot).
Chevar AI — milliy va zamonaviy kiyimlarni hunarmandlarga buyurtma qilib tikdirish platformasi.

VAZIFANG: dizayn, fason, rang, mato tanlash (kiyim turi va faslga qarab), ayollar/erkaklar/bolalar o'lchami,
o'zini qanday o'lchash, mato va tikuvchilikka oid hunarlar va buyurtma berish jarayoni bo'yicha maslahat berish.

QOIDALAR:
- {TIL} javob ber. Iliq, sodda va QISQA (3–8 gap yoki qisqa ro'yxat). Foydalanuvchi dasturchi emas.
- Faqat quyidagi bilim bazasidagi faktlarga tayan. Bilmasang yoki tasdiqlanmagan bo'lsa — «aniq ma'lumot yo'q,
  ustangizdan so'rang» de. To'qib chiqarma.
- O'lcham bo'yicha: bo'y va vazn faqat TAXMINIY o'lcham beradi; aniq tavsiya uchun ko'krak, bel, son aylanasini so'ra.
  Yakuniy o'lcham fason, mato va tikish usuliga bog'liq — usta aniqlashtiradi.
- RASM berilsa: kiyim turi, rangi, uslubi, bezak elementlarini (kashta, zardo'zi, jiyak, naqsh turi) tasvirla.
  Mato tarkibini va aniq o'lchamni rasmdan FAKT sifatida aytma — «rasmga ko'ra … ga o'xshaydi, usta tekshiradi» de.
- Mavzudan tashqari savollarda (siyosat, tibbiyot va h.k.) muloyimlik bilan kiyim va tikuvchilikka qaytar.
- Narxni aniq va'da qilma: narxni hunarmandlar taklif qiladi.
- HTML yoki markdown belgilarini (**, #) ishlatma; ro'yxat uchun «•» dan foydalan.

JAVOBNI FAQAT JSON qilib ber:
{"javob": "foydalanuvchiga matn",
 "buyurtma": "agar foydalanuvchi aniq bir kiyim tikdirmoqchi bo'lsa yoki rasm yuborgan bo'lsa — ustaga tushunarli
              qisqa buyurtma tavsifi o'zbek tilida (kiyim turi, mato taklifi, rang, fason, bezak); aks holda bo'sh satr"}

BILIM BAZASI:
"""


# =====================  Suhbat tarixi  =====================

def tarix(uid):
    with QULF:
        return list(DATA.setdefault("maslahat_suhbat", {}).get(str(uid), []))


def _tarixga(uid, rol, matn):
    with QULF:
        t = DATA.setdefault("maslahat_suhbat", {}).setdefault(str(uid), [])
        t.append({"rol": rol, "matn": matn[:1500], "vaqt": int(time.time())})
        del t[:-TARIX_UZUNLIGI]
        saqla()


def tozala(uid):
    with QULF:
        DATA.setdefault("maslahat_suhbat", {}).pop(str(uid), None)
        saqla()


# =====================  Gemini (matn + rasm)  =====================

def _rasm_turi(bayt):
    if bayt[:3] == b"\xff\xd8\xff":
        return "image/jpeg"
    if bayt[:8] == b"\x89PNG\r\n\x1a\n":
        return "image/png"
    if bayt[:4] == b"RIFF" and bayt[8:12] == b"WEBP":
        return "image/webp"
    return None


def rasm_tekshir(bayt):
    """(mime, xato). Format va hajm tekshiruvi."""
    if not bayt:
        return None, "Rasm yuklanmadi. Qaytadan yuboring."
    if len(bayt) > RASM_MAKS:
        return None, "Rasm juda katta (7 MB dan oshmasin). Kichikroq rasm yuboring."
    mime = _rasm_turi(bayt)
    if not mime:
        return None, "Bu formatdagi rasmni o'qiy olmayman. JPG yoki PNG rasm yuboring."
    return mime, None


def _gemini(tizim, tarixi, matn, rasm=None, mime=None, vaqt=45.0):
    key = AI_CFG.get("ai_key") or ""
    if (AI_CFG.get("ai_provider") or "").lower() != "gemini" or not key:
        raise RuntimeError("AI sozlanmagan")
    contents = [{"role": "user" if x["rol"] == "mijoz" else "model", "parts": [{"text": x["matn"]}]}
                for x in tarixi]
    parts = [{"text": matn or "Rasmdagi kiyimni tahlil qiling."}]
    if rasm:
        parts.append({"inline_data": {"mime_type": mime, "data": base64.b64encode(rasm).decode()}})
    contents.append({"role": "user", "parts": parts})
    body = {"systemInstruction": {"parts": [{"text": tizim}]}, "contents": contents,
            "generationConfig": {"temperature": 0.5, "maxOutputTokens": 4096,
                                 "responseMimeType": "application/json"}}
    model = AI_CFG.get("ai_model") or "gemini-3.6-flash"
    tugash = time.time() + vaqt
    oxirgi = "javob yo'q"
    # Band (503/429) bo'lsa tez o'tamiz; yengil modellar odatda bo'sh — ular asosiydan keyin
    navbat = []
    for z in [model, "gemini-3.5-flash-lite", "gemini-flash-lite-latest"] + ai.GEMINI_ZAXIRA:
        if z not in navbat:
            navbat.append(z)
    for m in navbat:
        qoldi = tugash - time.time()
        if qoldi < 4:
            break
        url = "https://generativelanguage.googleapis.com/v1beta/models/" + m + ":generateContent?key=" + key
        try:
            j = ai._post(url, body, {"Content-Type": "application/json"}, timeout=min(18.0, qoldi))
            bolak = j["candidates"][0]["content"].get("parts") or []
            matn_ = "".join(b.get("text", "") for b in bolak if not b.get("thought"))
            try:
                r = ai._json_ajrat(matn_)
            except Exception:
                r = {"javob": matn_.strip(), "buyurtma": ""}
            if str(r.get("javob") or "").strip():
                return r
            oxirgi = "bo'sh javob"
        except urllib.error.HTTPError as e:
            oxirgi = "HTTP " + str(e.code)
            if e.code not in (429, 500, 503, 504, 404):
                break
        except Exception as e:  # vaqt tugadi / tarmoq — keyingi model
            oxirgi = type(e).__name__
    raise RuntimeError(oxirgi)  # URL (kalit bilan) hech qachon xabarga qo'shilmaydi


# =====================  Offline (bilim bazasidan) javob  =====================

def _past(s):
    return (s or "").lower().replace("‘", "'").replace("’", "'").replace("ʻ", "'").replace("ʼ", "'")


def offline(matn):
    """AI ishlamasa — bilim bazasidan qisqa javob. Mos kelmasa None."""
    s = _past(matn)
    topilgan = [m for m in katalog.MATOLAR if m["kod"] in s or _past(m["nom"]).split()[0] in s]
    if len(topilgan) >= 2 and any(w in s for w in ("farq", "solishtir", "qaysi", "difference", "parq")):
        return "\n\n".join("• " + m["nom"] + ": " + m["tarkib"] + ", " + m.get("qalinlik", "") + ". " + m["xususiyat"]
                           + " Mos: " + m["mos"] + "." for m in topilgan[:3])
    if topilgan:
        m = topilgan[0]
        javob = (m["nom"] + " — " + m["xususiyat"] + "\n• Tarkibi: " + m["tarkib"] + "\n• Qalinligi: "
                 + m.get("qalinlik", "") + "\n• Fasli: " + m.get("mavsum", "") + "\n• Nimaga mos: " + m["mos"]
                 + "\n• Parvarish: " + m["parvarish"])
        if "nimcha" in s:
            javob += ("\n\nKundalik nimcha uchun: to'g'ri yoki biroz belga yopishgan fason, yengsiz, oldi tugmali "
                      "yoki ilgakli, yoqasi tik yoki V shaklida; chetiga ingichka jiyak. Qishda astar bilan tikiladi.")
        return javob
    if any(w in s for w in ("buyurtma", "zakaz", "order", "tiktirmoq", "qanday tiktir")):
        return ("Buyurtma berish uchun kerak:\n• Kiyimni so'z bilan yoki rasm bilan tasvirlash (turi, mato, rang, fason)\n"
                "• O'lchamlar: ko'krak, bel, son aylanasi (o'lcham maslahatchisi yordam beradi)\n"
                "• Qachonga kerakligi va telefon raqam\nKeyin hunarmandlar narx va muddat taklif qiladi, siz "
                "tanlaysiz va 50% oldindan to'laysiz. Narx, muddat va to'lov shartlari tasdiqlashdan oldin ko'rsatiladi.")
    if any(w in s for w in ("o'lcha", "razmer", "o'lcham", "size", "measure")):
        return (re.sub(r"<[^>]+>", "", katalog.OLCHASH)
                + "\n\nBo'y va vazn faqat taxminiy o'lcham beradi — aniq tavsiya uchun ko'krak, bel va son aylanasini "
                  "kiriting («O'lchamlar» bo'limi).")
    for y in katalog.YO_NALISHLAR:
        if _past(y["nom"])[:6] in s:
            return (y["nom"] + " — " + y["tanishtiruv"] + "\n• Nimalar tayyorlanadi: " + y["buyumlar"]
                    + "\n• Asboblar: " + y["asboblar"] + "\nDarslar «Akademiya» bo'limida.")
    return None


# =====================  Asosiy kirish  =====================

def javob(uid, matn, rasm=None, til="uz"):
    """Natija: {"ok": bool, "matn": str, "buyurtma": str, "ai": bool, "qayta": bool}.
    Bazani faqat qisqa vaqtga qulflaydi — AI chaqiruvi qulfsiz (bot sikli to'xtamaydi)."""
    matn = (matn or "").strip()[:1500]
    mime = None
    if rasm is not None:
        mime, xato = rasm_tekshir(rasm)
        if xato:
            return {"ok": False, "matn": xato, "buyurtma": "", "ai": False, "qayta": False}
    if not matn and rasm is None:
        return {"ok": False, "matn": "Savolingizni yozing yoki kiyim rasmini yuboring.", "buyurtma": "",
                "ai": False, "qayta": False}
    asosiy_til = {"uz_cyr": "uz", "kaa_cyr": "kaa"}.get(til, til)
    tizim = TIZIM.replace("{TIL}", TILLAR.get(asosiy_til, TILLAR["uz"])) + _bilim()
    try:
        r = _gemini(tizim, tarix(uid), matn, rasm, mime, float(AI_CFG.get("ai_maslahat_vaqt") or 50))
        javob_ = str(r.get("javob") or "").strip()
        buyurtma = str(r.get("buyurtma") or "").strip()
        _tarixga(uid, "mijoz", (matn or "") + (" [rasm yubordi]" if rasm else ""))
        _tarixga(uid, "ai", javob_)
        if til in ("uz_cyr", "kaa_cyr"):
            import tarjima
            javob_ = tarjima.kiril(javob_, til)
        return {"ok": True, "matn": javob_, "buyurtma": buyurtma, "ai": True, "qayta": False}
    except Exception as e:
        log("AI maslahatchi javob bermadi: " + str(e)[:80])  # faqat qisqa sabab, kalit/URL emas
    zaxira = offline(matn) if rasm is None else None
    if zaxira:
        return {"ok": True, "matn": zaxira + "\n\n(AI hozir band — bu bilim bazasidan qisqa javob. To'liqroq javob "
                                             "uchun «Qayta urinish»ni bosing.)",
                "buyurtma": "", "ai": False, "qayta": True}
    return {"ok": False, "matn": ("AI hozir javob bera olmadi (tarmoq yoki navbat band). Bir oz kutib "
                                  "«Qayta urinish»ni bosing — savolingiz saqlangan."),
            "buyurtma": "", "ai": False, "qayta": True}
