# 🧵 Chevar AI — qo'llanma

Botda **uch bo'lim** bor:

| Bo'lim | Kim uchun | Nima bo'ladi |
|---|---|---|
| 🤖 **AI bilan buyurtma** | Aniq xohishi bor mijoz | O'z so'zi bilan aytadi → bot aniq varaqa qiladi → hunarmandlar narx beradi |
| 👗 **Dizaynlar** | "Ko'rsatsangiz tanlayman" deydigan mijoz | Tayyor namunalardan tanlaydi → faqat o'lchamini beradi |
| 🛍 **Do'kon** | Tez olmoqchi mijoz | O'lchami tayyor mahsulot → savat → to'lov → uyigacha yetkazish |

---

## 📱 Ilova (Telegram Mini App)

Bot ichida ochiladigan ilova — Play Market/App Store kerak emas. Ochish: bot pastidagi
**«📱 Ilova»** tugmasi yoki /start dagi «📱 Ilovani ochish». Manzil:
https://chevar-ai-production.up.railway.app (faqat Telegram ichida ishlaydi).

Ilovada botdagi hamma narsa bor: AI buyurtma (bosqichli shakl + AI tahlil), dizaynlar,
do'kon va savat, buyurtmalarni kuzatish, takliflar, chek yuklash, baho va sharh, kataloglar,
o'lcham maslahati, hunarmand paneli (taklif, tayyor rasmi, portfolio, dam olish) va admin
paneli (to'lovlar chek rasmi bilan, buyurtmalar, do'kon, hunarmandlar, foydalanuvchilar,
mahsulot/dizayn/dars qo'shish, zaxira).

Pastki menyu: **🏠 Bosh · 🤖 AI yordamchi · 👗 Dizaynlar · 📦 Buyurtmalar · 👤 Profil**.
Matolar, O'lchamlar, Hunarmandlar, Akademiya va Do'kon — Bosh sahifadan bir bosishda.
Har sahifada o'ng pastda kichik robot — AI yordamchini tez ochish tugmasi.

**🤖 AI yordamchi (3D robot)** — oq ipak, qizil, tilla va firuza rangli, boshida do'ppi.
Kirganda qo'l silkitib salomlashadi, javob kutganda «o'ylaydi», javob berganda «gapiradi».
Savol yozish, rasm biriktirish (📷) va «✂️ Shu bo'yicha buyurtma berish» bor. Javob kelmasa —
tushunarli xabar va «🔄 Qayta urinish». Bot va ilovadagi AI bitta (suhbat konteksti umumiy).

Qo'shimcha: ❤️ sevimlilar, 📏 saqlangan o'lchamlar (buyurtmada bir bosishda), 🪡 hunarmandlar
katalogi (reyting, portfolio, sharhlar), 🔍 umumiy qidiruv, Telegram tungi rejimiga moslashadi.

Texnik: `ilova.py` (server, bot bilan bitta jarayonda), `ilova/` (sahifa). Railway'da
`PORT=8080`, `WEBAPP_URL` o'zgaruvchilari. Kompyuterda sinash: `python3 _dev/ishga.py`
(Telegramga xabar yubormaydi) → http://localhost:8765/?dev=<telegram_id>.

## 1. Botni ishga tushirish

### Uy kompyuterida
1. `SOZLASH.command` — token, admin ID lar, karta, komissiya, yetkazish narxi
2. `ISHGA-TUSHIRISH.command` — botni yoqadi
3. `AVTOMATIK-YOQISH.command` — kompyuter yonganda o'zi ishga tushadi
4. `TOXTATISH.command` — to'xtatadi

### Serverda (Railway)
Sozlamalar fayl orqali emas, **Variables** (muhit o'zgaruvchilari) orqali beriladi.
Ro'yxati README.md da.

---

## Tillar

Bot besh variantda ishlaydi: **o'zbek (lotin / кирилл)**, **qoraqalpoq (latın / кирилл)** va
**ingliz**. Kirill yozuvi AI'siz, aniq harf almashtirish bilan ishlaydi — katta yoshdagilar uchun. Yangi foydalanuvchi
`/start` bosganda avval tilni tanlaydi, keyin «🌐 Til» tugmasi bilan almashtiradi.

- Mijoz istalgan tilda yozsa ham, **hunarmandga buyurtma varaqasi o'zbekcha boradi**.
  Shunda chet ellik mijoz ham Qoraqalpog'istondagi tikuvchiga bemalol buyurtma beradi.
- Botdagi doimiy matnlar oldindan tarjima qilingan (`tarjima_tayyor.json`).
  Yangi matnlarni Gemini o'zi tarjima qilib, xotirada saqlab qo'yadi.
- AI band bo'lsa, xabar o'zbekcha boradi — bot to'xtamaydi.
- Qoraqalpoqcha tarjimani bir marta tili ona tili bo'lgan odamga ko'rsatib chiqing:
  `tarjima_tayyor.json` faylida xatosini to'g'rilash mumkin.

## 2. Mijoz nima ko'radi

Menyu:

```
🤖 AI yordamchi     ✂️ Buyurtma berish
👗 Dizaynlar        🛍 Do'kon
🧵 Matolar          📐 O'lchamlar
🪡 Hunarmandlar     🎓 Akademiya
📦 Buyurtmalarim    🛒 Savatim
ℹ️ Yordam           🌐 Til
```
(Hunarmand bo'lish: /usta)

### 🤖 AI yordamchi (maslahatchi) — `maslahatchi.py`
Istalgan savolga javob beradi: fason, rang, mato (kiyim turi va faslga qarab), o'lcham, o'zini
o'lchash, hunarlar, buyurtma jarayoni. Menyusiz yozilgan erkin matn ham shu yerga keladi
(avval buyurtma boshlanib ketardi). Kiyim **rasmini** (izohi bilan) yuborsangiz — turi, rangi,
uslubi va bezaklarini tasvirlaydi va ustaga tushunarli **buyurtma tavsifini** tuzadi; mato
tarkibi va aniq o'lchamni rasmdan fakt sifatida aytmaydi. Har foydalanuvchi uchun oxirgi 12
xabar eslab qolinadi («🧹 Yangi suhbat» — tozalash). Javob kutilayotganda «yozmoqda…»
ko'rinadi; AI band bo'lsa — bilim bazasidan qisqa javob yoki tushunarli xabar + «🔄 Qayta
urinish». Kalitlar logga yozilmaydi. Buyurtma paytida «?» bilan tugagan savol ham shu yerga
boradi, buyurtma kartasi saqlanib qoladi.

### ✂️ Buyurtma berish
Mijoz yozadi: *«To'yga ko'k adras matodan zamonaviy ko'ylak kerak»*
→ bot yetishmagan narsani so'raydi → **buyurtma varaqasi** → o'lchamlar
(bo'y, ko'krak, bel, son) → muddat → telefon → buyurtma hunarmandlarga tarqaladi.

### Mahsulot turiga mos savollar
Bot avval nima kerakligini aniqlaydi: ko'ylak/kiyim, sumka, yubka, nimcha, kashtachilik, aksessuar
yoki boshqa. Keyin **faqat shu turga tegishli** savollarni beradi va aytilganini qayta so'ramaydi:

| Tur | Savollar | O'lchamlar |
|---|---|---|
| Ko'ylak / kiyim | mato, rang, fason, uzunlik, yeng, yoqa, tadbir | bo'y, ko'krak, bel, son |
| Sumka | material, rang, hajm, shakl, dastak, cho'ntak, yopilish, bezak | — |
| Yubka | mato, rang, fason, uzunlik, astar | bel, son |
| Nimcha | mato, rang, fason, uzunlik, yoqa, tugma/fermuar | ko'krak, bel |
| Kashtachilik | buyum, naqsh, rang, mato, naqsh joyi, o'lcham | — |
| Aksessuar | turi, material, rang, dizayn, o'lcham/moslik | — |

Har savolda «⏭ Farqi yo'q» tugmasi bor. Bot shunday gaplarni tushunadi: «boshqa rang»,
«ko'ylak emas, sumka», «oldingi javobimni o'zgartirmoqchiman», «buyurtmani bekor qil»
(avval tasdiq so'raydi), «tikuvchi bilan gaplashmoqchiman» (operatorga yo'naltiradi).
Oxirida **yakuniy karta** ko'rsatiladi — mijoz «✅ Tasdiqlayman» bosmaguncha buyurtma
hunarmandlarga yuborilmaydi. Narx va muddatni AI emas, hunarmand taklif qiladi.

### 👗 Dizaynlar
Rasm bilan namunalar chiqadi. «Shu dizaynda buyurtma berish» → faqat o'lcham
va muddat so'raladi. Qolgani AI buyurtmasi bilan bir xil: hunarmandlar narx beradi.

### 🛍 Do'kon
Kategoriya → mahsulot (rasm, narx, mavjud o'lchamlar) → o'lcham → savat.
Savatda son o'zgartiriladi. Rasmiylashtirishda:
- 🏠 **Yetkazib berish** — manzil so'raladi, narxi qo'shiladi
- 🏪 **O'zim olib ketaman** — yetkazish bepul

Belgilangan summadan katta xaridda yetkazish **bepul**.
To'lov: karta → chek rasmi → admin tasdiqlaydi → 🚚 yo'lga chiqdi → ✅ topshirildi.

---

### 📚 Kataloglar
- **🧵 Milliy matolar** — atlas, adras, beqasam, shoyi, baxmal, alacha, chit, qizil movut:
  naqsh namunasi rasmi (`rasmlar/matolar/`, illustratsiya deb belgilangan — har mato o'z
  rasmi bilan), tarkibi, qalinligi, fasli, xususiyati, rang/naqsh variantlari, qaysi kiyimga
  mosligi, parvarishi. «Shu matodan buyurtma» — mato kartaga oldindan yoziladi.
  Rasmlarni qayta yaratish: `python3 vositalar/rasm_yarat.py`.
- **📐 O'lchamlar** — ayollar (42–56), erkaklar (46–56), bolalar (bo'y 104–152) jadvallari (RU va
  xalqaro) va **rasmli o'lchov qo'llanmasi**: ko'krak, bel, son, yelka kengligi, yeng va kiyim
  uzunligi — har biri uchun lenta qayerdan o'tishi chizilgan rasm (kerak joyda old va yon
  ko'rinish), sodda izoh. Botda bitta rasm (`rasmlar/olchov/qollanma.png`), ilovada har o'lchov
  alohida, o'lchovlar sm da kiritilib profilga saqlanadi.
- **🎓 Hunarmandchilik akademiyasi** — FAQAT mato va tikuvchilikka oid 9 yo'nalish:
  Tikuvchilik, Milliy kiyim tikish, Kashtachilik, Zardo'zlik, Ko'rpachado'zlik, Do'ppido'zlik,
  Quroqchilik, To'quvchilik, Mato bezash. Har birida: tanishtiruv, nimalar tayyorlanadi (ilovada
  rasmlar bilan), asbob-materiallar, darslar boshlang'ich → o'rta → murakkab, har daraja uchun
  YouTube to'liq videolar va Shorts havolasi, shu yo'nalishdagi Chevar AI hunarmandlari.
  Naqqoshlik, gilamdo'zlik, misgarlik, kulolchilik, yog'och o'ymakorligi — kiritilmaydi (admin
  ham qo'sha olmaydi). Admin (ilovada): yo'nalish qo'shish, nomini o'zgartirish, vaqtincha
  yashirish, darajali video biriktirish. Botda: Kataloglar → «➕ Akademiyaga dars qo'shish» →
  yo'nalish → daraja → nom → tavsif → video fayl yoki havola.

### O'lcham bo'yicha maslahat
Buyurtmada o'lcham so'ralganda «🤖 O'lchamni maslahat bering» tugmasi bor: kim uchun (ayol,
erkak, bola) → bo'y → vazn → ko'krak → bel → son (bilmasa «⏭ O'tkazib yuborish»).
Bo'y **168, 1.68 yoki 1,68** ko'rinishida qabul qilinadi; bo'sh, harf yoki noto'g'ri qiymatga
aniq xabar chiqadi. Bo'y+vazn — faqat taxminiy o'lcham; aylanalar berilsa, har biriga sig'adigan
eng kichik o'lcham olinadi (RU va xalqaro jadval). O'lchovlar turli o'lchamga tushsa — eng kattasi
tanlanadi va ustaga aniqlashtirish maslahat beriladi. Har doim eslatma: yakuniy o'lcham fason,
mato va tikish usuliga bog'liq. Mijoz tanlagan variant kartaga yoziladi.

### 🪡 Hunarmandlar
Ro'yxat va profil: ism yoki ustaxona nomi, hudud, yo'nalish, portfolio, buyurtma turlari,
taxminiy muddat, narx kelishuv shartlari, reyting va sharhlar (faqat yakunlangan buyurtmalardan).
Tugmalar: «✂️ Shu ustaga buyurtma» (buyurtma avval shu ustaga «Mijoz aynan sizni tanladi»
belgisi bilan boradi), «✉️ Savol yozish» (bot orqali, telefon raqam ko'rinmaydi), portfolio.
Hunarmand bu maydonlarni ro'yxatdan o'tishda yoki «Profilim → tahrirlash»da to'ldiradi.

### Taklif va to'lov sharti
Taklifda mijoz tasdiqlashdan **oldin** ko'radi: narx, muddat, to'lov sharti (masalan 50%
oldindan — summasi bilan, qolgani tayyor bo'lganda) va ustaning narx kelishuv shartlari.

### Buyurtma holatlari
📝 Qoralama → ⏳ Tasdiqlash kutilmoqda → 📤 Hunarmandga yuborildi → 👀 Hunarmand ko'rib
chiqmoqda → 💬 Narx va muddat kelishilmoqda → ✅ Tasdiqlandi → 🪡 Tikilmoqda → 🎊 Tayyor →
🚚 Yetkazilmoqda → 📦 Yetkazildi (yoki ❌ Bekor qilindi). Mijoz taklif ostidagi «❓ Savol berish»
bilan ustaga savol beradi; usta «❌ Rad etish» bilan buyurtmani olmasligi mumkin.

### Yordam
FAQ (narx, to'lov, kuzatish, o'zgartirish) va «📞 Operatorga yozish». Murojaat adminlarga
boradi, admin «↩️ Javob yozish» bilan bot orqali javob beradi.

### Buyurtmani kuzatish
«📦 Buyurtmalarim» → «📍 #1001 ni kuzatish»: 📥 Qabul qilindi → 🪡 Tikilmoqda → 🎊 Tayyor →
🚚 Yetkazilmoqda → ✅ Topshirildi, har bosqich sanasi bilan. Yakuniy to'lovdan keyin buyurtma
«yetkazilmoqda» bo'ladi; mijoz «✅ Qabul qilib oldim» bosadi (unutsa — admin panelidan belgilanadi).
Shundan keyin baho (1–5 ⭐️) va matnli **sharh** so'raladi. Sharhlar keyingi takliflarda ko'rinadi.

## 3. Hunarmand nima qiladi

1. «🪡 Men hunarmandman» → 5 savol (ism, shahar, ixtisos, tajriba, telefon)
2. Admin tasdiqlaydi
3. Yangi buyurtmalar avtomatik keladi (dizayn tanlangan bo'lsa — rasmi bilan)
4. «💰 Narx taklif qilish» → o'z narxi + necha kun
5. Mijoz tanlasa xabar keladi → to'lovdan keyin ishni boshlaydi
6. «✅ Tayyor bo'ldi» → mijoz qolgan to'lovni qiladi → hunarmand baholanadi

---

### Hunarmandning qo'shimcha imkoniyatlari
- 🖼 **Portfolio** — 10 tagacha ish rasmi. Mijoz taklifni ko'rganda «Ishlarini ko'rish» tugmasi chiqadi
- 💬 **Taklifga izoh** — narx va muddatdan keyin mijozga qisqa izoh yoziladi
- ⭐️ **Reyting** — taklifda baho va bajarilgan ishlar soni ko'rinadi
- ✉️ **Mijoz bilan yozishuv** — bot orqali, telefon raqam oshkor bo'lmaydi
- 📸 **Tayyor ish rasmi** — «Tayyor bo'ldi» bosilganda kiyim rasmi mijozga boradi
- ⏸ **Dam olish** — vaqtincha yangi buyurtma kelmaydi
- ✏️ **Profilni tahrirlash** — «👤 Profilim» ichida

## 4. Admin nima qiladi

`/admin` buyrug'i. **Bir nechta admin** bo'lishi mumkin — hammasiga bir xil
xabar boradi.

Panel tugmalari:
- 🪡 **Hunarmandlar** — har bir hunarmandning to'liq profili: ism (bosilsa Telegram
  profili ochiladi), username, telefon, shahar, ixtisos, tajriba, reyting, takliflar,
  bajarilgan ishlar, ishlab topgan puli, portfolio. Arizani tasdiqlash, bloklash
- 🤖 **Tikish buyurtmalari** — faol buyurtmalar ro'yxati
- 🛍 **Do'kon buyurtmalari** — to'lovni tasdiqlash, 🚚 yo'lga chiqdi, ✅ topshirildi
- 👗 **Dizayn qo'shish** — nom, tavsif, mato, rang, narx, **rasm**
- 🛒 **Mahsulot qo'shish** — nom, tavsif, kategoriya, narx, o'lchamlar (`S:2, M:5, L:3`), **rasm**
- 📋 **Ro'yxat** — qo'shilganlarni ko'rish

Yashirish/qayta yoqish: `/ochir D3` yoki `/ochir M5`

Statistikada: foydalanuvchilar, hunarmandlar, tikish aylanmasi va **foydasi**,
do'kon aylanmasi.

---

### Foydalanuvchilar
«👥 Foydalanuvchilar» — barcha mijozlar oxirgi faollik bo'yicha, 10 tadan. Ismni bossangiz
to'liq profil: ism (Telegram profiliga havola), username, telefon, manzil, tili,
qo'shilgan sana, oxirgi faollik, buyurtmalar, xaridlar, savati, jami to'lagan puli.
Shu yerdan bloklash mumkin. Qidirish: `/topish ism`, `/topish @username`,
`/topish telefon` yoki `/topish ID`.

### Dizaynlar
14 ta boshlang'ich namuna (sumkalar, nimchalar, ko'ylaklar, kurtka va chapanlar,
erkaklar kiyimi, bosh kiyimlar) bot birinchi ishga tushganda o'zi qo'shiladi.
Ular `rasmlar/dizaynlar/` papkasida va `dizaynlar_boshlangich.json` faylida.
Yashirish: `/ochir N05`.

## 5. Pul qanday hisoblanadi

**Tikish buyurtmalarida** hunarmand o'z narxini yozadi, bot ustiga komissiyani qo'shadi.

Komissiya 30% da:

| Kim | Qancha |
|---|---|
| Hunarmand yozgan narx | 500 000 so'm |
| Mijozga ko'rinadigan narx | **715 000 so'm** |
| Sizga qoladi | **215 000 so'm** |
| Oldindan to'lov (50%) | 358 000 so'm |

**Do'konda** narxni siz to'g'ridan-to'g'ri belgilaysiz — foyda to'liq sizniki
(tan narxidan tashqari).

Yetkazib berish narxi va bepul chegarasi sozlamada.

---

## 6. AI haqida

**A) Kalitsiz** — ichki lug'at mato, rang, fason, kiyim turi va tadbirni matndan
o'zi topadi. Tekin, internetsiz ham ishlaydi.

**B) Kalit bilan** (hozir ulangan: **Google Gemini**, bepul) — jonli suhbat,
maslahat beradi, aniqroq savol qo'yadi.
Kalit: https://aistudio.google.com/apikey

AI ishlamay qolsa (kalit tugadi, internet yo'q) bot **avtomat** kalitsiz rejimga
o'tadi va to'xtamaydi.

---

## 7. Maxfiylik

`config.json` (token, karta, AI kalit) va `data.json` (mijozlar bazasi)
GitHubga **tushmaydi** — `.gitignore` da. Serverda bu ma'lumotlar Variables
ichida saqlanadi.

`data.json` — butun bazangiz. Vaqti-vaqti bilan nusxasini saqlang.

---

## 8. Tez-tez uchraydigan savollar

**Buyurtma hunarmandlarga bormadi?**
Tasdiqlangan hunarmand yo'q. `/admin` → «Hunarmand arizalari».

**Do'konda mahsulot ko'rinmayapti?**
Zaxirasi tugagan yoki `/ochir` bilan yashirilgan bo'lishi mumkin.

**Rasm qo'shilmadi?**
Rasmni **rasm** sifatida yuboring (fayl sifatida emas).

**Bot javob bermayapti?**
Railway'da: Deployments → Logs. Uyda: `bot.log` fayli.

---

## 9. Keyingi bosqichlar

- [ ] Hunarmandlar reytingi bo'yicha saralash va portfolio
- [ ] Rus va ingliz tillari (chet el mijozlari)
- [ ] Click/Payme orqali avtomatik to'lov
- [ ] Kuryer holatini kuzatish (trek raqami)
- [ ] Chegirmalar va promo-kodlar

---

Muallif: **Mirzabek Shukurullayev** · 📞 +998910964410 · Telegram: @diumuser
