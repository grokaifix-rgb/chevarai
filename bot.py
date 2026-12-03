# -*- coding: utf-8 -*-
"""
Chevar AI — hunarmand, mijoz va do'konni bir joyga bog'lovchi Telegram bot.

Uch bo'lim:
  🤖 AI bo'limi     — mijoz oddiy tilda yozadi, bot aniq buyurtma varaqasini
                      tayyorlab hunarmandlarga uzatadi (o'lchov bo'yicha tikish)
  👗 Dizaynlar      — tayyor namunalar, mijoz yoqqanini tanlab o'ziga tiktiradi
  🛍 Do'kon         — o'lchami aniq tayyor mahsulotlar, savat va yetkazib berish

Qo'shimcha kutubxona kerak emas — faqat Python 3.
Ishga tushirish:  python3 bot.py

Muallif: Mirzabek Shukurullayev · Tel: +998910964410 · Telegram: @diumuser
"""

import re
import sys
import time
import traceback

import ai
import admin
import dokon
import usta
import tarjima
import kuzatuv
import suhbat
import zaxira
import katalog
from core import (ADMINLAR, ALOQA_TEL, ALOQA_TG, BOSH_ADMIN, DATA, KARTA,
                  KARTA_EGASI, OLDINDAN, PLATFORMA, TOKEN, adminlarga, admin_mi,
                  api, holat, holat_ol, holat_tozala, log, menyu_tugmalari,
                  mijoz_narxi, profil, pul, saqla, tahrirla, tasdiqlangan_ustalar,
                  tugmalar, vaqt, yaxlit, yubor, javob_ber, AI_CFG, QULF,
                  esc, rasm_yubor)


# =====================  Menyular  =====================

SALOM = (
    "🧵 <b>" + PLATFORMA + "</b> — milliy tikuvchilik platformasi\n\n"
    "Bu yerda uch xil yo'l bilan kiyim olasiz:\n\n"
    "🤖 <b>AI bilan buyurtma</b> — xohishingizni o'z so'zingiz bilan aytasiz,\n"
    "    bot uni aniq buyurtmaga aylantirib hunarmandga yetkazadi\n\n"
    "👗 <b>Dizaynlar</b> — tayyor namunalardan yoqqanini tanlaysiz,\n"
    "    o'z o'lchamingizga tikib beriladi\n\n"
    "🛍 <b>Do'kon</b> — o'lchami aniq tayyor mahsulotlar,\n"
    "    savatga solib sotib olasiz, uyingizgacha yetkazamiz\n\n"
    "Quyidagi tugmalardan boshlang 👇"
)

ADMIN_SALOM = (
    "🛠 <b>" + PLATFORMA + " — boshqaruv paneli</b>\n\n"
    "Bu yerdan platformani boshqarasiz: mahsulot va dizayn qo'shish,\n"
    "buyurtmalarni kuzatish, hunarmandlarni tasdiqlash, hisobot ko'rish.\n\n"
    "Botni mijoz ko'zi bilan sinab ko'rmoqchi bo'lsangiz —\n"
    "«👤 Mijoz rejimiga o'tish» tugmasini bosing."
)

MIJOZ_MENYU = menyu_tugmalari([
    ["🤖 AI yordamchi", "✂️ Buyurtma berish"],
    ["👗 Dizaynlar", "🛍 Do'kon"],
    ["🧵 Matolar", "📐 O'lchamlar"],
    ["🪡 Hunarmandlar", "🎓 Akademiya"],
    ["📦 Buyurtmalarim", "🛒 Savatim"],
    ["ℹ️ Yordam", "🌐 Til"],
])

USTA_MENYU = menyu_tugmalari([
    ["📋 Yangi buyurtmalar"],
    ["🧾 Mening ishlarim", "👤 Profilim"],
    ["🖼 Portfolio", "⏸ Dam olish"],
    ["🤖 AI yordamchi", "🛍 Do'kon"],
    ["📚 Kataloglar", "🌐 Til"],
])

# Admin uchun butunlay alohida panel — mijoz tugmalari aralashmaydi
ADMIN_MENYU = menyu_tugmalari([
    ["📊 Statistika"],
    ["🤖 Tikish buyurtmalari", "🛍 Do'kon buyurtmalari"],
    ["🛒 Mahsulot qo'shish", "👗 Dizayn qo'shish"],
    ["🪡 Hunarmandlar", "👥 Foydalanuvchilar"],
    ["📋 Ro'yxat", "💾 Zaxira"],
    ["👤 Mijoz rejimiga o'tish"],
])


# Admin mijoz rejimiga o'tganda — mijoz tugmalari + panelga qaytish
MIJOZ_MENYU_ADMIN = menyu_tugmalari([
    ["🤖 AI yordamchi", "✂️ Buyurtma berish"],
    ["👗 Dizaynlar", "🛍 Do'kon"],
    ["🧵 Matolar", "📐 O'lchamlar"],
    ["🪡 Hunarmandlar", "🎓 Akademiya"],
    ["📦 Buyurtmalarim", "🛒 Savatim"],
    ["🛠 Admin panelga qaytish"],
])


def ilova_tugmasi():
    import os as _os
    from core import CFG as _cfg
    url = _os.getenv("WEBAPP_URL") or _cfg.get("webapp_url")
    return {"inline_keyboard": [[{"text": "📱 Ilovani ochish", "web_app": {"url": url}}]]} if url else None


def salom(uid):
    """Banner rasm + salom matni + menyu."""
    banner = DATA.get("media", {}).get("banner")
    if banner:
        from core import rasm_yubor as _ry
        r = _ry(uid, banner)
        if r:
            yubor(uid, SALOM, menyu=menyu(uid))
            _ilova_taklif(uid)
            return
    yubor(uid, SALOM, menyu=menyu(uid))
    _ilova_taklif(uid)


def _ilova_taklif(uid):
    kb = ilova_tugmasi()
    if kb:
        yubor(uid, "📱 Hammasi ilovada ham bor — rasmlar, savat va buyurtmalar bir ekranda.", kb=kb)


def banner_yukla():
    """rasmlar/brend/banner.jpg ni bir marta Telegramga yuklab, file_id saqlaydi."""
    import os
    from core import rasm_yuklash
    yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rasmlar", "brend", "banner.jpg")
    m = DATA.setdefault("media", {})
    if m.get("banner") or not os.path.exists(yol):
        return
    try:
        m["banner"] = rasm_yuklash(BOSH_ADMIN, yol)
        saqla()
    except Exception as e:
        log("Banner yuklanmadi: " + str(e))


def menyu(uid):
    """Har bir rol o'z panelini ko'radi: admin / hunarmand / mijoz."""
    p = profil(uid)
    if admin_mi(uid):
        return MIJOZ_MENYU_ADMIN if p.get("rejim") == "mijoz" else ADMIN_MENYU
    if p.get("rol") == "usta":
        return USTA_MENYU
    return MIJOZ_MENYU


YORDAM = (
    "ℹ️ <b>" + PLATFORMA + " qanday ishlaydi</b>\n\n"
    "<b>🤖 AI bilan buyurtma</b>\n"
    "1. Kiyim haqida o'z so'zingiz bilan yozasiz\n"
    "2. Bot savol berib aniq varaqa tayyorlaydi\n"
    "3. Hunarmandlar narx va muddat taklif qiladi\n"
    "4. Siz tanlaysiz, " + str(int(OLDINDAN)) + "% oldindan to'lov\n"
    "5. Tayyor bo'lgach qolgan to'lov\n\n"
    "<b>👗 Dizaynlar</b>\n"
    "Tayyor namunani tanlaysiz, faqat o'lchamingizni berasiz\n\n"
    "<b>🛍 Do'kon</b>\n"
    "Tayyor mahsulot — o'lcham tanlaysiz, savatga solasiz,\n"
    "to'laysiz va manzilingizga yetkaziladi\n\n"
    "📞 Aloqa: " + ALOQA_TEL + " · " + ALOQA_TG + "\n"
    "Buyruqlar: /start /buyurtma /dizayn /dokon /savat /usta /yordam"
)


FAQ = [
    ("Narxni kim belgilaydi?",
     "Narx va muddatni hunarmand taklif qiladi. AI narx yoki muddatni o'zi o'ylab topmaydi. "
     "Siz takliflardan birini tanlaysiz."),
    ("To'lov qanday?",
     str(int(OLDINDAN)) + "% oldindan, qolgani kiyim tayyor bo'lgach. Kartaga o'tkazib, chek rasmini "
     "yuborasiz — administrator tekshiradi."),
    ("Buyurtmamni qanday kuzataman?",
     "«📦 Buyurtmalarim» → «📍 Kuzatish». Har bosqich sanasi bilan ko'rinadi."),
    ("Javobimni o'zgartirmoqchiman",
     "Buyurtma kartasida «✏️ O'zgartiraman» tugmasini bosing yoki «boshqa rang» kabi yozing."),
    ("Kiyim yoqmasa nima bo'ladi?",
     "Hunarmandga bot orqali yozing yoki operatorga murojaat qiling — kelishib hal qilamiz."),
]


def yordam(uid):
    q = [YORDAM, "", "❓ <b>Ko'p so'raladigan savollar</b>"]
    for savol, javob in FAQ:
        q.append("\n<b>" + savol + "</b>\n" + javob)
    yubor(uid, "\n".join(q), kb=tugmalar([[("📞 Operatorga yozish", "opr")]]))


def operatorga_boshla(uid, izoh=""):
    holat(uid, "operator", operator_izoh=izoh)
    saqla()
    yubor(uid, "📞 Muammoingiz yoki savolingizni bitta xabarda yozing — operatorimiz javob beradi.\n"
               "<i>Bekor qilish: /bekor</i>")


def operatorga_yubor(uid, matn):
    h = holat_ol(uid)
    izoh = h.get("operator_izoh", "")
    holat_tozala(uid)
    saqla()
    p = profil(uid)
    adminlarga("📞 <b>Operatorga murojaat</b>\n"
               "👤 <a href=\"tg://user?id=" + str(uid) + "\">" + (p.get("ism") or "Foydalanuvchi") + "</a>"
               + (" (@" + p["username"] + ")" if p.get("username") else "") + "\n"
               + ("<i>" + izoh + "</i>\n" if izoh else "") + "\n" + matn,
               kb=tugmalar([[("↩️ Javob yozish", "opj_" + str(uid))]]))
    yubor(uid, "✅ Xabaringiz operatorga yuborildi. Tez orada javob beramiz.", menyu=menyu(uid))


# =====================  AI BO'LIMI: buyurtma yig'ish  =====================

# =====================  AI yordamchi (maslahatchi)  =====================

_AI_BAND = set()  # hozir javob kutayotgan foydalanuvchilar


