# AI maslahatchi, o'lcham validatsiyasi, rasm tahlili va hunarmand profili sinovlari
import sys, os, tempfile, time, json
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,P)
D_=tempfile.mkdtemp(); os.environ["DATA_DIR"]=D_; os.chdir(P)
import core
core.AI_CFG.clear(); core.AI_CFG.update({"ai_provider":"yoq","ai_key":"","ai_model":""})
LOG=[]
def fake(m,**p):
    kb=p.get("reply_markup") or {}
    LOG.append((m,p.get("chat_id"),p.get("text") or p.get("caption") or "",[(b["text"],b.get("callback_data")) for r in kb.get("inline_keyboard",[])+kb.get("keyboard",[]) for b in r]))
    return {"ok":True,"result":{"message_id":1}}
core.api=fake
import bot, katalog, maslahatchi, ilova, usta; bot.api=fake
def msg(u,t=None,photo=None,caption=None):
    m={"chat":{"type":"private"},"from":{"id":u,"first_name":"Ali"},"message_id":1}
    if photo: m["photo"]=[{"file_id":photo}]; m["caption"]=caption or ""
    else: m["text"]=t
    with core.QULF: bot.xabar(m)
def cb(u,d):
    with core.QULF: bot.tugma({"id":"1","from":{"id":u},"data":d,"message":{"message_id":1}})
def kut(u):
    for _ in range(200):
        if u not in bot._AI_BAND: return
        time.sleep(0.02)
def ok(c,n): print(("✅ " if c else "❌ ")+n)
def javoblar(u): return [x for x in LOG if x[1]==u and x[0]=="sendMessage"]
def last(u): return javoblar(u)[-1]
D=core.DATA; M=301; U=302

print("— O'lcham validatsiyasi (majburiy holatlar)")
def api_m(**d):
    try: return ilova.api_maslahat(M,dict(jins="ayol",**d),"")
    except ilova.Xato as e: return {"xato":str(e)}
for boy in ("168","1.68","1,68"):
    r=api_m(boy=boy,vazn="59"); ok("izoh" in r and "TAXMINAN" in r["izoh"] and r["variantlar"][0]["olcham"]["boy"]==168, boy+" + 59 → taxminiy o'lcham, bo'y 168 sm")
r=api_m(boy="",vazn="59"); ok("kiritilmadi" in r.get("xato",""),"Bo'sh bo'y → «kiritilmadi»: "+r.get("xato",""))
r=api_m(boy="baland",vazn="59"); ok("Faqat raqam" in r.get("xato",""),"Harf → «faqat raqam»: "+r.get("xato",""))
r=api_m(boy="168",vazn="ellik"); ok("Faqat raqam" in r.get("xato",""),"Vazn harf → «faqat raqam»")
r=api_m(boy="400",vazn="59"); ok("oralig'ida" in r.get("xato",""),"Noto'g'ri bo'y (400) → oraliq xabari: "+r.get("xato",""))
r=api_m(boy="168",vazn="5"); ok("oralig'ida" in r.get("xato",""),"Noto'g'ri vazn (5) → oraliq xabari")
r=api_m(boy="168",vazn="59",kokrak="88",bel="70",son="96"); ok(r["variantlar"][1]["tavsiya"] and "44 (RU) / S" in r["izoh"],"O'lchovlar bo'yicha aniq o'lcham (44/S)")
r=api_m(boy="168",vazn="59",kokrak="88",bel="82",son="96"); ok("ustangiz bilan" in r["izoh"],"O'lchovlar turli o'lchamga tushsa — ustaga maslahat")
r=api_m(boy="1.68",vazn="59",kokrak="x"); ok("Faqat raqam" in r.get("xato",""),"Ko'krak harf → xato")

print("— AI maslahatchi (AI o'chiq — bilim bazasidan javob)")
for s,soz in (("Adrasdan kundalik nimcha tiktirmoqchiman, qanday fason mos?","nimcha"),
              ("Atlas va shoyi nimasi bilan farq qiladi?","Shoyi"),
              ("Buyurtma berish uchun nimalar kerak?","O'lchamlar")):
    r=maslahatchi.javob(M,s)
    ok(r["ok"] and soz in r["matn"] and r["qayta"],"«"+s+"» → mazmunli javob + qayta urinish")
