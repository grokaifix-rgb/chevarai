# -*- coding: utf-8 -*-
"""Mato namunalari (illustratsiya) va o'lchov qo'llanmasi rasmlarini yaratadi.
Ishga tushirish: python3 vositalar/rasm_yarat.py   (Pillow kerak)
Rasmlar haqiqiy foto emas — har bir matoning o'ziga xos naqsh/tuzilishini ko'rsatuvchi chizma."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 640, 420
random.seed(7)


def shrift(o):
    for f in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, o)
    return ImageFont.load_default()


def shovqin(im, kuch=10):
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b = px[x, y][:3]
            n = random.randint(-kuch, kuch)
            px[x, y] = (max(0, min(255, r + n)), max(0, min(255, g + n)), max(0, min(255, b + n)))
    return im


def tanda(im, qadam=3, ochiq=18, gorizontal=True):
    d = ImageDraw.Draw(im, "RGBA")
    for i in range(0, im.height if gorizontal else im.width, qadam):
        if gorizontal:
            d.line([(0, i), (im.width, i)], fill=(255, 255, 255, ochiq))
        else:
            d.line([(i, 0), (i, im.height)], fill=(0, 0, 0, ochiq))
    return im


def abrband(ranglar, fon, yaltiroq):
    im = Image.new("RGB", (W, H), fon)
    d = ImageDraw.Draw(im)
    ustun = 80
    for cx in range(0, W + ustun, ustun):
        for k, cy in enumerate(range(-40, H + 80, 110)):
            rang = ranglar[(cx // ustun + k) % len(ranglar)]
            # olmos (romb) + tomchi shakl — abrbandning «yoyilgan» chetlari
            for j in range(0, 46, 2):
                dx = 34 - j * 0.6 + random.randint(-3, 3)
                d.polygon([(cx, cy - 50 + j), (cx + dx, cy + j // 2), (cx, cy + 55 - j), (cx - dx, cy + j // 2)],
                          fill=rang if j % 6 else fon)
    im = im.filter(ImageFilter.GaussianBlur(1.2))
    # chetlarni gorizontal «yoyish» (ip bo'yalganda siljish)
    px = im.load()
    kop = im.copy().load()
    for y in range(H):
        s = int(4 * math.sin(y * 0.7) + random.randint(-2, 2))
        for x in range(W):
            px[x, y] = kop[(x + s) % W, y]
    if yaltiroq:
        q = Image.new("L", (W, H))
        dq = ImageDraw.Draw(q)
        for x in range(W):
            dq.line([(x, 0), (x, H)], fill=int(70 * (0.5 + 0.5 * math.sin(x / 70.0))))
        im = Image.composite(Image.new("RGB", (W, H), (255, 255, 255)), im, q.point(lambda v: v // 3))
    else:
        tanda(im, 3, 22)
    return im


def chiziqli(ranglar, enlar, shovqin_k=8, ingichka=False):
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    x, i = 0, 0
    while x < W:
        e = enlar[i % len(enlar)]
        d.rectangle([x, 0, x + e, H], fill=ranglar[i % len(ranglar)])
        if ingichka:
            d.line([(x + e // 2, 0), (x + e // 2, H)], fill=(250, 240, 220), width=1)
        x += e
        i += 1
    tanda(im, 4, 20)
    return shovqin(im, shovqin_k)


def shoyi():
    im = Image.new("RGB", (W, H))
    px = im.load()
    for y in range(H):
        for x in range(W):
            t = 0.5 + 0.5 * math.sin((x * 0.6 + y) / 90.0)
            px[x, y] = (int(214 + 30 * t), int(170 + 40 * t), int(180 + 35 * t))
    return im.filter(ImageFilter.GaussianBlur(2))


def baxmal():
    im = Image.new("RGB", (W, H))
    px = im.load()
    for y in range(H):
        for x in range(W):
            t = math.hypot(x - W * 0.35, y - H * 0.3) / W
            px[x, y] = (int(120 - 70 * t), int(10 + 5 * t), int(35 - 15 * t))
    return shovqin(im, 9).filter(ImageFilter.GaussianBlur(0.8))


def chit():
    im = Image.new("RGB", (W, H), (248, 240, 226))
    d = ImageDraw.Draw(im)
    for _ in range(140):
        x, y = random.randint(0, W), random.randint(0, H)
        rang = random.choice([(200, 40, 60), (40, 110, 170), (230, 160, 30)])
        for a in range(5):
            ax = x + 9 * math.cos(a * 2 * math.pi / 5)
            ay = y + 9 * math.sin(a * 2 * math.pi / 5)
            d.ellipse([ax - 6, ay - 6, ax + 6, ay + 6], fill=rang)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(250, 220, 90))
        d.line([(x + 10, y + 10), (x + 22, y + 18)], fill=(60, 130, 70), width=3)
    return tanda(im, 3, 16)


def movut():
    im = Image.new("RGB", (W, H), (170, 22, 30))
    return shovqin(im, 22).filter(ImageFilter.GaussianBlur(1.1))


MATOLAR = {
    "atlas": (lambda: abrband([(240, 190, 30), (200, 20, 60), (40, 150, 80), (120, 40, 160)], (250, 245, 230), True), "Atlas"),
    "adras": (lambda: abrband([(170, 30, 40), (30, 130, 140), (210, 150, 40), (60, 40, 100)], (240, 225, 200), False), "Adras"),
    "beqasam": (lambda: chiziqli([(150, 20, 30), (25, 40, 90), (30, 100, 60), (110, 20, 40), (210, 170, 70)], [26, 14, 34, 8, 18]), "Beqasam"),
    "shoyi": (shoyi, "Shoyi"),
    "baxmal": (baxmal, "Baxmal"),
    "alacha": (lambda: chiziqli([(30, 60, 140), (240, 235, 225), (180, 30, 40), (240, 235, 225)], [10, 4, 8, 4], 10, True), "Alacha"),
    "chit": (chit, "Chit"),
    "movut": (movut, "Qizil movut"),
}


def yorliq(im, matn):
    d = ImageDraw.Draw(im, "RGBA")
    f = shrift(18)
    d.rounded_rectangle([12, H - 44, 12 + d.textlength(matn, font=f) + 24, H - 12], 10, fill=(0, 0, 0, 120))
    d.text((24, H - 39), matn, font=f, fill=(255, 255, 255))
    return im


def matolar():
    papka = os.path.join(P, "rasmlar", "matolar")
    os.makedirs(papka, exist_ok=True)
    for kod, (fn, nom) in MATOLAR.items():
        im = yorliq(fn(), nom + " · naqsh namunasi (illustratsiya)")
        im.save(os.path.join(papka, kod + ".jpg"), quality=84, optimize=True)
        print("✓", kod)


# ---------------- o'lchov qo'llanmasi (bot uchun bitta rasm) ----------------

def odam(d, ox, oy, s=1.0, yon=False):
    """Soddalashtirilgan gavda siluyeti (old yoki yon ko'rinish)."""
    c = (205, 190, 175)
    k = 0.55 if yon else 1.0
    d.ellipse([ox - 18 * s, oy, ox + 18 * s, oy + 40 * s], fill=c)              # bosh
    d.rectangle([ox - 7 * s, oy + 38 * s, ox + 7 * s, oy + 50 * s], fill=c)     # bo'yin
    d.polygon([(ox - 46 * s * k, oy + 52 * s), (ox + 46 * s * k, oy + 52 * s), (ox + 34 * s * k, oy + 120 * s),
               (ox + 28 * s * k, oy + 140 * s), (ox + 44 * s * k, oy + 185 * s), (ox - 44 * s * k, oy + 185 * s),
               (ox - 28 * s * k, oy + 140 * s), (ox - 34 * s * k, oy + 120 * s)], fill=c)  # tana
    d.polygon([(ox - 40 * s * k, oy + 185 * s), (ox - 4 * s, oy + 185 * s), (ox - 8 * s, oy + 300 * s),
               (ox - 30 * s * k, oy + 300 * s)], fill=c)
    d.polygon([(ox + 40 * s * k, oy + 185 * s), (ox + 4 * s, oy + 185 * s), (ox + 8 * s, oy + 300 * s),
               (ox + 30 * s * k, oy + 300 * s)], fill=c)
    if not yon:
        d.polygon([(ox - 46 * s, oy + 54 * s), (ox - 58 * s, oy + 60 * s), (ox - 70 * s, oy + 170 * s),
                   (ox - 58 * s, oy + 172 * s), (ox - 46 * s, oy + 80 * s)], fill=c)
        d.polygon([(ox + 46 * s, oy + 54 * s), (ox + 58 * s, oy + 60 * s), (ox + 70 * s, oy + 170 * s),
                   (ox + 58 * s, oy + 172 * s), (ox + 46 * s, oy + 80 * s)], fill=c)


LENTA = (200, 20, 40)


def gorizontal(d, ox, y, en):
    d.line([(ox - en, y), (ox + en, y)], fill=LENTA, width=5)
    for x in range(int(ox - en), int(ox + en), 10):
        d.line([(x, y - 5), (x, y + 5)], fill=(255, 255, 255), width=1)


def qollanma():
    olchovlar = [("1. Ko'krak", "eng bo'rtgan joyidan, gorizontal", "kokrak"),
                 ("2. Bel", "eng ingichka joyidan", "bel"),
                 ("3. Son (bo'ksa)", "eng keng joyidan", "son"),
                 ("4. Yelka kengligi", "ikki yelka uchi orasi", "yelka"),
                 ("5. Yeng uzunligi", "yelka uchidan bilakkacha", "yeng"),
                 ("6. Kiyim uzunligi", "yelkadan kerakli joygacha", "uzunlik")]
    Wq, Hq = 1200, 940
    im = Image.new("RGB", (Wq, Hq), (255, 248, 236))
    d = ImageDraw.Draw(im)
    f1, f2, f3 = shrift(34), shrift(24), shrift(18)
    d.text((40, 24), "Chevar AI — o'zingizni qanday o'lchaysiz", font=f1, fill=(126, 11, 21))
    for i, (nom, izoh, k) in enumerate(olchovlar):
        x0, y0 = 30 + (i % 3) * 390, 90 + (i // 3) * 400
        d.rounded_rectangle([x0, y0, x0 + 370, y0 + 385], 18, fill=(255, 255, 255), outline=(217, 169, 62), width=2)
        ox, oy, s = x0 + 120, y0 + 22, 0.85
        odam(d, ox, oy, s)
        if k in ("kokrak", "bel", "son"):
            y = {"kokrak": oy + 80 * s, "bel": oy + 125 * s, "son": oy + 168 * s}[k]
            en = {"kokrak": 44, "bel": 32, "son": 46}[k] * s
            gorizontal(d, ox, y, en)
            # yon ko'rinish: lenta pol bilan parallel
            odam(d, ox + 150, oy + 30, 0.7, yon=True)
            yy = oy + 30 + ({"kokrak": 80, "bel": 125, "son": 168}[k]) * 0.7
            d.ellipse([ox + 150 - 26, yy - 7, ox + 150 + 26, yy + 7], outline=LENTA, width=4)
            d.text((ox + 105, oy + 250), "yon tomondan", font=f3, fill=(120, 120, 120))
        elif k == "yelka":
            d.line([(ox - 46 * s, oy + 54 * s), (ox + 46 * s, oy + 54 * s)], fill=LENTA, width=5)
            d.text((ox + 70, oy + 40), "orqa tomondan", font=f3, fill=(120, 120, 120))
        elif k == "yeng":
            d.line([(ox + 46 * s, oy + 54 * s), (ox + 70 * s, oy + 170 * s)], fill=LENTA, width=5)
        else:
            d.line([(ox + 10 * s, oy + 50 * s), (ox + 10 * s, oy + 250 * s)], fill=LENTA, width=5)
        d.text((x0 + 16, y0 + 305), nom, font=f2, fill=(126, 11, 21))
        d.text((x0 + 16, y0 + 338), izoh, font=f3, fill=(60, 60, 60))
    d.text((40, Hq - 42), "Lentani tortmang va bo'sh ham qo'ymang. Yupqa kiyimda, tik turib o'lchang. Hammasi santimetrda.",
           font=f3, fill=(27, 138, 143))
    papka = os.path.join(P, "rasmlar", "olchov")
    os.makedirs(papka, exist_ok=True)
    im.save(os.path.join(papka, "qollanma.png"), optimize=True)
    print("✓ qollanma")


if __name__ == "__main__":
    matolar()
    qollanma()