def ai_yordamchi(uid):
    holat(uid, "ai")
    saqla()
    yubor(uid, "🤖 <b>AI yordamchi</b>\n\nSalom! Men Chevar AI maslahatchisiman. Savol bering yoki kiyim "
               "rasmini yuboring:\n• qaysi fason, rang va mato mos?\n• atlas, adras, shoyi farqi\n"
               "• o'lchamni qanday olaman?\n• buyurtma uchun nimalar kerak?\n\n"
               "<i>Rasm yuborsangiz — kiyim turi, rangi, uslubi va bezaklarini tahlil qilib, ustaga "
               "tushunarli buyurtma tavsifini tuzaman.</i>",
          kb=tugmalar([[("✂️ Buyurtma berish", "aib_0"), ("🧹 Yangi suhbat", "aiy")]]))


def _ai_tugmalar(uid, r):
    q = []
    if r.get("qayta"):
        q.append([("🔄 Qayta urinish", "air")])
    if r.get("buyurtma"):
        q.append([("✂️ Shu bo'yicha buyurtma berish", "aib_1")])
    q.append([("📐 O'lcham maslahati", "msb"), ("🧵 Matolar", "kt_mato")])
    til = profil(uid).get("til") or "uz"
    if til != "uz":
        royxat = [t for qator in q for t, _ in qator]
        tr = dict(zip(royxat, tarjima.tez(royxat, til)))
        q = [[(tr.get(t, t), d) for t, d in qator] for qator in q]
    return tugmalar(q)


def _ai_ishchi(uid, matn, file_id, til):
    """Fon oqimida: AI javobini kutadi, «yozmoqda…» ko'rsatib turadi. Bot sikli to'xtamaydi."""
    import threading as _th
    import maslahatchi
    tayyor = _th.Event()

    def _yozmoqda():
        while not tayyor.is_set():
            api("sendChatAction", chat_id=uid, action="typing")
            tayyor.wait(4.5)
    _th.Thread(target=_yozmoqda, daemon=True).start()
    try:
        rasm = None
        if file_id:
            import ilova
            try:
                rasm = ilova.rasm_ol(file_id) or b""
            except Exception:
                rasm = b""
        r = maslahatchi.javob(uid, matn, rasm, til)
    except Exception:
        log("AI yordamchi xatosi:\n" + traceback.format_exc())
        r = {"ok": False, "matn": "Kutilmagan xato yuz berdi. «Qayta urinish»ni bosing.", "qayta": True,
             "buyurtma": "", "ai": False}
    finally:
        tayyor.set()
    try:
        _ai_natija(uid, r, til)
    finally:
        _AI_BAND.discard(uid)


def _ai_natija(uid, r, til):
    with QULF:
        DATA.setdefault("maslahat_buyurtma", {})[str(uid)] = r.get("buyurtma") or ""
        saqla()
    from html import escape as _e

    def _h(s):
        return _e(s, quote=False)
    matn_ = _h(r["matn"])
    if not r.get("ai") and til != "uz":
        matn_ = tarjima.tez([matn_], til)[0]
    yubor(uid, ("🤖 " if r.get("ok") else "⚠️ ") + matn_
          + ("\n\n📝 <b>Buyurtma tavsifi:</b>\n<i>" + _h(r["buyurtma"]) + "</i>" if r.get("buyurtma") else ""),
          kb=_ai_tugmalar(uid, r), tarj=False)


def ai_sora(uid, matn, file_id=""):
    """Savolni (va rasmni) fon oqimida AI'ga beradi."""
    import threading as _th
    if uid in _AI_BAND:
        yubor(uid, "⏳ Oldingi savolingizga javob tayyorlanmoqda, biroz kuting…")
        return
    DATA.setdefault("maslahat_oxirgi", {})[str(uid)] = {"matn": matn, "file_id": file_id}
    saqla()
    _AI_BAND.add(uid)
    til = profil(uid).get("til") or "uz"
    _th.Thread(target=_ai_ishchi, args=(uid, matn, file_id, til), daemon=True).start()


def ai_buyurtmaga(uid, kontekstdan):
    """AI suhbatidagi tavsif bilan buyurtma oqimini boshlaydi."""
    tavsif = DATA.get("maslahat_buyurtma", {}).get(str(uid), "") if kontekstdan else ""
    buyurtma_boshla(uid)
    if tavsif:
        suhbat_davom(uid, tavsif)


def buyurtma_boshla(uid):
    holat(uid, "suhbat", karta=suhbat.yangi_karta())
    saqla()
    yubor(uid,
          "🤖 <b>AI bilan buyurtma</b>\n\n"
          "Nima kerakligini o'z so'zingiz bilan yozing — kiyim, sumka, kashta yoki aksessuar.\n"
          "Men mahsulotga mos savollar berib, aniq buyurtma kartasini tuzaman.\n\n"
          "<i>Masalan: «To'yga ko'k adras ko'ylak kerak» yoki «Adras qo'l sumka kerak»</i>\n\n"
          "<i>Bekor qilish: /bekor</i>")


def _karta(uid):
    h = holat_ol(uid)
    return h.setdefault("karta", suhbat.yangi_karta())


def savol_ber(uid):
    """Kartadagi yetishmagan birinchi maydonni so'raydi yoki kartani ko'rsatadi."""
    karta = _karta(uid)
    ks = suhbat.keyingi_savol(karta)
    if ks is None:
        karta["oxirgi"] = None
        saqla()
        varaqa_korsat(uid)
        return
    maydon, savol = ks
    karta["oxirgi"] = maydon
    saqla()
    if maydon == "tur":
        yubor(uid, "❓ " + savol, kb=tugmalar(suhbat.TUR_TUGMALARI))
        return
    yubor(uid, "❓ " + savol, kb=tugmalar([[("⏭ Farqi yo'q", "fy")]]))


def suhbat_davom(uid, matn):
    karta = _karta(uid)
    amal = suhbat.niyat(matn)
    if amal == "bekor":
        yubor(uid, "Buyurtmani bekor qilaymi?", kb=tugmalar([
            [("✅ Ha, bekor qilish", "v_bekor"), ("↩️ Yo'q, davom etamiz", "v_davom")]]))
        return
    if amal == "operator":
        operatorga_boshla(uid, "Buyurtma suhbatidan: " + matn)
        return
    if amal == "tahrir":
        if karta.get("tur"):
            yubor(uid, "✏️ Qaysi javobni o'zgartiramiz?", kb=tugmalar(suhbat.tahrir_tugmalari(karta)))
        else:
            savol_ber(uid)
        return
    if amal and amal.startswith("boshqa_"):
        maydon = amal[7:]
        if maydon == "mato" and karta.get("tur") in ("sumka", "aksessuar"):
            maydon = "material"
        if karta.get("tur") and maydon in dict(suhbat.TURLAR[karta["tur"]]["maydonlar"]):
            karta["maydonlar"].pop(maydon, None)
            # «boshqa rang — qizil» kabi bir xabarda yangi qiymat ham bo'lishi mumkin
            karta["oxirgi"] = maydon
            if "—" in matn or ":" in matn:  # «boshqa rang — qizil»
                suhbat.javobni_qabul(AI_CFG, re.split("[—:]", matn)[-1].strip(), karta)
            saqla()
            savol_ber(uid)
            return

    eski_tur = karta.get("tur")
    yubor(uid, "🤖 <i>O'ylayapman...</i>")
    suhbat.javobni_qabul(AI_CFG, matn, karta)
    if eski_tur and karta.get("tur") and karta["tur"] != eski_tur:
        yubor(uid, "🔄 Tushundim — endi <b>" + suhbat.TURLAR[karta["tur"]]["nom"].lower()
              + "</b> uchun savollar beraman.")
    saqla()
    savol_ber(uid)


def varaqa_korsat(uid):
    karta = _karta(uid)
    yubor(uid, "📝 <b>Buyurtma kartasi</b>\n\n" + suhbat.karta_matni(karta)
          + "\n\nHammasi to'g'rimi?",
          kb=tugmalar([
              [("✅ To'g'ri, davom etamiz", "v_ok")],
              [("✏️ O'zgartiraman", "v_tahrir")],
              [("❌ Bekor qilish", "v_bekor")],
          ]))


OLCHAM_SAVOLLARI = list(suhbat.OLCHAM_SAVOL.items())


def olchamga_otish(uid):
    """Tur uchun kerakli o'lchamlar (sumkaga — hech biri), keyin muddat."""
    h = holat_ol(uid)
    karta = _karta(uid)
    h["olcham"] = {}
    h["olcham_royxat"] = suhbat.TURLAR.get(karta.get("tur") or "", {}).get("olcham", [])
    saqla()
    if h["olcham_royxat"]:
        yubor(uid, "📏 Endi o'lchamlaringizni olamiz (aniq tikilishi uchun).")
    olcham_sora(uid, 0)


def olcham_sora(uid, indeks=0):
    h = holat_ol(uid)
    royxat = h.get("olcham_royxat", [])
    if indeks >= len(royxat):
        holat(uid, "muddat")
        saqla()
        yubor(uid, "🗓 Buyurtma qachonga kerak? "
                   "(masalan: «2 hafta ichida» yoki «15-oktabrga»)\n"
                   "<i>Aniq narx va muddatni hunarmand taklif qiladi.</i>")
        return
    holat(uid, "olcham", olcham_indeks=indeks)
    saqla()
    kb = tugmalar([[("🤖 O'lchamni maslahat bering", "msb")],
                   [("📐 O'lcham jadvali", "oj_menu"), ("📏 Qanday o'lchayman?", "oj_qanday")]]) \
        if indeks == 0 else None
    yubor(uid, suhbat.OLCHAM_SAVOL[royxat[indeks]], kb=kb)


def yakuniy_karta(uid):
    """Hunarmandga yuborishdan oldingi to'liq karta — mijoz tasdiqlamaguncha yuborilmaydi."""
    h = holat_ol(uid)
    holat(uid, "yakuniy")
    saqla()
    yubor(uid, "📋 <b>Yakuniy buyurtma kartasi</b>\n\n"
          + suhbat.karta_matni(_karta(uid), h.get("olcham"), h.get("muddat"))
          + "\n• <b>Telefon:</b> " + h.get("tel", "")
          + "\n\nHunarmandlarga yuboraymi? Ular narx va muddat taklif qiladi.",
          kb=tugmalar([[("✅ Tasdiqlayman, yuborilsin", "v_yubor")],
                       [("✏️ O'zgartiraman", "v_tahrir")],
                       [("❌ Bekor qilish", "v_bekor")]]))