r=maslahatchi.javob(M,"salom qalesan"); ok(not r["ok"] and "Qayta urinish" in r["matn"],"Javob topilmasa — jim emas, tushunarli xabar")
ok(maslahatchi.rasm_tekshir(b"GIF89a....")[1] and "JPG" in maslahatchi.rasm_tekshir(b"GIF89a")[1],"Noto'g'ri rasm formati → tushunarli xabar")
ok("katta" in maslahatchi.rasm_tekshir(b"\xff\xd8\xff"+b"0"*(8*1024*1024))[1],"Juda katta rasm → tushunarli xabar")

print("— AI maslahatchi (AI ishlaydi — soxta Gemini)")
SORA=[]
def soxta(tizim,tarixi,matn,rasm=None,mime=None,vaqt=45):
    SORA.append((tizim,list(tarixi),matn,rasm,mime))
    if rasm: return {"javob":"Rasmda qizil adrasga o'xshash matodan tikilgan, belga yopishgan nimcha. Mato tarkibini usta tekshiradi.","buyurtma":"Ayollar nimchasi, qizil abrband naqsh, tik yoqa, chetida jiyak"}
    return {"javob":"Kundalik nimcha uchun to'g'ri fason mos.","buyurtma":""}
maslahatchi._gemini=soxta
core.AI_CFG.update({"ai_provider":"gemini","ai_key":"SIR-KALIT"})
msg(M,"/start"); cb(M,"til_uz")
msg(M,"Adrasdan kundalik nimcha tiktirmoqchiman, qanday fason mos?"); kut(M)
ok("to'g'ri fason" in last(M)[2],"Erkin savol (menyusiz) → AI javobi")
ok(D["holatlar"][str(M)]["bosqich"]=="ai" and not D["holatlar"][str(M)].get("karta"),"Erkin savol buyurtma oqimini boshlamadi")
ok(any(x[0]=="sendChatAction" and x[1]==M for x in LOG),"«Yozmoqda…» ko'rsatkichi yuborildi")
msg(M,"Yana bir savol: rangi qanday bo'lsin?"); kut(M)
ok(len(SORA[-1][1])==2 and "nimcha" in SORA[-1][1][0]["matn"],"Kontekst: oldingi savol-javob AI'ga berildi")
JPG=b"\xff\xd8\xff\xe0"+b"0"*100
ilova.rasm_ol=lambda fid: JPG
msg(M,photo="RASM1",caption="Shunga o'xshash tiktirmoqchiman"); kut(M)
ok(SORA[-1][3]==JPG and SORA[-1][4]=="image/jpeg" and "o'xshash" in SORA[-1][2],"Rasm izohi bilan birga AI'ga yuborildi")
ok("Buyurtma tavsifi" in last(M)[2] and any(c=="aib_1" for _,c in last(M)[3]),"Rasm tahlili → usta uchun buyurtma tavsifi + buyurtma tugmasi")
ok("tarkibi" not in SORA[0][0].split("BILIM BAZASI")[0].lower() or "FAKT sifatida aytma" in SORA[0][0],"Tizim ko'rsatmasi: tarkib/o'lchamni fakt sifatida aytmaslik")
cb(M,"aib_1"); ok(D["holatlar"][str(M)]["bosqich"]=="suhbat" and D["holatlar"][str(M)]["karta"].get("tur"),"«Shu bo'yicha buyurtma» → buyurtma kartasi to'ldirila boshladi")
def yiqil(*a,**k): raise RuntimeError("HTTP 429")
maslahatchi._gemini=yiqil
msg(M,"🤖 AI yordamchi"); msg(M,"Kosmos haqida gapir"); kut(M)
ok(last(M)[2].startswith("⚠️") and any(c=="air" for _,c in last(M)[3]),"AI xatosi → tushunarli xabar + «Qayta urinish»")
maslahatchi._gemini=soxta; cb(M,"air"); kut(M); ok(last(M)[2].startswith("🤖"),"«Qayta urinish» oxirgi savolni qayta yubordi")
ok(all("SIR-KALIT" not in str(x) for x in LOG),"Kalit hech qayerga chiqmadi")