def buyurtma_yarat(uid):
    h = holat_ol(uid)
    raqam = str(DATA["keyingi_raqam"])
    DATA["keyingi_raqam"] += 1

    b = {
        "raqam": raqam,
        "mijoz": int(uid),
        "mijoz_ism": profil(uid).get("ism") or "",
        "mijoz_tel": h.get("tel", ""),
        "tafsilot": suhbat.tafsilot(h.get("karta") or suhbat.yangi_karta()),
        "karta": h.get("karta"),
        "olcham": h.get("olcham", {}),
        "muddat": h.get("muddat", ""),
        "dizayn": h.get("dizayn", ""),
        "dizayn_rasm": h.get("dizayn_rasm", ""),
        "afzal_usta": str(h.get("afzal_usta") or ""),
        "holat": "yangi",
        "takliflar": {},
        "usta": None,
        "usta_narx": 0,
        "umumiy_narx": 0,
        "tolov": {"oldindan": 0, "qolgan": 0, "holat": "kutilmoqda"},
        "yaratildi": vaqt(),
        "tarix": [],
    }
    DATA["buyurtmalar"][raqam] = b
    holat_tozala(uid)
    saqla()

    yubor(uid,
          "✅ <b>Buyurtma qabul qilindi!</b>\n\n"
          "Raqami: <b>#" + raqam + "</b>\n\n" + buyurtma_matni(b) +
          "\n\n🪡 Buyurtmangiz hunarmandlarga yuborildi.\n"
          "Ular narx va muddat taklif qilishadi — tez orada xabar beramiz.",
          menyu=menyu(uid))

    ustalarga_yubor(b)
    adminlarga("🆕 Yangi tikish buyurtmasi <b>#" + raqam + "</b>\n\n"
               + buyurtma_matni(b, ichki=True))


def buyurtma_matni(b, ichki=False):
    if b.get("karta"):
        q = ["📝 <b>Buyurtma #" + b["raqam"] + "</b>", "",
             suhbat.karta_matni(b["karta"], b.get("olcham"), b.get("muddat"))]
        if b.get("dizayn"):
            q.append("• <b>Namuna kodi:</b> " + b["dizayn"])
        if ichki and b.get("mijoz_tel"):
            q.append("📞 <b>Mijoz:</b> " + b["mijoz_tel"])
        return "\n".join(q)
    q = ["📝 <b>Buyurtma #" + b["raqam"] + "</b>", "", ai.varaqa(b.get("tafsilot", {}))]
    o = b.get("olcham") or {}
    nomlar = {"boy": "Bo'y", "kokrak": "Ko'krak", "bel": "Bel", "son": "Son"}
    olch = [nom + ": " + str(o[k]) for k, nom in nomlar.items()
            if o.get(k) and o[k] != "-"]
    if olch:
        q.append("\n📏 <b>O'lchamlar:</b> " + ", ".join(olch))
    if b.get("muddat"):
        q.append("🗓 <b>Muddat:</b> " + b["muddat"])
    if b.get("dizayn"):
        q.append("👗 <b>Namuna kodi:</b> " + b["dizayn"])
    if ichki and b.get("mijoz_tel"):
        q.append("📞 <b>Mijoz:</b> " + b["mijoz_tel"])
    return "\n".join(q)


def ustalarga_yubor(b):
    ustalar = tasdiqlangan_ustalar()
    if not ustalar:
        adminlarga("⚠️ Tasdiqlangan hunarmand yo'q — #" + b["raqam"]
                   + " buyurtmasi hech kimga yuborilmadi.")
        return
    matn = ("🆕 <b>Yangi buyurtma</b>\n\n" + buyurtma_matni(b) +
            "\n\n💡 Narxingizni <b>o'z xarajatingiz + mehnatingiz</b> bo'yicha kiriting.\n"
            "Platforma o'z ustamasini alohida qo'shadi.")
    kb = tugmalar([[("💰 Narx taklif qilish", "n_" + b["raqam"])],
                   [("❌ Rad etish", "skip_" + b["raqam"])]])
    afzal = str(b.get("afzal_usta") or "")
    for uid in sorted(ustalar, key=lambda u: str(u) != afzal):  # mijoz tanlagan usta birinchi
        m = ("⭐️ <b>Mijoz aynan sizni tanladi!</b>\n" + matn) if str(uid) == afzal else matn
        if b.get("dizayn_rasm"):
            from core import rasm_yubor
            rasm_yubor(int(uid), b["dizayn_rasm"], m, kb)
        else:
            yubor(int(uid), m, kb=kb)


# =====================  HUNARMAND  =====================

USTA_SAVOLLARI = [
    ("ism", "👤 Ism-familiyangizni yozing:"),
    ("shahar", "📍 Qaysi shahar/tumandasiz?"),
    ("ixtisos", "🪡 Nima tikasiz? (masalan: milliy ko'ylak, chapan, kostyum)"),
    ("tajriba", "⏳ Necha yil tajribangiz bor?"),
    ("ustaxona", "🏠 Ustaxonangiz nomi? (bo'lmasa «-»)"),
    ("yonalish", "🧭 Yo'nalishingiz? (masalan: Tikuvchilik, Milliy kiyim tikish, Kashtachilik, Zardo'zlik, "
                 "Ko'rpachado'zlik, Do'ppido'zlik, Quroqchilik, To'quvchilik, Mato bezash)"),
    ("muddat", "🗓 Odatda bitta buyurtmani necha kunda tikasiz? (masalan: 7–10 kun)"),
    ("narx_shart", "💬 Narx bo'yicha shartlaringiz? (masalan: mato mijozdan, narx kelishiladi; 50% oldindan)"),
    ("tel", "📞 Telefon raqamingiz (masalan: +998901234567):"),
]


def usta_royxat_boshla(uid):
    p = profil(uid)
    if p.get("rol") == "usta" and p.get("tasdiq"):
        yubor(uid, "✅ Siz allaqachon tasdiqlangan hunarmandsiz.", menyu=USTA_MENYU)
        return
    if p.get("rol") == "usta" and not p.get("tasdiq"):
        yubor(uid, "⏳ Arizangiz ko'rib chiqilmoqda. Tasdiqlangach xabar beramiz.")
        return
    holat(uid, "usta_reg", usta_indeks=0, usta={})
    saqla()
    yubor(uid, "🪡 <b>Hunarmand sifatida ro'yxatdan o'tish</b>\n\n"
               "Bir necha savolga javob bering.\n<i>Bekor qilish: /bekor</i>\n\n"
               + USTA_SAVOLLARI[0][1])


def usta_reg_davom(uid, matn):
    h = holat_ol(uid)
    i = h.get("usta_indeks", 0)
    h.setdefault("usta", {})[USTA_SAVOLLARI[i][0]] = matn.strip()
    i += 1
    if i < len(USTA_SAVOLLARI):
        h["usta_indeks"] = i
        saqla()
        yubor(uid, USTA_SAVOLLARI[i][1])
        return

    p = profil(uid)
    p.update(h["usta"])
    p["rol"] = "usta"
    p["tasdiq"] = False
    holat_tozala(uid)
    saqla()

    yubor(uid, "✅ Arizangiz yuborildi!\n\n"
               "Administrator tekshirib chiqadi (odatda 1 kun ichida).\n"
               "Tasdiqlangach, yangi buyurtmalar sizga avtomatik kelib turadi.",
          menyu=MIJOZ_MENYU)

    adminlarga("🪡 <b>Yangi hunarmand arizasi</b>\n\n"
               "👤 " + p.get("ism", "") + "\n📍 " + p.get("shahar", "") + "\n"
               "🪡 " + p.get("ixtisos", "") + "\n⏳ Tajriba: " + str(p.get("tajriba", "")) + "\n"
               "📞 " + p.get("tel", "") + "\n🆔 <code>" + str(uid) + "</code>",
               kb=tugmalar([[("✅ Tasdiqlash", "utasdiq_" + str(uid)),
                             ("❌ Rad etish", "urad_" + str(uid))]]))


def narx_sora(uid, raqam):
    b = DATA["buyurtmalar"].get(raqam)
    if not b or b["holat"] != "yangi":
        yubor(uid, "Bu buyurtma allaqachon yopilgan.")
        return
    holat(uid, "narx", narx_raqam=raqam)
    if not b.get("korilmoqda"):
        b["korilmoqda"] = True
        yubor(b["mijoz"], "👀 #" + raqam + " — hunarmand buyurtmangizni ko'rib chiqmoqda.")
    saqla()
    yubor(uid, "💰 <b>#" + raqam + "</b> uchun narxingizni yozing (faqat son, so'mda).\n"
               "<i>Masalan: 500000</i>\n\nBekor qilish: /bekor")


def narx_qabul(uid, matn):
    son = "".join(c for c in matn if c.isdigit())
    if not son or int(son) < 10000:
        yubor(uid, "❗️ Narxni to'g'ri kiriting (kamida 10000). Masalan: 500000")
        return
    holat(uid, "narx_kun", narx_qiymat=int(son))
    saqla()
    yubor(uid, "🗓 Necha kunda tikib berasiz? (faqat son, masalan: 10)")


def kun_qabul(uid, matn):
    h = holat_ol(uid)
    raqam = h.get("narx_raqam")
    kun = "".join(c for c in matn if c.isdigit())
    if not kun:
        yubor(uid, "❗️ Kunlar sonini raqamda yozing. Masalan: 10")
        return

    b = DATA["buyurtmalar"].get(raqam)
    if not b or b["holat"] != "yangi":
        holat_tozala(uid)
        saqla()
        yubor(uid, "Bu buyurtma allaqachon yopilgan.", menyu=USTA_MENYU)
        return

    holat(uid, "narx_izoh", narx_kun=int(kun))
    saqla()
    yubor(uid, "💬 Mijozga qisqa izoh yozing (masalan: «Matoni o'zim topib beraman, "
               "astarli qilaman»).\nIzohsiz yuborish uchun «-» yozing.")


def izoh_qabul(uid, matn):
    h = holat_ol(uid)
    raqam = h.get("narx_raqam")
    b = DATA["buyurtmalar"].get(raqam)
    if not b or b["holat"] != "yangi":
        holat_tozala(uid)
        saqla()
        yubor(uid, "Bu buyurtma allaqachon yopilgan.", menyu=USTA_MENYU)
        return

    usta_narx = h["narx_qiymat"]
    kun = str(h.get("narx_kun", 0))
    izoh = "" if matn.strip() == "-" else matn.strip()[:300]
    b["takliflar"][str(uid)] = {"narx": usta_narx, "mijoz_narx": mijoz_narxi(usta_narx),
                                "kun": int(kun), "izoh": izoh, "vaqt": vaqt()}
    kuzatuv.belgila(b, "kelishilmoqda")
    holat_tozala(uid)
    saqla()

    yubor(uid, "✅ Taklifingiz yuborildi!\n\nSizning narxingiz: <b>" + pul(usta_narx)
          + "</b>\nMuddat: <b>" + kun + " kun</b>\n\n"
          "Mijoz tanlasa — darhol xabar beramiz.", menyu=USTA_MENYU)

    p = profil(uid)
    qatorlar = [[("✅ Qabul qilaman", "tanla_" + raqam + "_" + str(uid))]]
    if p.get("portfolio"):
        qatorlar.append([("🖼 Ishlarini ko'rish (" + str(len(p["portfolio"])) + ")",
                          "pf_" + str(uid))])
    if p.get("sharhlar"):
        qatorlar.append([("💬 Sharhlar (" + str(len(p["sharhlar"])) + ")", "sh_" + str(uid))])
    qatorlar.append([("❓ Savol berish", "sav_" + raqam + "_" + str(uid))])
    qatorlar.append([("👀 Boshqa takliflarni kutaman", "kut_" + raqam)])
    yubor(b["mijoz"],
          "💰 <b>#" + raqam + " uchun yangi taklif!</b>\n\n"
          "🪡 Hunarmand: <b>" + (p.get("ism") or "Hunarmand") + "</b>"
          + (" (" + p.get("shahar", "") + ")" if p.get("shahar") else "") + "\n"
          "🧵 Ixtisos: " + (p.get("ixtisos") or "-") + "\n"
          + ("⏳ Tajriba: " + str(p.get("tajriba")) + " yil\n" if p.get("tajriba") else "")
          + usta.reyting_matni(uid) + "\n"
          + (kuzatuv.sharhlar_matni(uid) + "\n" if kuzatuv.sharhlar_matni(uid) else "") + "\n"
          "💵 Narx: <b>" + pul(mijoz_narxi(usta_narx)) + "</b>\n"
          "🗓 Muddat: <b>" + kun + " kun</b>\n"
          "💳 To'lov sharti: " + str(int(OLDINDAN)) + "% oldindan (" + pul(yaxlit(mijoz_narxi(usta_narx) * OLDINDAN / 100.0, 1000))
          + "), qolgani tayyor bo'lganda"
          + ("\n🤝 Narx kelishuvi: " + p["narx_shart"] if p.get("narx_shart") not in (None, "", "-") else "")
          + ("\n💬 <i>" + izoh + "</i>" if izoh else "")
          + "\n\nBu taklifni qabul qilasizmi?",
          kb=tugmalar(qatorlar))


def usta_tanlandi(mijoz_uid, raqam, usta_uid):
    b = DATA["buyurtmalar"].get(raqam)
    if b and str(b["mijoz"]) != str(mijoz_uid):
        return
    if not b or b["holat"] != "yangi":
        yubor(mijoz_uid, "Bu buyurtma bo'yicha hunarmand allaqachon tanlangan.")
        return
    taklif = b["takliflar"].get(str(usta_uid))
    if not taklif:
        yubor(mijoz_uid, "Taklif topilmadi.")
        return

    b["usta"] = int(usta_uid)
    b["usta_narx"] = taklif["narx"]
    b["umumiy_narx"] = taklif["mijoz_narx"]
    b["muddat_kun"] = taklif["kun"]
    b["holat"] = "tasdiqlangan"
    kuzatuv.belgila(b, "tasdiqlandi")
    b["tolov"]["oldindan"] = yaxlit(taklif["mijoz_narx"] * OLDINDAN / 100.0, 1000)
    b["tolov"]["qolgan"] = taklif["mijoz_narx"] - b["tolov"]["oldindan"]
    b["tarix"].append(vaqt() + " — hunarmand tanlandi")
    saqla()

    yubor(mijoz_uid,
          "🎉 <b>Ajoyib! Hunarmand biriktirildi.</b>\n\n"
          "Buyurtma: <b>#" + raqam + "</b>\n"
          "Umumiy narx: <b>" + pul(b["umumiy_narx"]) + "</b>\n"
          "Muddat: <b>" + str(taklif["kun"]) + " kun</b>\n\n"
          "💳 Ishni boshlash uchun oldindan to'lov (" + str(int(OLDINDAN)) + "%): "
          "<b>" + pul(b["tolov"]["oldindan"]) + "</b>\n\n"
          "Karta: <code>" + KARTA + "</code>\n"
          "Egasi: " + KARTA_EGASI + "\n\nTo'lagach, chek rasmini yuboring 👇",
          kb=tugmalar([[("📸 To'lov chekini yuborish", "chek_" + raqam)],
                       [("✉️ Hunarmandga yozish", "yoz_" + raqam)],
                       [("❌ Buyurtmani bekor qilish", "bekor_" + raqam)]]))

    yubor(int(usta_uid),
          "🎉 <b>Sizning taklifingiz qabul qilindi!</b>\n\n"
          + buyurtma_matni(b, ichki=True) +
          "\n💵 Sizga to'lanadi: <b>" + pul(b["usta_narx"]) + "</b>\n"
          "🗓 Muddat: " + str(taklif["kun"]) + " kun\n\n"
          "⏳ Mijoz oldindan to'lov qilgach, ishni boshlashga signal beramiz.",
          kb=tugmalar([[("✉️ Mijozga yozish", "yoz_" + raqam)]]))

    for u in b["takliflar"]:
        if str(u) != str(usta_uid):
            yubor(int(u), "ℹ️ #" + raqam + " buyurtmasi bo'yicha boshqa hunarmand "
                          "tanlandi. Keyingi buyurtmalarda omad!")


# =====================  TO'LOV (tikish buyurtmalari)  =====================

def chek_sora(uid, raqam, tur="oldindan"):
    holat(uid, "chek", chek_raqam=raqam, chek_tur=tur)
    saqla()
    yubor(uid, "📸 To'lov chekining rasmini (yoki skrinshotini) shu yerga yuboring.")


def _msg_rasm(msg):
    if msg.get("photo"):
        return msg["photo"][-1]["file_id"]
    return (msg.get("document") or {}).get("file_id", "")


def chek_qabul(uid, msg):
    h = holat_ol(uid)
    raqam = h.get("chek_raqam")
    tur = h.get("chek_tur", "oldindan")
    holat_tozala(uid)
    chek_saqla(uid, raqam, tur, _msg_rasm(msg), rasmmi=bool(msg.get("photo")))


def chek_saqla(uid, raqam, tur, file_id, rasmmi=True):
    """Tikish buyurtmasi cheki (bot yoki ilovadan). True — qabul qilindi."""
    b = DATA["buyurtmalar"].get(raqam)
    if not b or str(b["mijoz"]) != str(uid):
        saqla()
        return False
    b["tolov"]["holat"] = ("oldindan_tekshiruvda" if tur == "oldindan"
                           else "qolgan_tekshiruvda")
    b["tolov"]["chek_" + tur] = file_id
    saqla()
    yubor(uid, "✅ Chek qabul qilindi. Tekshirilgach xabar beramiz.", menyu=menyu(uid))
    summa = b["tolov"]["oldindan"] if tur == "oldindan" else b["tolov"]["qolgan"]
    izoh = ("💳 <b>To'lov cheki</b> — #" + raqam + "\n"
            "Tur: " + ("oldindan" if tur == "oldindan" else "yakuniy") + "\n"
            "Summa: <b>" + pul(summa) + "</b>\nMijoz: <code>" + str(uid) + "</code>")
    kb = tugmalar([[("✅ To'lov tasdiqlandi", "tol_" + raqam + "_" + tur),
                    ("❌ Rad", "tolrad_" + raqam + "_" + tur)]])
    _adminlarga_chek(file_id, rasmmi, izoh, kb)
    return True


def _adminlarga_chek(file_id, rasmmi, izoh, kb):
    for a in ADMINLAR:
        if file_id and rasmmi:
            rasm_yubor(a, file_id, izoh, kb)
        else:
            if file_id:
                api("sendDocument", chat_id=a, document=file_id)
            yubor(a, izoh, kb=kb)


def sotuv_chek_qabul(uid, msg):
    h = holat_ol(uid)
    raqam = h.get("schek_raqam")
    holat_tozala(uid)
    sotuv_chek_saqla(uid, raqam, _msg_rasm(msg), rasmmi=bool(msg.get("photo")))


def sotuv_chek_saqla(uid, raqam, file_id, rasmmi=True):
    s = DATA["sotuvlar"].get(raqam)
    if not s or str(s["mijoz"]) != str(uid):
        saqla()
        return False
    s["holat"] = "tekshiruvda"
    s["chek"] = file_id
    saqla()
    yubor(uid, "✅ Chek qabul qilindi. Tekshirilgach buyurtmangiz jo'natiladi.", menyu=menyu(uid))
    _adminlarga_chek(file_id, rasmmi,
                     "💳 <b>Do'kon to'lovi</b> — #" + raqam + "\n"
                     "Summa: <b>" + pul(s["umumiy"]) + "</b>\nMijoz: <code>" + str(uid) + "</code>",
                     tugmalar([[("✅ To'lovni tasdiqlash", "stol_" + raqam),
                                ("❌ Bekor", "sbekor_" + raqam)]]))
    return True


def tolov_tasdiq(raqam, tur):
    """True — tasdiqlandi; False — holat mos emas (masalan ikkinchi marta bosildi)."""
    b = DATA["buyurtmalar"].get(raqam)
    if not b:
        return False
    if tur == "oldindan" and b["holat"] != "tasdiqlangan":
        return False
    if tur != "oldindan" and b["holat"] != "tayyor":
        return False
    if tur == "oldindan":
        b["holat"] = "tikilmoqda"
        kuzatuv.belgila(b, "tikilmoqda")
        b["tolov"]["holat"] = "oldindan_tolangan"
        b["tarix"].append(vaqt() + " — oldindan to'lov qabul qilindi")
        saqla()
        yubor(b["mijoz"], "✅ To'lovingiz tasdiqlandi!\n\n"
                          "🪡 Hunarmand ishni boshladi. Tayyor bo'lgach xabar beramiz.\n\n"
                          + kuzatuv.matn(b))
        if b.get("usta"):
            yubor(b["usta"], "🟢 <b>#" + raqam + " — ishni boshlang!</b>\n\n"
                             "Mijoz oldindan to'lovni amalga oshirdi.\n"
                             + buyurtma_matni(b, ichki=True),
                  kb=tugmalar([[("✅ Tayyor bo'ldi", "tayyor_" + raqam)],
                               [("✉️ Mijozga yozish", "yoz_" + raqam)]]))
    else:
        b["holat"] = "yetkazilmoqda"
        kuzatuv.belgila(b, "yetkazilmoqda")
        b["tolov"]["holat"] = "toliq_tolangan"
        b["tarix"].append(vaqt() + " — yakuniy to'lov qabul qilindi, yetkazilmoqda")
        saqla()
        yubor(b["mijoz"], "🚚 <b>To'lov qabul qilindi — buyurtmangiz yetkazilmoqda!</b>\n\n"
                          + kuzatuv.matn(b)
                          + "\n\nKiyimni qo'lingizga olganingizda pastdagi tugmani bosing.",
              kb=tugmalar([[("✅ Qabul qilib oldim", "olindi_" + raqam)],
                           [("✉️ Hunarmandga yozish", "yoz_" + raqam)]]))
        if b.get("usta"):
            yubor(b["usta"], "🚚 <b>#" + raqam + "</b> — to'lov to'liq. Kiyimni mijozga topshiring.\n"
                  "Mijoz qabul qilgach ulushingiz (" + pul(b["usta_narx"]) + ") hisoblanadi.",
                  kb=tugmalar([[("✉️ Mijozga yozish", "yoz_" + raqam)]]))
    return True