print("— Hunarmand profili")
p=core.profil(U); p.update(rol="usta",tasdiq=True,ism="Dilnoza",ustaxona="Dilnoza atelyesi",shahar="Nukus",yonalish="Kashtachilik",muddat="7–10 kun",narx_shart="Mato mijozdan, 50% oldindan",sharhlar=[{"baho":5,"matn":"Juda chiroyli","raqam":"1"}])
msg(M,"🪡 Hunarmandlar"); ok(any(c=="upr_"+str(U) for _,c in last(M)[3]),"Hunarmandlar ro'yxati")
cb(M,"upr_"+str(U)); t=last(M)[2]
ok(all(x in t for x in ("Dilnoza atelyesi","Nukus","Kashtachilik","7–10 kun","50% oldindan","Juda chiroyli")),"Profil: ustaxona, hudud, yo'nalish, muddat, narx sharti, sharh")
ok({c for _,c in last(M)[3]}>={"ubz_"+str(U),"pf_"+str(U),"usv_"+str(U)},"Profil tugmalari: buyurtma, portfolio, savol")
cb(M,"usv_"+str(U)); msg(M,"Kashtali yostiq tikasizmi?"); ok(javoblar(U)[-1][2].find("Kashtali yostiq")>0,"Savol hunarmandga yetib bordi")
cb(M,"ubz_"+str(U)); ok(D["holatlar"][str(M)].get("afzal_usta")==str(U),"«Shu ustaga buyurtma» — afzal usta belgilandi")
cb(M,"kt_akad"); cb(M,"ak_kashta"); ok(any(c=="upr_"+str(U) for x in LOG[-3:] for _,c in x[3]),"Akademiya yo'nalishida shu sohadagi hunarmand havolasi")

print("— Ilova API")
r=ilova.api_ai_maslahat(M,{"matn":"Atlas va shoyi farqi?"},""); ok(r["ok"] and r["matn"],"Ilova: AI maslahatchi javobi")
import base64
r=ilova.api_ai_maslahat(M,{"matn":"","rasm":"data:image/jpeg;base64,"+base64.b64encode(JPG).decode()},""); ok(r["ok"] and r["buyurtma"],"Ilova: rasm tahlili va buyurtma tavsifi")
r=ilova.api_ai_maslahat(M,{"rasm":"data:image/gif;base64,"+base64.b64encode(b"GIF89a").decode()},""); ok(not r["ok"] and "JPG" in r["matn"],"Ilova: noto'g'ri rasm formati xabari")
A=5939503983
with core.QULF: ilova.api_admin_amal(A,{"amal":"ak_nom","id":"quroq","nom":"Quroq va patchwork"},"")
ok(katalog.yonalish("quroq")["nom"]=="Quroq va patchwork","Admin: yo'nalish nomini o'zgartirdi")
with core.QULF: ilova.api_admin_amal(A,{"amal":"ak_yashir","id":"toquv"},"")
ok(all(y["kod"]!="toquv" for y in katalog.yonalishlar()) and katalog.yonalish("toquv"),"Admin: yo'nalishni vaqtincha yashirdi")
with core.QULF: ilova.api_admin_amal(A,{"amal":"ak_qosh","nom":"Kigiz bosish","tavsif":"Jundan kigiz"},"")
ok(any(y["nom"]=="Kigiz bosish" for y in katalog.yonalishlar()),"Admin: yangi yo'nalish qo'shdi")
with core.QULF: ilova.api_admin_qosh(A,{"tur":"dars","hunar":"kashta","nom":"Kashta 2-dars","daraja":"O'rta","havola":"https://youtube.com/watch?v=x"},"")
k=ilova.api_kataloglar(M,{},""); y=[y for y in k["yonalishlar"] if y["kod"]=="kashta"][0]
ok(any(d["daraja"]=="O'rta" for d in y["darslar"]) and any(v["tur"]=="shorts" for v in y["videolar"]),"Admin: darajali video dars; Shorts havolasi bor")
try:
    with core.QULF: ilova.api_admin_amal(M,{"amal":"ak_yashir","id":"kashta"},""); ok(False,"Mijoz akademiyani o'zgartira olmaydi")
except ilova.Xato: ok(True,"Mijoz akademiyani o'zgartira olmaydi")
with core.QULF: ilova.api_usta_xabar(M,{"usta":str(U),"matn":"Salom, do'ppi tikasizmi?"},"")
ok("do'ppi tikasizmi" in javoblar(U)[-1][2] and any(c=="ujv_"+str(M) for _,c in javoblar(U)[-1][3]),"Ilova: hunarmandga savol (javob tugmasi bilan)")
try:
    with core.QULF: ilova.api_admin_amal(A,{"amal":"ak_qosh","nom":"Kulolchilik"},""); ok(False,"Mato-tikuvchilikka oid bo'lmagan hunar qo'shilmaydi")
except ilova.Xato: ok(True,"Mato-tikuvchilikka oid bo'lmagan hunar qo'shilmaydi")