def topshirildi(raqam, kim="mijoz"):
    """Yetkazilmoqda → topshirildi. Mijoz yoki admin tasdiqlaydi."""
    b = DATA["buyurtmalar"].get(raqam)
    if not b or b["holat"] != "yetkazilmoqda":
        return False
    b["holat"] = "yakunlandi"
    kuzatuv.belgila(b, "yakunlandi")
    b["tarix"].append(vaqt() + " — topshirildi (" + kim + ")")
    saqla()
    yubor(b["mijoz"], "🎉 <b>Buyurtma topshirildi!</b> Xizmatimizdan foydalanganingiz uchun rahmat.\n\n"
                      + kuzatuv.matn(b) + "\n\nHunarmandni baholang:",
          kb=tugmalar([[("⭐️" * i, "baho_" + raqam + "_" + str(i))] for i in (5, 4, 3, 2, 1)]))
    if b.get("usta"):
        yubor(b["usta"], "💰 <b>#" + raqam + "</b> topshirildi. Sizning ulushingiz: <b>"
              + pul(b["usta_narx"]) + "</b>\nHisob-kitob administrator orqali.")
    return True


def ish_tayyor(usta_uid, raqam, rasm=""):
    b = DATA["buyurtmalar"].get(raqam)
    if not b or str(b.get("usta")) != str(usta_uid) or b["holat"] != "tikilmoqda":
        return
    if rasm:
        b["tayyor_rasm"] = rasm
        rasm_yubor(b["mijoz"], rasm, "📸 Tayyor kiyimingiz (#" + raqam + ")")
    b["holat"] = "tayyor"
    kuzatuv.belgila(b, "tayyor")
    b["tarix"].append(vaqt() + " — hunarmand ishni tayyor dedi")
    saqla()
    yubor(usta_uid, "✅ Rahmat! Mijozga xabar berdik.")
    yubor(b["mijoz"],
          "🎊 <b>Buyurtmangiz tayyor!</b> (#" + raqam + ")\n\n"
          "Qolgan to'lov: <b>" + pul(b["tolov"]["qolgan"]) + "</b>\n"
          "Karta: <code>" + KARTA + "</code>\nEgasi: " + KARTA_EGASI + "\n\n"
          "To'lagach chekni yuboring — so'ng yetkazib beriladi.\n\n" + kuzatuv.matn(b),
          kb=tugmalar([[("📸 Yakuniy to'lov cheki", "chek2_" + raqam)]]))


# =====================  RO'YXATLAR  =====================

HOLAT_NOMI = kuzatuv.HOLAT_NOMI


def holat_nomi(b):
    return kuzatuv.holat_nomi(b)


def mijoz_buyurtmalari(uid):
    royxat = [b for b in DATA["buyurtmalar"].values() if str(b["mijoz"]) == str(uid)]
    qismlar = []
    if royxat:
        q = ["🤖 <b>Tikish buyurtmalari</b>\n"]
        for b in sorted(royxat, key=lambda x: int(x["raqam"]), reverse=True)[:10]:
            tur = b.get("tafsilot", {}).get("kiyim") or "buyurtma"
            satr = "#" + b["raqam"] + " — " + tur + " · " + holat_nomi(b)
            if b.get("umumiy_narx"):
                satr += " · " + pul(b["umumiy_narx"])
            if b.get("usta"):
                us = DATA["foydalanuvchilar"].get(str(b["usta"]), {})
                satr += "\n     🪡 " + (us.get("ism") or "hunarmand") \
                    + (" · 🗓 " + str(b["muddat_kun"]) + " kun" if b.get("muddat_kun") else "")
            q.append(satr)
        qismlar.append("\n".join(q))

    hq = holat_ol(uid)
    if hq.get("karta") and hq.get("bosqich") in ("suhbat", "olcham", "muddat", "tel", "yakuniy"):
        nom = suhbat.TURLAR.get(hq["karta"].get("tur") or "", {}).get("nom", "buyurtma")
        qismlar.insert(0, ("⏳ <b>Tasdiqlash kutilmoqda</b>" if hq["bosqich"] == "yakuniy"
                           else "📝 <b>Qoralama</b>") + " — " + nom
                       + "\n<i>Davom ettirish uchun savolga javob yozing yoki /bekor</i>")
    xarid = dokon.mening_xaridlarim(uid)
    if xarid:
        qismlar.append(xarid)

    faollar = [b for b in sorted(royxat, key=lambda x: int(x["raqam"]), reverse=True)
               if b["holat"] not in ("bekor",)][:6]
    if not qismlar:
        yubor(uid, "📦 Sizda hali buyurtma yo'q.\n\n"
                   "«🤖 AI bilan buyurtma» yoki «🛍 Do'kon» dan boshlang.",
              menyu=menyu(uid))
        return
    kb = tugmalar([[("📍 #" + b["raqam"] + " ni kuzatish", "kz_" + b["raqam"])] for b in faollar]) \
        if faollar else None
    if kb:
        yubor(uid, "\n\n".join(qismlar), kb=kb)
    else:
        yubor(uid, "\n\n".join(qismlar), menyu=menyu(uid))


def usta_buyurtmalari(uid):
    ochiq = [b for b in DATA["buyurtmalar"].values()
             if b["holat"] == "yangi" and str(uid) not in b["takliflar"]
             and str(uid) not in b.get("rad_etganlar", [])]
    if not ochiq:
        yubor(uid, "📋 Hozircha yangi buyurtma yo'q. Yangisi kelsa darhol yuboramiz.",
              menyu=USTA_MENYU)
        return
    for b in sorted(ochiq, key=lambda x: int(x["raqam"]), reverse=True)[:5]:
        yubor(uid, "🆕 " + buyurtma_matni(b),
              kb=tugmalar([[("💰 Narx taklif qilish", "n_" + b["raqam"])]]))


def usta_ishlari(uid):
    royxat = [b for b in DATA["buyurtmalar"].values() if str(b.get("usta")) == str(uid)]
    if not royxat:
        yubor(uid, "🧾 Sizda hali qabul qilingan ish yo'q.", menyu=USTA_MENYU)
        return
    q = ["🧾 <b>Sizning ishlaringiz</b>\n"]
    jami = 0
    for b in sorted(royxat, key=lambda x: int(x["raqam"]), reverse=True)[:15]:
        q.append("#" + b["raqam"] + " — " + pul(b["usta_narx"]) + " · "
                 + holat_nomi(b))
        if b["holat"] == "yakunlandi":
            jami += b["usta_narx"]
    q.append("\n💰 Yakunlangan ishlardan jami: <b>" + pul(jami) + "</b>")
    yubor(uid, "\n".join(q), menyu=USTA_MENYU)
    for b in royxat:
        if b["holat"] in ("tasdiqlangan", "tikilmoqda", "tayyor", "yetkazilmoqda"):
            qatorlar = [[("✉️ Mijozga yozish", "yoz_" + b["raqam"])]]
            if b["holat"] == "tikilmoqda":
                qatorlar.insert(0, [("✅ Tayyor bo'ldi", "tayyor_" + b["raqam"])])
            yubor(uid, "🔧 Faol ish:\n" + buyurtma_matni(b, ichki=True)
                  + "\n📌 " + holat_nomi(b),
                  kb=tugmalar(qatorlar))


def usta_profil(uid):
    p = profil(uid)
    baholar = p.get("baholar", [])
    ort = (sum(baholar) / len(baholar)) if baholar else 0
    yubor(uid,
          "👤 <b>Profilingiz</b>\n\n"
          "Ism: " + (p.get("ism") or "-") + "\n"
          "Shahar: " + (p.get("shahar") or "-") + "\n"
          "Ixtisos: " + (p.get("ixtisos") or "-") + "\n"
          "Tajriba: " + str(p.get("tajriba") or "-") + " yil\n"
          "Ustaxona: " + (p.get("ustaxona") or "-") + "\n"
          "Yo'nalish: " + (p.get("yonalish") or "-") + "\n"
          "Muddat: " + (p.get("muddat") or "-") + "\n"
          "Narx shartlari: " + (p.get("narx_shart") or "-") + "\n"
          "Telefon: " + (p.get("tel") or "-") + "\n"
          "Holat: " + ("✅ tasdiqlangan" if p.get("tasdiq") else "⏳ kutilmoqda")
          + (" · ⏸ dam olishda" if p.get("pauza") else "") + "\n"
          + usta.reyting_matni(uid) + "\n"
          "Portfolio: " + str(len(p.get("portfolio", []))) + " ta rasm",
          menyu=USTA_MENYU)
    usta.tahrir_menyu(uid)


# =====================  XABARLARNI MARSHRUTLASH  =====================

def xabar(msg):
    if msg.get("chat", {}).get("type") != "private":
        return
    uid = msg["from"]["id"]
    p = profil(uid)
    if p.get("bloklangan"):
        return
    if not p.get("ism"):
        p["ism"] = esc((msg["from"].get("first_name", "") + " "
                        + msg["from"].get("last_name", "")).strip())
    if msg["from"].get("username"):
        p["username"] = msg["from"]["username"]
    p["oxirgi"] = vaqt()

    h = holat_ol(uid)
    bosqich = h.get("bosqich", "")

    # --- Rasm keldi ---
    if bosqich == "dars" and admin_mi(uid) and ("video" in msg or "document" in msg):
        katalog.dars_davom(uid, msg, "")
        return
    if "document" in msg and bosqich == "tiklash" and admin_mi(uid):
        zaxira.fayl_qabul(uid, msg)
        return
    if "photo" in msg or "document" in msg:
        file_id = msg["photo"][-1]["file_id"] if "photo" in msg else ""
        if bosqich == "chek":
            chek_qabul(uid, msg)
            return
        if bosqich == "schek":
            sotuv_chek_qabul(uid, msg)
            return
        if bosqich == "qosh_rasm" and admin_mi(uid):
            admin.rasm_qabul(uid, file_id)
            return
        if bosqich == "portfolio" and file_id:
            usta.portfolio_rasm(uid, file_id, msg.get("caption", ""))
            return
        if bosqich == "tayyor_rasm" and file_id:
            raqam = h.get("tayyor_raqam")
            holat_tozala(uid)
            saqla()
            ish_tayyor(uid, raqam, file_id)
            return
        if bosqich == "yoz" and "photo" in msg:
            usta.yozish_yubor(uid, msg)
            return
        if bosqich in ("", "ai", "suhbat") and not (admin_mi(uid) and p.get("rejim") != "mijoz"):
            hujjat = msg.get("document") or {}
            if not file_id and not str(hujjat.get("mime_type", "")).startswith("image/"):
                yubor(uid, "⚠️ Bu faylni o'qiy olmayman. Kiyim rasmini JPG yoki PNG ko'rinishida yuboring.")
                return
            if hujjat.get("file_size", 0) > 7 * 1024 * 1024:
                yubor(uid, "⚠️ Rasm juda katta (7 MB dan oshmasin). Kichikroq rasm yuboring.")
                return
            if bosqich != "ai":
                holat(uid, "ai")
            ai_sora(uid, esc(msg.get("caption") or ""), file_id or hujjat.get("file_id", ""))
            return

    # Foydalanuvchi matnidagi < > & belgilar xabarni buzmasligi uchun
    matn = tarjima.asl_tugma(esc((msg.get("text") or "").strip()))
    if not matn:
        if bosqich in ("chek", "schek", "qosh_rasm", "portfolio", "tayyor_rasm"):
            yubor(uid, "📸 Iltimos, <b>rasm</b> yuboring.")
        return

    past = matn.lower()

    # --- Buyruqlar ---
    if past.startswith("/start") and not p.get("til") and not admin_mi(uid):
        holat_tozala(uid)
        saqla()
        yubor(uid, "🌐 Tilni tanlang · Тилни танланг · Tildi saylań · Choose your language",
              kb=tarjima.til_tugmalari(), tarj=False)
        return
    if past.startswith("/til") or matn == "🌐 Til":
        yubor(uid, "🌐 Tilni tanlang · Тилни танланг · Tildi saylań · Choose your language",
              kb=tarjima.til_tugmalari(), tarj=False)
        return
    if past.startswith("/topish") and admin_mi(uid):
        admin.topish(uid, matn[7:].strip())
        return
    if past.startswith("/start"):
        holat_tozala(uid)
        saqla()
        if admin_mi(uid) and p.get("rejim") != "mijoz":
            yubor(uid, ADMIN_SALOM, menyu=ADMIN_MENYU)
            admin.panel(uid)
        else:
            salom(uid)
        return
    if past.startswith("/bekor"):
        holat_tozala(uid)
        saqla()
        yubor(uid, "❌ Bekor qilindi.", menyu=menyu(uid))
        return
    if past.startswith("/otkaz") and bosqich == "qosh_rasm":
        admin.rasm_qabul(uid, "")
        return
    if past.startswith("/otkaz") and bosqich == "sharh":
        holat_tozala(uid)
        saqla()
        yubor(uid, "👌 Yaxshi. Bahoyingiz saqlandi.", menyu=menyu(uid))
        return
    if past.startswith("/kuzat"):
        b = DATA["buyurtmalar"].get(matn[6:].strip().lstrip("#"))
        if b and str(b["mijoz"]) == str(uid):
            yubor(uid, kuzatuv.kuzatish_kartasi(b))
        else:
            mijoz_buyurtmalari(uid)
        return
    if past.startswith("/otkaz") and bosqich == "tayyor_rasm":
        raqam = h.get("tayyor_raqam")
        holat_tozala(uid)
        saqla()
        ish_tayyor(uid, raqam)
        return
    if past.startswith("/tayyor") and bosqich == "portfolio":
        holat_tozala(uid)
        saqla()
        yubor(uid, "✅ Portfolio saqlandi.", menyu=USTA_MENYU)
        usta.portfolio_menyu(uid)
        return

    # --- Hunarmand tugmalari ---
    if p.get("rol") == "usta":
        if matn == "🖼 Portfolio":
            usta.portfolio_menyu(uid)
            return
        if matn == "⏸ Dam olish":
            usta.pauza_almashtir(uid)
            return
    if past.startswith("/yordam") or matn == "ℹ️ Yordam":
        yordam(uid)
        return
    if past.startswith("/admin") or matn == "🛠 Admin panelga qaytish":
        if admin_mi(uid):
            p["rejim"] = "admin"
            holat_tozala(uid)
            saqla()
            yubor(uid, "👋 Boshqaruvga qaytdingiz.", menyu=ADMIN_MENYU)
            admin.panel(uid)
        return

    # --- Admin panel tugmalari ---
    if admin_mi(uid) and p.get("rejim") != "mijoz":
        if matn == "👤 Mijoz rejimiga o'tish":
            p["rejim"] = "mijoz"
            holat_tozala(uid)
            saqla()
            yubor(uid, "👤 <b>Mijoz rejimi</b>\n\nEndi bot sizga oddiy mijoz "
                       "ko'zi bilan ko'rinadi — buyurtma berib, do'konni sinab "
                       "ko'rishingiz mumkin.\n\nQaytish: «🛠 Admin panelga qaytish»",
                  menyu=MIJOZ_MENYU_ADMIN)
            return
        if matn == "📊 Statistika":
            admin.panel(uid)
            return
        if matn == "🤖 Tikish buyurtmalari":
            admin.buyurtmalar(uid)
            return
        if matn == "🛍 Do'kon buyurtmalari":
            admin.sotuvlar(uid)
            return
        if matn == "🛒 Mahsulot qo'shish":
            admin.qoshish_boshla(uid, "mahsulot")
            return
        if matn == "👗 Dizayn qo'shish":
            admin.qoshish_boshla(uid, "dizayn")
            return
        if matn == "👥 Foydalanuvchilar":
            admin.foydalanuvchilar(uid)
            return
        if matn in ("🪡 Hunarmandlar", "🪡 Hunarmand arizalari"):
            admin.hunarmandlar(uid)
            return
        if matn == "📋 Ro'yxat":
            admin.kontent(uid)
            return
    if past.startswith("/katalog") or matn == "📚 Kataloglar":
        katalog.kataloglar(uid)
        return
    if (past.startswith("/zaxira") or matn == "💾 Zaxira") and admin_mi(uid):
        zaxira.zaxira_yubor(uid)
        return
    if past.startswith("/tiklash") and admin_mi(uid):
        zaxira.tiklash_boshla(uid)
        return
    if past.startswith("/ochir") and admin_mi(uid):
        admin.ochir(uid, matn[6:].strip())
        return
    if past.startswith("/usta") or matn == "🪡 Men hunarmandman":
        usta_royxat_boshla(uid)
        return
    if past.startswith("/ai") or matn == "🤖 AI yordamchi":
        ai_yordamchi(uid)
        return
    if past.startswith("/buyurtma") or matn in ("🤖 AI bilan buyurtma", "✂️ Buyurtma berish"):
        buyurtma_boshla(uid)
        return
    if matn == "🧵 Matolar":
        katalog.matolar_royxati(uid)
        return
    if matn == "📐 O'lchamlar":
        katalog.olchamlar(uid)
        return
    if matn == "🎓 Akademiya":
        katalog.akademiya(uid)
        return
    if matn == "🪡 Hunarmandlar":
        usta.ustalar_royxati(uid)
        return
    if past.startswith("/dizayn") or matn == "👗 Dizaynlar":
        dokon.dizaynlar_royxati(uid)
        return
    if past.startswith("/dokon") or matn == "🛍 Do'kon":
        dokon.dokon_kategoriyalar(uid)
        return
    if past.startswith("/savat") or matn == "🛒 Savatim":
        dokon.savat_korsat(uid)
        return
    if matn == "📦 Buyurtmalarim":
        mijoz_buyurtmalari(uid)
        return
    if matn == "📋 Yangi buyurtmalar":
        usta_buyurtmalari(uid)
        return
    if matn == "🧾 Mening ishlarim":
        usta_ishlari(uid)
        return
    if matn == "👤 Profilim":
        usta_profil(uid)
        return

    # --- Bosqichlar ---
    if bosqich == "ai":
        ai_sora(uid, matn)
    elif bosqich == "suhbat" and matn.rstrip().endswith("?") and len(matn) > 15:
        # Buyurtma paytida berilgan erkin savol — maslahatchi javob beradi, buyurtma saqlanadi
        ai_sora(uid, matn)
    elif bosqich == "suhbat":
        suhbat_davom(uid, matn)
    elif bosqich == "olcham":
        i = h.get("olcham_indeks", 0)
        royxat = h.get("olcham_royxat") or [k for k, _ in OLCHAM_SAVOLLARI]
        h.setdefault("olcham", {})[royxat[i]] = matn
        saqla()
        olcham_sora(uid, i + 1)
    elif bosqich == "muddat":
        h["muddat"] = matn
        holat(uid, "tel")
        saqla()
        yubor(uid, "📞 Aloqa uchun telefon raqamingizni yozing "
                   "(masalan: +998901234567)")
    elif bosqich == "tel":
        if len(matn.replace(" ", "")) < 7:
            yubor(uid, "❗️ Telefon raqamni to'liq yozing.")
            return
        h["tel"] = matn.replace(" ", "")
        if p.get("rol") != "usta":  # ustaning o'z ish telefoni o'zgarmasin
            p["tel"] = h["tel"]
        saqla()
        yakuniy_karta(uid)
    elif bosqich == "yakuniy":
        yubor(uid, "Kartani tasdiqlash yoki o'zgartirish uchun yuqoridagi tugmalardan foydalaning.")
    elif bosqich == "usta_reg":
        usta_reg_davom(uid, matn)
    elif bosqich == "narx":
        narx_qabul(uid, matn)
    elif bosqich == "narx_kun":
        kun_qabul(uid, matn)
    elif bosqich == "qosh" and admin_mi(uid):
        admin.qoshish_davom(uid, matn)
    elif bosqich == "sotuv_manzil":
        h["manzil"] = matn
        holat(uid, "sotuv_tel")
        saqla()
        yubor(uid, "📞 Telefon raqamingizni yozing (masalan: +998901234567)")
    elif bosqich == "sotuv_tel":
        if len(matn.replace(" ", "")) < 7:
            yubor(uid, "❗️ Telefon raqamni to'liq yozing.")
            return
        h["tel"] = matn.replace(" ", "")
        if p.get("rol") != "usta":
            p["tel"] = h["tel"]
        p["manzil"] = h.get("manzil") or p.get("manzil", "")
        saqla()
        dokon.sotuv_yarat(uid)
    elif bosqich == "maslahat":
        katalog.maslahat_matn(uid, matn)
    elif bosqich == "dars" and admin_mi(uid):
        katalog.dars_davom(uid, msg, matn)
    elif bosqich == "operator":
        operatorga_yubor(uid, matn)
    elif bosqich in ("ustaga_savol", "ustadan_javob"):
        kimga = h.get("kimga")
        holat_tozala(uid)
        saqla()
        if kimga:
            if bosqich == "ustaga_savol":
                yubor(int(kimga), "✉️ <b>Mijozdan savol</b> (" + (p.get("ism") or "mijoz") + "):\n\n" + matn[:1000],
                      kb=tugmalar([[("↩️ Javob berish", "ujv_" + str(uid))]]))
            else:
                yubor(int(kimga), "✉️ <b>Hunarmand javobi</b> (" + (p.get("ustaxona") or p.get("ism") or "usta")
                      + "):\n\n" + matn[:1000], kb=tugmalar([[("↩️ Yana yozish", "usv_" + str(uid))]]))
            yubor(uid, "✅ Yuborildi.", menyu=menyu(uid))
    elif bosqich == "opjavob" and admin_mi(uid):
        kimga = h.get("opj")
        holat_tozala(uid)
        saqla()
        yubor(int(kimga), "📞 <b>Operator javobi:</b>\n\n" + matn,
              kb=tugmalar([[("📞 Yana yozish", "opr")]]))
        yubor(uid, "✅ Javob yuborildi.", menyu=menyu(uid))
    elif bosqich == "savol":
        raqam, kimga = h.get("sav_raqam"), h.get("sav_kim")
        b = DATA["buyurtmalar"].get(raqam)
        holat_tozala(uid)
        saqla()
        if b:
            mijozdan = str(uid) == str(b["mijoz"])
            yubor(int(kimga), ("❓ <b>Mijoz savoli</b>" if mijozdan else "↩️ <b>Hunarmand javobi</b>")
                  + " (#" + raqam + "):\n\n" + matn,
                  kb=tugmalar([[("↩️ Javob berish", ("jav_" + raqam + "_" + str(uid)) if mijozdan
                                 else ("sav_" + raqam + "_" + str(uid)))]]))
            yubor(uid, "✅ Yuborildi.", menyu=menyu(uid))
    elif bosqich == "sharh":
        b = DATA["buyurtmalar"].get(h.get("sharh_raqam"))
        holat_tozala(uid)
        if b and b.get("usta"):
            sh = profil(b["usta"]).get("sharhlar", [])
            for x in reversed(sh):
                if x.get("raqam") == b["raqam"]:
                    x["matn"] = matn[:400]
                    break
            yubor(b["usta"], "💬 Yangi sharh (#" + b["raqam"] + "):\n«" + matn[:400] + "»")
        saqla()
        yubor(uid, "✅ Sharhingiz saqlandi. Rahmat!", menyu=menyu(uid))
    elif bosqich == "narx_izoh":
        izoh_qabul(uid, matn)
    elif bosqich == "yoz":
        usta.yozish_yubor(uid, {"text": msg.get("text", "")})
    elif bosqich == "usta_tahrir":
        usta.tahrir_qabul(uid, matn)
    elif bosqich in ("portfolio", "tayyor_rasm"):
        yubor(uid, "📸 Iltimos, rasm yuboring (tugatish: /tayyor, o'tkazish: /otkaz).")
    elif admin_mi(uid) and p.get("rejim") != "mijoz":
        yubor(uid, "Pastdagi panel tugmalaridan foydalaning. Buyurtmani sinab "
                   "ko'rish uchun «👤 Mijoz rejimiga o'tish».", menyu=ADMIN_MENYU)
    elif len(matn) > 2:
        # Bosqich yo'q: erkin savol — AI yordamchi javob beradi (buyurtma uchun alohida tugma bor)
        holat(uid, "ai")
        saqla()
        ai_sora(uid, matn)
    else:
        salom(uid)


def tugma(cq):
    uid = cq["from"]["id"]
    data = cq.get("data", "")
    msg = cq.get("message", {})
    message_id = msg.get("message_id")
    if data in ("air", "aiy") or data.startswith("aib_"):
        javob_ber(cq["id"])
        if profil(uid).get("bloklangan"):
            return
        if data == "aiy":
            import maslahatchi
            maslahatchi.tozala(uid)
            ai_yordamchi(uid)
        elif data == "air":
            o = DATA.get("maslahat_oxirgi", {}).get(str(uid))
            if o:
                holat(uid, "ai")
                ai_sora(uid, o.get("matn", ""), o.get("file_id", ""))
            else:
                ai_yordamchi(uid)
        else:
            ai_buyurtmaga(uid, data == "aib_1")
        return
    javob_ber(cq["id"])

    # --- Til tanlash ---
    if data.startswith("til_"):
        kod = data[4:]
        if kod in tarjima.TILLAR:
            p = profil(uid)
            p["til"] = kod
            saqla()
            tahrirla(uid, msg.get("message_id"), "✅ " + tarjima.TILLAR[kod])
            if admin_mi(uid) and p.get("rejim") != "mijoz":
                yubor(uid, ADMIN_SALOM, menyu=ADMIN_MENYU)
            else:
                salom(uid)
        return
    if data.startswith("dzus_"):
        dokon.dizaynlar_royxati(uid, 0, None, data[5:])
        return
    if data.startswith("dzkat_"):
        u, _, k = data[6:].partition("|")
        dokon.dizaynlar_royxati(uid, 0, k or "*", u)
        return

    # --- AI buyurtma varaqasi ---
    if data == "v_ok":
        if not _karta(uid).get("tur") or holat_ol(uid).get("bosqich") not in ("suhbat",):
            return
        if suhbat.keyingi_savol(_karta(uid)):
            savol_ber(uid)
            return
        olchamga_otish(uid)
        return
    if data == "v_tahrir":
        karta = _karta(uid)
        holat(uid, "suhbat")
        saqla()
        yubor(uid, "✏️ Qaysi javobni o'zgartiramiz?", kb=tugmalar(suhbat.tahrir_tugmalari(karta)))
        return
    if data == "v_bekor":
        holat_tozala(uid)
        saqla()
        yubor(uid, "❌ Buyurtma bekor qilindi.", menyu=menyu(uid))
        return
    if data == "v_davom":
        if holat_ol(uid).get("bosqich") == "suhbat":
            savol_ber(uid)
        return
    if data == "v_yubor":
        if holat_ol(uid).get("bosqich") == "yakuniy":
            buyurtma_yarat(uid)
        return
    if data == "fy":
        h = holat_ol(uid)
        karta = h.get("karta")
        if h.get("bosqich") == "suhbat" and karta and karta.get("oxirgi") not in (None, "tur"):
            karta["maydonlar"][karta["oxirgi"]] = "farqi yo'q"
            saqla()
            savol_ber(uid)
        return
    if data.startswith("tur_"):
        h = holat_ol(uid)
        if h.get("bosqich") == "suhbat" and data[4:] in suhbat.TURLAR:
            karta = _karta(uid)
            suhbat.tur_ornat(karta, data[4:])
            saqla()
            if data[4:] == "boshqa":
                yubor(uid, "Agar buyum ro'yxatda bo'lmasa, operatorimiz yordam beradi.",
                      kb=tugmalar([[("📞 Operatorga yozish", "opr")]]))
            savol_ber(uid)
        return
    if data.startswith("tm_"):
        h = holat_ol(uid)
        if h.get("karta") is None:
            return
        holat(uid, "suhbat")
        karta = _karta(uid)
        if data == "tm_tur":
            karta["tur"] = None
            saqla()
            savol_ber(uid)
            return
        karta["maydonlar"].pop(data[3:], None)
        saqla()
        savol_ber(uid)
        return

    # --- Hunarmand ---
    if data.startswith("n_"):
        narx_sora(uid, data[2:])
        return
    if data.startswith("skip_"):
        b = DATA["buyurtmalar"].get(data[5:])
        if b:
            b.setdefault("rad_etganlar", [])
            if str(uid) not in b["rad_etganlar"]:
                b["rad_etganlar"].append(str(uid))
            saqla()
        tahrirla(uid, message_id, "❌ #" + data[5:] + " buyurtmasini rad etdingiz.")
        return
    # --- Kataloglar ---
    if data == "kt_mato":
        katalog.matolar_royxati(uid)
        return
    if data in ("kt_olcham", "oj_menu"):
        katalog.olchamlar(uid)
        return
    if data == "kt_akad":
        katalog.akademiya(uid)
        return
    if data == "kt_dq" and admin_mi(uid):
        katalog.dars_qosh_boshla(uid)
        return
    if data.startswith("dq_") and admin_mi(uid):
        katalog.dars_hunar(uid, data[3:])
        return
    if data.startswith("dd_") and admin_mi(uid) and data[3:].isdigit() and int(data[3:]) < 3:
        katalog.dars_daraja(uid, data[3:])
        return
    if data.startswith("ak_"):
        katalog.hunar_darslari(uid, data[3:])
        return
    if data.startswith("oj_"):
        katalog.olchamlar(uid, data[3:])
        return
    if data.startswith("mtb_"):
        buyurtma_boshla(uid)
        karta = _karta(uid)
        karta["maydonlar"].update({"mato": data[4:], "material": data[4:]})
        saqla()
        savol_ber(uid)
        return
    if data.startswith("mt_"):
        katalog.mato_korsat(uid, data[3:])
        return
    if data == "msb":
        if holat_ol(uid).get("bosqich") == "olcham":
            katalog.maslahat_boshla(uid)
        return
    if data.startswith("ms_"):
        katalog.maslahat_jins(uid, data[3:])
        return
    if data.startswith("mv_"):
        h = holat_ol(uid)
        if h.get("bosqich") != "maslahat":
            return
        if katalog.variant_tanlandi(uid, data[3:]):
            olcham_sora(uid, len(h.get("olcham_royxat", [])))  # o'lchamlar to'ldi → muddat
        else:
            olcham_sora(uid, 0)
        return
    if data in ("tik_ha", "tik_yoq") and admin_mi(uid):
        zaxira.tiklash_tasdiq(uid, data == "tik_ha")
        return
    if data == "opr":
        operatorga_boshla(uid)
        return
    if data.startswith("opj_") and admin_mi(uid):
        holat(uid, "opjavob", opj=data[4:])
        saqla()
        yubor(uid, "↩️ Javobingizni yozing (foydalanuvchiga bot nomidan boradi). /bekor")
        return
    if data.startswith("sav_"):
        _, raqam, usta_uid = data.split("_", 2)
        b = DATA["buyurtmalar"].get(raqam)
        if b and str(b["mijoz"]) == str(uid) and str(usta_uid) in b.get("takliflar", {}):
            holat(uid, "savol", sav_raqam=raqam, sav_kim=usta_uid)
            saqla()
            yubor(uid, "❓ Hunarmandga savolingizni yozing:")
        return
    if data.startswith("jav_"):
        _, raqam, mijoz = data.split("_", 2)
        b = DATA["buyurtmalar"].get(raqam)
        if b and str(mijoz) == str(b["mijoz"]) and str(uid) in b.get("takliflar", {}):
            holat(uid, "savol", sav_raqam=raqam, sav_kim=mijoz)
            saqla()
            yubor(uid, "↩️ Mijozga javobingizni yozing:")
        return
    if data.startswith("tanla_"):
        _, raqam, usta_uid = data.split("_", 2)
        usta_tanlandi(uid, raqam, usta_uid)
        return
    if data.startswith("kut_"):
        yubor(uid, "👌 Yaxshi, boshqa takliflar kelishini kutamiz.")
        return
    if data.startswith("tayyor_"):
        usta.tayyor_boshla(uid, data[7:])
        return
    if data.startswith("yoz_"):
        usta.yozish_boshla(uid, data[4:])
        return
    if data == "pf_qosh":
        usta.portfolio_qosh_boshla(uid)
        return
    if data == "pf_toza":
        profil(uid)["portfolio"] = []
        saqla()
        yubor(uid, "🗑 Portfolio tozalandi.")
        return
    if data.startswith("pf_"):
        usta.portfolio_korsat(uid, data[3:])
        return
    if data.startswith("ut_"):
        usta.tahrir_boshla(uid, data[3:])
        return
    if data.startswith("upr_"):
        usta.usta_profil_korsat(uid, data[4:])
        return
    if data.startswith("ubz_"):
        q = DATA["foydalanuvchilar"].get(data[4:], {})
        if q.get("rol") == "usta" and q.get("tasdiq"):
            buyurtma_boshla(uid)
            holat_ol(uid)["afzal_usta"] = data[4:]
            saqla()
            yubor(uid, "⭐️ Buyurtma avval <b>" + esc(q.get("ustaxona") if q.get("ustaxona") not in (None, "", "-")
                                                  else q.get("ism") or "shu usta") + "</b>ga yuboriladi.")
        return
    if data.startswith("usv_"):
        q = DATA["foydalanuvchilar"].get(data[4:], {})
        if q.get("rol") == "usta" and q.get("tasdiq") and str(uid) != data[4:]:
            holat(uid, "ustaga_savol", kimga=data[4:])
            saqla()
            yubor(uid, "✉️ Savolingizni yozing — hunarmandga bot orqali yetkazaman (telefon raqamingiz "
                       "ko'rsatilmaydi).\n<i>Bekor qilish: /bekor</i>")
        return
    if data.startswith("ujv_") and profil(uid).get("rol") == "usta":
        holat(uid, "ustadan_javob", kimga=data[4:])
        saqla()
        yubor(uid, "↩️ Javobingizni yozing:\n<i>Bekor qilish: /bekor</i>")
        return

    # --- To'lov ---
    if data.startswith("chek2_"):
        chek_sora(uid, data[6:], "qolgan")
        return
    if data.startswith("chek_"):
        chek_sora(uid, data[5:], "oldindan")
        return
    if data.startswith("schek_"):
        s_ = DATA["sotuvlar"].get(data[6:])
        if not s_ or str(s_["mijoz"]) != str(uid) or s_["holat"] != "tolov_kutilmoqda":
            yubor(uid, "Bu buyurtma uchun to'lov kutilmayapti.")
            return
        holat(uid, "schek", schek_raqam=data[6:])
        saqla()
        yubor(uid, "📸 To'lov chekining rasmini yuboring.")
        return

    if data.startswith("bekor_"):
        raqam = data[6:]
        b = DATA["buyurtmalar"].get(raqam)
        if (b and str(b["mijoz"]) == str(uid) and b["holat"] in ("yangi", "tasdiqlangan")
                and not str(b["tolov"].get("holat", "")).endswith("tekshiruvda")):
            b["holat"] = "bekor"
            saqla()
            yubor(uid, "❌ Buyurtma #" + raqam + " bekor qilindi.", menyu=menyu(uid))
            if b.get("usta"):
                yubor(b["usta"], "ℹ️ Mijoz #" + raqam + " buyurtmasini bekor qildi.")
        elif b and str(b["mijoz"]) == str(uid):
            yubor(uid, "Bu buyurtmani endi bekor qilib bo'lmaydi (to'lov tekshirilmoqda "
                       "yoki ish boshlangan). Savol bo'lsa: " + ALOQA_TG)
        return

    if data.startswith("baho_"):
        _, raqam, ball = data.split("_")
        b = DATA["buyurtmalar"].get(raqam)
        if (b and b.get("usta") and str(b["mijoz"]) == str(uid)
                and b["holat"] == "yakunlandi" and not b.get("baho")):
            profil(b["usta"]).setdefault("baholar", []).append(int(ball))
            b["baho"] = int(ball)
            kuzatuv.sharh_qosh(b["usta"], b, ball)
            holat(uid, "sharh", sharh_raqam=raqam)
            saqla()
            yubor(uid, "🙏 Rahmat! Endi bir-ikki og'iz sharh yozing — boshqa mijozlar "
                       "ustani tanlashda shuni o'qiydi.\n\n<i>Yozmasangiz: /otkaz</i>")
            yubor(b["usta"], "⭐️ Sizga yangi baho: " + "⭐️" * int(ball))
        return

    if data.startswith("kz_"):
        b = DATA["buyurtmalar"].get(data[3:])
        if b and str(b["mijoz"]) == str(uid) or (b and admin_mi(uid)):
            kb = None
            if b["holat"] == "yetkazilmoqda" and str(b["mijoz"]) == str(uid):
                kb = tugmalar([[("✅ Qabul qilib oldim", "olindi_" + b["raqam"])]])
            elif b.get("usta") and b["holat"] in ("tasdiqlangan", "tikilmoqda", "tayyor", "yetkazilmoqda"):
                kb = tugmalar([[("✉️ Hunarmandga yozish", "yoz_" + b["raqam"])]])
            if b.get("tayyor_rasm"):
                rasm_yubor(uid, b["tayyor_rasm"], kuzatuv.kuzatish_kartasi(b), kb)
            else:
                yubor(uid, kuzatuv.kuzatish_kartasi(b), kb=kb)
        return

    if data.startswith("olindi_"):
        b = DATA["buyurtmalar"].get(data[7:])
        if b and str(b["mijoz"]) == str(uid):
            if not topshirildi(data[7:], "mijoz"):
                yubor(uid, "Bu buyurtma allaqachon topshirilgan.")
        return

    if data.startswith("sh_"):
        yubor(uid, kuzatuv.barcha_sharhlar(data[3:]))
        return

    # --- Dizaynlar va do'kon ---
    if data.startswith("dzsah_"):
        _, sah, qolgan = data.split("_", 2)
        u, _, k = qolgan.partition("|")
        dokon.dizaynlar_royxati(uid, int(sah), k or "*", u or "*")
        return
    if data.startswith("dz_"):
        dokon.dizayn_tanlandi(uid, data[3:])
        return
    if data == "dokon":
        dokon.dokon_kategoriyalar(uid)
        return
    if data.startswith("kat_"):
        dokon.mahsulotlar_royxati(uid, data[4:])
        return
    if data.startswith("mh_"):
        dokon.olcham_tanlash(uid, data[3:])
        return
    if data.startswith("olch_"):
        _, mahsulot, olcham = data.split("_", 2)
        dokon.savatga_qosh(uid, mahsulot, olcham)
        return
    if data == "savat":
        dokon.savat_korsat(uid)
        return
    if data == "savat_toza":
        DATA["savatlar"][str(uid)] = []
        saqla()
        yubor(uid, "🗑 Savat bo'shatildi.")
        return
    if data.startswith(("kam_", "kop_", "och_")):
        dokon.savat_ozgartir(uid, int(data.split("_")[1]), data.split("_")[0])
        return
    if data == "rasmiy":
        dokon.rasmiylashtirish_boshla(uid)
        return
    if data.startswith("us_"):
        dokon.usul_tanlandi(uid, data[3:])
        return
    if data == "hech":
        return

    # --- Admin tugmalari ---
    admin.tugma(uid, data, message_id)


# =====================  ASOSIY SIKL  =====================

def main():
    if not TOKEN:
        print("\n❗️ Bot tokeni topilmadi.\n"
              "Uy kompyuterida: SOZLASH.command orqali kiriting.\n"
              "Serverda: BOT_TOKEN muhit o'zgaruvchisini qo'ying.\n")
        sys.exit(1)
    if not ADMINLAR:
        print("\n❗️ Admin ID ko'rsatilmagan (ADMIN_IDS yoki config.json).\n")
        sys.exit(1)

    me = api("getMe")
    if not me or not me.get("ok"):
        print("❗️ Token noto'g'ri yoki internet yo'q.")
        sys.exit(1)
    nom = me["result"].get("username")
    import core as _core
    _core.BOT_USERNAME = nom or ""
    import ilova
    try:
        ilova.ishga_tushir()
    except Exception as e:
        log("Ilova serveri ishga tushmadi: " + str(e))
    log("Bot ishga tushdi: @" + str(nom) + " · adminlar: " + str(ADMINLAR))
    log("Baza: " + str(len(DATA["foydalanuvchilar"])) + " foydalanuvchi, "
        + str(len(DATA["buyurtmalar"])) + " tikish buyurtmasi, "
        + str(len(DATA["sotuvlar"])) + " do'kon buyurtmasi, "
        + str(len(DATA["mahsulotlar"])) + " mahsulot, "
        + str(len(DATA["dizaynlar"])) + " dizayn")

    api("setMyCommands", commands=[
        {"command": "start", "description": "Boshlash"},
        {"command": "ai", "description": "AI yordamchi — savol va rasm tahlili"},
        {"command": "buyurtma", "description": "Buyurtma berish"},
        {"command": "dizayn", "description": "Tayyor dizaynlar"},
        {"command": "dokon", "description": "Do'kon — tayyor mahsulotlar"},
        {"command": "savat", "description": "Savatim"},
        {"command": "usta", "description": "Hunarmand bo'lib ro'yxatdan o'tish"},
        {"command": "yordam", "description": "Yordam"},
        {"command": "bekor", "description": "Joriy amalni bekor qilish"},
    ])

    dokon.dizaynlar_ekish()
    banner_yukla()

    for a in ADMINLAR:
        yubor(a, "🟢 " + PLATFORMA + " boti ishga tushdi (@" + str(nom) + ")")

    while True:
        try:
            with _core.QULF:
                zaxira.kunlik_tekshir()
            r = api("getUpdates", offset=DATA["offset"] + 1, timeout=50,
                    allowed_updates=["message", "callback_query"])
            if not r or not r.get("ok"):
                time.sleep(3)
                continue
            for u in r["result"]:
                DATA["offset"] = u["update_id"]
                try:
                    with _core.QULF:  # ilova bilan bir vaqtda bazaga tegmaslik uchun
                        if "message" in u:
                            xabar(u["message"])
                        elif "callback_query" in u:
                            tugma(u["callback_query"])
                except Exception:
                    log("Xatolik:\n" + traceback.format_exc())
                saqla()
        except KeyboardInterrupt:
            log("Bot to'xtatildi.")
            saqla()
            break
        except Exception:
            log("Sikl xatosi:\n" + traceback.format_exc())
            time.sleep(5)


if __name__ == "__main__":
    main()
