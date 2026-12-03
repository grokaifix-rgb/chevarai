/* Chevar AI — AI yordamchi (3D robot), rasmli o'lchov qo'llanmasi, matolar, akademiya, hunarmand profili.
   Muallif: Mirzabek Shukurullayev · @diumuser */
"use strict";

Object.assign(T, {
  "AI yordamchi": ["AI járdemshi", "AI assistant"],
  "Profil": ["Profil", "Profile"],
  "Buyurtma berish": ["Buyırtpa beriw", "Place an order"],
  "Savol berish": ["Soraw beriw", "Ask a question"],
  "Fason, rang, mato va o'lcham bo'yicha maslahat oling yoki kiyim rasmini yuboring.": ["Fason, reń, gezleme hám ólshem boyınsha másláhát alıń yamasa kiyim súwretin jiberiń.", "Get advice on style, colour, fabric and size, or send a photo of a garment."],
  "Savolingizni yozing...": ["Sorawıńızdı jazıń...", "Type your question..."],
  "Qayta urinish": ["Qayta urınıw", "Try again"],
  "Yangi suhbat": ["Jańa sáwbet", "New chat"],
  "Shu bo'yicha buyurtma berish": ["Usı boyınsha buyırtpa beriw", "Order this"],
  "Buyurtma tavsifi": ["Buyırtpa táriypi", "Order description"],
  "O'ylayapman": ["Oylap atırman", "Thinking"],
  "Javob kelmadi (internet yoki server band). Qayta urinib ko'ring.": ["Juwap kelmedi (internet yamasa server bánt). Qayta urınıp kóriń.", "No answer (network or server busy). Please try again."],
  "Qo'llanma": ["Qollanba", "Guide"],
  "Jadval": ["Keste", "Size chart"],
  "O'lchamimni aniqlash": ["Ólshemimdi anıqlaw", "Find my size"],
  "To'lov sharti": ["Tólew shárti", "Payment terms"],
  "oldindan": ["aldınnan", "upfront"],
  "qolgani tayyor bo'lganda": ["qalǵanı tayar bolǵanda", "the rest when ready"],
  "Asboblar va materiallar": ["Ásbaplar hám materiallar", "Tools and materials"],
  "Nimalar tayyorlanadi": ["Neler tayarlanadı", "What is made"],
  "Darslar": ["Sabaqlar", "Lessons"],
  "Shu yo'nalishdagi hunarmandlar": ["Usı baǵdardaǵı ónermentler", "Artisans in this field"],
  "Shu ustaga buyurtma": ["Usı ustaǵa buyırtpa", "Order from this artisan"],
  "Savol yozish": ["Soraw jazıw", "Write a question"],
  "Portfolio": ["Portfolio", "Portfolio"],
  "Sharhlar faqat yakunlangan buyurtmalardan.": ["Pikirler tek juwmaqlanǵan buyırtpalardan.", "Reviews come only from completed orders."],
  "Profilni tahrirlash": ["Profildi ózgertiw", "Edit profile"],
});

/* ======================= 3D robot ======================= */
const RANG = { oq: 0xfff8ec, qizil: 0xb3121e, tilla: 0xd9a93e, firuza: 0x1b8a8f, tq: 0x1d1410 };

function robotSvg(kichik) {
  return `<svg class="robot-svg${kichik ? " kichik" : ""}" viewBox="0 0 120 150" aria-label="Chevar AI robot">
    <ellipse cx="60" cy="146" rx="28" ry="4" fill="rgba(0,0,0,.15)"/>
    <g class="tana-g">
      <ellipse cx="60" cy="118" rx="30" ry="26" fill="#FFF8EC" stroke="#E8D9BF"/>
      <path d="M36 104 Q60 120 84 104" stroke="#B3121E" stroke-width="7" fill="none"/>
      <circle cx="60" cy="122" r="3.4" fill="#D9A93E"/><circle cx="60" cy="132" r="3.4" fill="#D9A93E"/>
      <g class="qol-o"><rect x="86" y="98" width="9" height="28" rx="4.5" fill="#FFF8EC" stroke="#E8D9BF"/><circle cx="90.5" cy="128" r="5.5" fill="#D9A93E"/></g>
      <rect x="25" y="98" width="9" height="28" rx="4.5" fill="#FFF8EC" stroke="#E8D9BF"/><circle cx="29.5" cy="128" r="5.5" fill="#D9A93E"/>
      <rect x="55" y="86" width="10" height="8" fill="#D9A93E"/>
      <g class="bosh-g">
        <rect x="22" y="34" width="76" height="56" rx="26" fill="#FFF8EC" stroke="#E8D9BF"/>
        <rect x="31" y="45" width="58" height="34" rx="17" fill="#1D1410"/>
        <g class="kozlar"><circle cx="48" cy="60" r="6.5" fill="#3ED3D6"/><circle cx="72" cy="60" r="6.5" fill="#3ED3D6"/>
          <circle cx="50" cy="58" r="2" fill="#fff"/><circle cx="74" cy="58" r="2" fill="#fff"/></g>
        <path class="og" d="M50 70 Q60 78 70 70" stroke="#FF4D5E" stroke-width="3.2" fill="none" stroke-linecap="round"/>
        <circle cx="37" cy="72" r="3" fill="#FF8FA0" opacity=".7"/><circle cx="83" cy="72" r="3" fill="#FF8FA0" opacity=".7"/>
        <circle cx="21" cy="62" r="5" fill="#D9A93E"/><circle cx="99" cy="62" r="5" fill="#D9A93E"/>
        <path d="M34 36 L40 16 L80 16 L86 36 Z" fill="#1F2A1F"/>
        <rect x="33" y="31" width="54" height="6" rx="2" fill="#D9A93E"/>
        <path d="M45 27 q4 -8 8 0 q-4 4 -8 0 M67 27 q4 -8 8 0 q-4 4 -8 0" fill="#fff"/>
      </g>
      <g class="nuqtalar"><circle cx="96" cy="22" r="3" fill="#1B8A8F"/><circle cx="105" cy="14" r="3.5" fill="#1B8A8F"/><circle cx="114" cy="5" r="4" fill="#1B8A8F"/></g>
    </g></svg>`;
}
window.robotKichik = el => { if (el) el.innerHTML = robotSvg(true); };

function threeYukla() {
  if (window.THREE) return Promise.resolve(window.THREE);
  if (window._threeP) return window._threeP;
  window._threeP = new Promise((ok, yoq) => {
    const s = document.createElement("script");
    s.src = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js";
    s.onload = () => window.THREE ? ok(window.THREE) : yoq(new Error("three"));
    s.onerror = () => yoq(new Error("three"));
    setTimeout(() => yoq(new Error("vaqt")), 8000);
    document.head.appendChild(s);
  });
  return window._threeP;
}

/* Robot boshqaruvchisi: holat("salom" | "gapir" | "oyla" | "kutish") */
function robotYarat(el) {
  let holat = "salom", holatVaqt = performance.now();
  const ctl = { holat: h => { holat = h; holatVaqt = performance.now(); el.dataset.holat = h; }, to: () => {} };
  el.innerHTML = robotSvg(false);
  el.dataset.holat = "salom";
  threeYukla().then(THREE => {
    if (!el.isConnected) return;
    let renderer;
    try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true }); } catch (_) { return; }
    const w = el.clientWidth || 300, h = el.clientHeight || 220;
    renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
    renderer.setSize(w, h);
    const scene = new THREE.Scene();
    const cam = new THREE.PerspectiveCamera(32, w / h, 0.1, 100);
    cam.position.set(0, -0.55, 10.6);
    scene.add(new THREE.HemisphereLight(0xffffff, 0x8a6a4a, 0.95));
    const dl = new THREE.DirectionalLight(0xffffff, 0.75); dl.position.set(3, 5, 6); scene.add(dl);
    const M = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: 0.4, metalness: 0.05 }, o));
    const mOq = M(RANG.oq, { roughness: 0.32 }), mTilla = M(RANG.tilla, { metalness: 0.65, roughness: 0.3 });
    const mQizil = M(RANG.qizil), mTq = M(RANG.tq, { roughness: 0.25 }), mFiruza = M(0x3ed3d6, { emissive: 0x1b8a8f, emissiveIntensity: 0.9 });
    const mesh = (g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); return o; };
    const robot = new THREE.Group(); scene.add(robot);
    // tana
    const tana = mesh(new THREE.SphereGeometry(1, 32, 24), mOq, 0, -1.7, 0); tana.scale.set(0.95, 1.0, 0.75); robot.add(tana);
    const kamar = mesh(new THREE.TorusGeometry(0.86, 0.07, 12, 40), M(RANG.firuza), 0, -1.95, 0); kamar.rotation.x = Math.PI / 2; kamar.scale.set(1, 0.8, 1); robot.add(kamar);
    const lenta = mesh(new THREE.TorusGeometry(0.9, 0.08, 10, 40, Math.PI * 0.9), mQizil, 0, -1.35, 0.05); lenta.rotation.set(Math.PI / 2.4, 0, Math.PI * 1.05); robot.add(lenta);
    [-1.45, -1.75].forEach(y => robot.add(mesh(new THREE.SphereGeometry(0.07, 12, 10), mTilla, 0, y, 0.74)));
    robot.add(mesh(new THREE.CylinderGeometry(0.2, 0.24, 0.3, 20), mTilla, 0, -0.68, 0));
    // qo'llar
    const qol = (s) => { const g = new THREE.Group(); g.position.set(0.92 * s, -1.2, 0);
      g.add(mesh(new THREE.CylinderGeometry(0.13, 0.11, 0.8, 16), mOq, 0, -0.4, 0)); g.add(mesh(new THREE.SphereGeometry(0.17, 16, 12), mTilla, 0, -0.85, 0));
      g.rotation.z = s * 0.25; robot.add(g); return g; };
    const qolO = qol(1), qolC = qol(-1);
    // bosh
    const bosh = new THREE.Group(); bosh.position.y = 0.35; robot.add(bosh);
    const b = mesh(new THREE.SphereGeometry(1, 40, 30), mOq); b.scale.set(1.18, 0.95, 0.95); bosh.add(b);
    const visor = mesh(new THREE.SphereGeometry(1, 32, 24), mTq, 0, -0.04, 0.42); visor.scale.set(0.8, 0.52, 0.58); bosh.add(visor);
    const koz = s => { const k = mesh(new THREE.SphereGeometry(0.15, 20, 16), mFiruza, 0.33 * s, 0.05, 0.98);
      k.add(mesh(new THREE.SphereGeometry(0.045, 10, 8), M(0xffffff, { emissive: 0xffffff }), 0.04, 0.05, 0.12)); bosh.add(k); return k; };
    const kozO = koz(1), kozC = koz(-1);
    const og = mesh(new THREE.TorusGeometry(0.2, 0.04, 8, 24, Math.PI), M(0xff4d5e, { emissive: 0xb3121e, emissiveIntensity: 0.6 }), 0, -0.2, 0.97);
    og.rotation.z = Math.PI; bosh.add(og);
    [-1, 1].forEach(s => { const y = mesh(new THREE.SphereGeometry(0.08, 12, 10), M(0xff8fa0), 0.6 * s, -0.22, 0.8); y.scale.z = 0.4; bosh.add(y);
      bosh.add(mesh(new THREE.SphereGeometry(0.16, 16, 12), mTilla, 1.17 * s, 0, 0)); });
    // do'ppi (to'rt qirrali, oq qalampir naqshli, tilla jiyakli)
    const doppi = new THREE.Group(); doppi.position.set(0, 0.86, 0); doppi.rotation.set(-0.12, Math.PI / 4, 0.08); bosh.add(doppi);
    doppi.add(mesh(new THREE.CylinderGeometry(0.58, 0.7, 0.42, 4, 1), M(0x1f2a1f, { roughness: 0.6 }), 0, 0.12, 0));
    doppi.add(mesh(new THREE.CylinderGeometry(0.72, 0.72, 0.08, 4, 1), mTilla, 0, -0.1, 0));
    for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2 + Math.PI / 4;
      const q = mesh(new THREE.SphereGeometry(0.11, 12, 10), M(0xffffff), Math.sin(a) * 0.5, 0.13, Math.cos(a) * 0.5);
      q.scale.set(0.55, 1, 0.35); q.rotation.y = a; q.rotation.z = 0.5; doppi.add(q); }
    // o'ylash nuqtalari
    const nuq = [0, 1, 2].map(i => { const n = mesh(new THREE.SphereGeometry(0.09 + i * 0.03, 12, 10), M(RANG.firuza, { emissive: RANG.firuza, emissiveIntensity: 0.5 }), 1.2 + i * 0.32, 1.35 + i * 0.3, 0); n.visible = false; robot.add(n); return n; });
    el.innerHTML = ""; el.appendChild(renderer.domElement); el.classList.add("uch-d");
    let qarash = { x: 0, y: 0 };
    el.onpointermove = ev => { const r = el.getBoundingClientRect(); qarash = { x: (ev.clientX - r.left) / r.width - 0.5, y: (ev.clientY - r.top) / r.height - 0.5 }; };
    el.onpointerleave = () => { qarash = { x: 0, y: 0 }; };
    const t0 = performance.now();
    const kadr = () => {
      if (!el.isConnected) { renderer.dispose(); return; }
      requestAnimationFrame(kadr);
      const t = (performance.now() - t0) / 1000, ht = (performance.now() - holatVaqt) / 1000;
      robot.position.y = Math.sin(t * 1.6) * 0.08;
      bosh.rotation.y += ((qarash.x * 0.7 + Math.sin(t * 0.5) * 0.12) - bosh.rotation.y) * 0.08;
      bosh.rotation.x += ((qarash.y * 0.4) - bosh.rotation.x) * 0.08;
      const pirpir = (t % 3.6) < 0.12 ? 0.15 : 1;
      kozO.scale.y = kozC.scale.y = pirpir;
      let ogY = 1, qolZ = -0.25, qolX = 0, boshZ = 0, nuqKor = false;
      if (holat === "salom") { qolZ = -2.4 + Math.sin(ht * 9) * 0.35; qolX = 0; if (ht > 2.6) ctl.holat("kutish"); }
      else if (holat === "gapir") { ogY = 0.6 + Math.abs(Math.sin(ht * 14)) * 1.4; qolZ = -0.5 + Math.sin(ht * 3) * 0.2; }
      else if (holat === "oyla") { boshZ = 0.18; kozO.position.y = kozC.position.y = 0.12; qolZ = -1.9; qolX = -0.6; nuqKor = true; }
      if (holat !== "oyla") kozO.position.y = kozC.position.y = 0.05;
      og.scale.y += (ogY - og.scale.y) * 0.4;
      qolO.rotation.z += (qolZ - qolO.rotation.z) * 0.15; qolO.rotation.x += (qolX - qolO.rotation.x) * 0.15;
      bosh.rotation.z += (boshZ - bosh.rotation.z) * 0.08;
      nuq.forEach((n, i) => { n.visible = nuqKor; n.position.y = 1.35 + i * 0.3 + Math.sin(t * 4 + i) * 0.06; });
      renderer.render(scene, cam);
    };
    kadr();
  }).catch(() => { /* SVG robot qoladi */ });
  return ctl;
}

/* Tez kirish tugmasi (har sahifada, AI sahifasidan tashqari) */
(function tezTugma() {
  const b = document.createElement("button");
  b.id = "aiTez"; b.className = "ai-tez"; b.innerHTML = robotSvg(true); b.title = "AI";
  b.onclick = () => { titra(); och("ai", null, true); };
  document.body.appendChild(b);
  const asl = och;
  window.och = och = function (s, p, tr) { b.hidden = s === "ai" || s === "admin"; return asl(s, p, tr); };
})();

/* ======================= AI yordamchi sahifasi ======================= */
H.ai = H.ai || { xabarlar: [] };

async function aiSora(d, ms = 75000) {
  const ac = new AbortController();
  const v = setTimeout(() => ac.abort(), ms);
  try {
    const r = await fetch("/api/ai_maslahat", { method: "POST", signal: ac.signal,
      headers: { "Content-Type": "application/json", "X-Token": H.token }, body: JSON.stringify(d) });
    let j = {}; try { j = await r.json(); } catch (_) {}
    if (!r.ok) throw new Error(j.xato || ("Xato " + r.status));
    return j;
  } finally { clearTimeout(v); }
}

const matnHtml = s => e(s).replace(/\n/g, "<br>");

SAHIFALAR.ai = async (el) => {
  const misollar = ["Adrasdan kundalik nimcha tiktirmoqchiman, qanday fason mos?", "Atlas va shoyi nimasi bilan farq qiladi?",
    "Buyurtma berish uchun nimalar kerak?", "O'zimni qanday o'lchayman?", "Qishga qaysi mato mos?"];
  el.innerHTML = `<header class="ai-bosh"><div class="robot-sahna" id="rS"></div>
    <div><h1>${e(t("AI yordamchi"))}</h1><p>${e(t("Fason, rang, mato va o'lcham bo'yicha maslahat oling yoki kiyim rasmini yuboring."))}</p>
    <button class="tugma oq kichik" id="aiYangi" style="width:auto">🧹 ${e(t("Yangi suhbat"))}</button></div></header>
    <main class="chat" id="chat"></main>
    <div class="chiplar misollar" id="mis">${misollar.map(m => `<button class="chip">${e(tc(m))}</button>`).join("")}</div>
    <div class="yozish"><button id="aiR" title="📷">📷</button><div class="kirit"><div id="aiRP"></div>
      <textarea id="aiM" rows="1" placeholder="${e(t("Savolingizni yozing..."))}"></textarea></div><button id="aiY" class="yubor">➤</button></div>`;
  const robot = robotYarat($("#rS"));
  const chat = $("#chat");
  let rasm = null, band = false;
  const pastga = () => window.scrollTo({ top: document.body.scrollHeight, behavior: "smooth" });
  const pufak = (x) => {
    const d = document.createElement("div");
    d.className = "xabar " + (x.kim === "men" ? "men" : "ai") + (x.xato ? " xato" : "");
    d.innerHTML = (x.rasm ? `<img src="${x.rasm}">` : "") + (x.matn ? `<p>${matnHtml(x.matn)}</p>` : "")
      + (x.buyurtma ? `<div class="tavsif"><b>📝 ${e(t("Buyurtma tavsifi"))}</b><p>${matnHtml(x.buyurtma)}</p>
         <button class="tugma kichik" data-b="1">✂️ ${e(t("Shu bo'yicha buyurtma berish"))}</button></div>` : "")
      + (x.qayta ? `<button class="tugma oq kichik" data-q="1" style="margin-top:8px">🔄 ${e(t("Qayta urinish"))}</button>` : "");
    const bb = d.querySelector("[data-b]");
    if (bb) bb.onclick = () => urin(async () => {
      bb.disabled = true;
      try { const r = await api("ai_ajrat", { matn: x.buyurtma });
        r.karta.izoh = (x.buyurtma || "").slice(0, 300);
        och("buyurtma", { karta: r.karta }, true); } finally { bb.disabled = false; }
    });
    const qb = d.querySelector("[data-q]");
    if (qb) qb.onclick = () => { qb.remove(); yubor(x.sorov, true); };
    chat.appendChild(d);
    return d;
  };
  const chiz = () => { chat.innerHTML = ""; H.ai.xabarlar.forEach(pufak); };
  if (!H.ai.xabarlar.length) H.ai.xabarlar.push({ kim: "ai", matn: tc("Assalomu alaykum! Men Chevar AI yordamchisiman 🤖\nKiyim fasoni, rangi, matosi va o'lchami bo'yicha maslahat beraman. Kiyim rasmini yuborsangiz — tahlil qilib, ustaga tushunarli buyurtma tavsifini tuzaman.") });
  chiz();
  $("#mis").hidden = H.ai.xabarlar.length > 2;
  async function yubor(sorov, qayta) {
    if (band) return;
    band = true; $("#mis").hidden = true;
    if (!qayta) { const x = { kim: "men", matn: sorov.matn, rasm: sorov.rasm }; H.ai.xabarlar.push(x); pufak(x); }
    const kut = pufak({ kim: "ai", matn: "" }); kut.classList.add("kutish"); kut.innerHTML = `<span></span><span></span><span></span> <small>${e(t("O'ylayapman"))}…</small>`;
    robot.holat("oyla"); pastga();
    let x;
    try {
      const r = await aiSora(sorov);
      x = { kim: "ai", matn: r.matn, buyurtma: r.buyurtma, qayta: r.qayta, xato: !r.ok, sorov };
    } catch (err) {
      x = { kim: "ai", matn: err.name === "AbortError" || /fetch|network/i.test(err.message) ? t("Javob kelmadi (internet yoki server band). Qayta urinib ko'ring.") : tc(err.message), qayta: true, xato: true, sorov };
    }
    kut.remove(); H.ai.xabarlar.push(x); pufak(x);
    robot.holat(x.xato ? "kutish" : "gapir");
    if (!x.xato) setTimeout(() => robot.holat("kutish"), Math.min(9000, 1200 + (x.matn || "").length * 28));
    try { tg && tg.HapticFeedback.notificationOccurred(x.xato ? "warning" : "success"); } catch (_) {}
    band = false; pastga();
  }
  const jonat = () => {
    const matn = $("#aiM").value.trim();
    if (!matn && !rasm) return;
    const s = { matn }; if (rasm) s.rasm = rasm;
    $("#aiM").value = ""; rasm = null; $("#aiRP").innerHTML = "";
    yubor(s);
  };
  $("#aiY").onclick = jonat;
  $("#aiM").onkeydown = ev => { if (ev.key === "Enter" && !ev.shiftKey) { ev.preventDefault(); jonat(); } };
  $("#aiM").oninput = ev => { ev.target.style.height = "auto"; ev.target.style.height = Math.min(120, ev.target.scrollHeight) + "px"; };
  $("#aiR").onclick = async () => { rasm = await rasmTanla();
    $("#aiRP").innerHTML = rasm ? `<div class="rasm-chip"><img src="${rasm}"><button>✕</button></div>` : "";
    const x = $("#aiRP button"); if (x) x.onclick = () => { rasm = null; $("#aiRP").innerHTML = ""; }; };
  el.querySelectorAll("#mis .chip").forEach(c => c.onclick = () => yubor({ matn: c.textContent }));
  $("#aiYangi").onclick = () => urin(async () => { await api("ai_maslahat", { yangi: 1 }); H.ai.xabarlar = []; och("ai"); });
};

/* ======================= O'lchov qo'llanmasi (rasmli) ======================= */
const OLCHOVLAR = [
  ["kokrak", "Ko'krak aylanasi", "Lentani ko'krakning eng bo'rtgan joyidan, qo'ltiq ostidan o'tkazing. Orqada lenta pastga tushib ketmasin — pol bilan parallel bo'lsin.", 92],
  ["bel", "Bel aylanasi", "Belning eng ingichka joyidan (odatda kindikdan biroz yuqori) o'lchang. Qorinni ichga tortmang.", 74],
  ["son", "Son (bo'ksa) aylanasi", "Dumbaning eng keng joyidan, oyoqlarni jips qo'yib o'lchang.", 100],
  ["yelka", "Yelka kengligi", "Orqa tomondan, bir yelka uchidan ikkinchisigacha to'g'ri chiziq bo'ylab o'lchang. Buni boshqa odam o'lchagani yaxshi.", 40],
  ["yeng", "Yeng uzunligi", "Yelka uchidan bilak suyagigacha, qo'lni biroz bukib o'lchang.", 60],
  ["uzunlik", "Kiyim uzunligi", "Yelkaning bo'yinga yaqin nuqtasidan kiyim tugashi kerak bo'lgan joygacha (masalan, tizza yoki to'piq).", 110],
];
Object.assign(T, {
  "Ko'krak aylanasi": ["Kókirek aylanası", "Chest"], "Bel aylanasi": ["Bel aylanası", "Waist"], "Son (bo'ksa) aylanasi": ["San aylanası", "Hips"],
  "Yelka kengligi": ["Iyin keńligi", "Shoulder width"], "Yeng uzunligi": ["Jeń uzınlıǵı", "Sleeve length"], "Kiyim uzunligi": ["Kiyim uzınlıǵı", "Garment length"],
  "Lentani tortmang va bo'sh ham qo'ymang.": ["Lentanı tartpań hám bos ta qoymań.", "Don't pull the tape tight, and don't leave it loose."],
  "oldidan": ["aldınan", "front"], "yon tomondan": ["qaptaldan", "side"], "orqadan": ["artınan", "back"],
});

function gavda(x, y, s, yon) {
  const k = yon ? 0.55 : 1, c = "#D9C8B4";
  const P = pts => pts.map(([a, b]) => `${(x + a * s * (Math.abs(a) > 9 ? k : 1)).toFixed(1)},${(y + b * s).toFixed(1)}`).join(" ");
  return `<g fill="${c}"><ellipse cx="${x}" cy="${y + 20 * s}" rx="${18 * s}" ry="${20 * s}"/>
    <rect x="${x - 7 * s}" y="${y + 38 * s}" width="${14 * s}" height="${14 * s}"/>
    <polygon points="${P([[-46, 52], [46, 52], [34, 120], [28, 140], [44, 185], [-44, 185], [-28, 140], [-34, 120]])}"/>
    <polygon points="${P([[-40, 185], [-4, 185], [-8, 300], [-30, 300]])}"/><polygon points="${P([[40, 185], [4, 185], [8, 300], [30, 300]])}"/>
    ${yon ? "" : `<polygon points="${P([[-46, 54], [-58, 60], [-70, 170], [-58, 172], [-46, 80]])}"/><polygon points="${P([[46, 54], [58, 60], [70, 170], [58, 172], [46, 80]])}"/>`}</g>`;
}
function olchovRasm(k) {
  const L = `stroke="#C8102E" stroke-width="4" stroke-linecap="round"`, s = 0.9, ox = 85, oy = 10;
  const Y = { kokrak: 80, bel: 125, son: 168 }, EN = { kokrak: 44, bel: 32, son: 46 };
  let ch = gavda(ox, oy, s, false), izoh = t("oldidan");
  if (Y[k]) {
    const y = oy + Y[k] * s;
    ch += `<line x1="${ox - EN[k] * s}" y1="${y}" x2="${ox + EN[k] * s}" y2="${y}" ${L} stroke-dasharray="7 3"/>`;
    ch += gavda(215, oy + 28, 0.75, true);
    const yy = oy + 28 + Y[k] * 0.75;
    ch += `<ellipse cx="215" cy="${yy}" rx="22" ry="6" fill="none" ${L}/><text x="215" y="292" text-anchor="middle" class="izoh">${e(t("yon tomondan"))}</text>`;
  } else if (k === "yelka") {
    ch += `<line x1="${ox - 46 * s}" y1="${oy + 53 * s}" x2="${ox + 46 * s}" y2="${oy + 53 * s}" ${L}/>`; izoh = t("orqadan");
  } else if (k === "yeng") {
    ch += `<line x1="${ox + 46 * s}" y1="${oy + 54 * s}" x2="${ox + 70 * s}" y2="${oy + 170 * s}" ${L}/>`;
  } else {
    ch += `<line x1="${ox + 10 * s}" y1="${oy + 50 * s}" x2="${ox + 10 * s}" y2="${oy + 250 * s}" ${L}/>`;
  }
  return `<svg class="olchov-svg" viewBox="0 0 280 300"><text x="${ox}" y="292" text-anchor="middle" class="izoh">${e(izoh)}</text>${ch}</svg>`;
}

/* O'lcham maslahati: bo'y/vazn (taxminiy) + ko'krak, bel, son (aniqroq) */
maslahatVaraq = function (tanlandi) {
  const o = (H.men && H.men.olchamlar) || {};
  const v = varaq(`<main><h3 class="bolim-nom">🤖 ${e(t("O'lchamni maslahat bering"))}</h3>
    <div class="karta"><label>${e(t("Kim uchun?"))}</label>
    <div class="segment" id="jins"><button data-j="ayol" class="tan">${e(t("Ayol"))}</button><button data-j="erkak">${e(t("Erkak"))}</button><button data-j="bola">${e(t("Bola"))}</button></div>
    <div class="panjara"><div><label>${e(t("Bo'y (sm)"))}</label><input id="mB" inputmode="decimal" placeholder="168 / 1.68" value="${e(o.boy || "")}"></div>
    <div id="vQ"><label>${e(t("Vazn (kg)"))}</label><input id="mV" inputmode="decimal" placeholder="59"></div></div>
    <p class="xira" style="margin:8px 0">${e(tc("Bo'y va vazn faqat taxminiy o'lcham beradi. Aniqroq tavsiya uchun aylanalarni ham kiriting:"))}</p>
    <div class="panjara">${OLCHOVLAR.slice(0, 3).map(([k, n, , m]) => `<div><label>${e(t(n))}</label><input data-k="${k}" inputmode="decimal" placeholder="${m}" value="${e(o[k] || "")}"></div>`).join("")}</div>
    <button class="tugma" id="mOl" style="margin-top:12px">${e(t("O'lchamimni aniqlash"))}</button>
    <div id="mNat"></div></div></main>`);
  let jins = "ayol";
  v.querySelectorAll("#jins button").forEach(x => x.onclick = () => {
    jins = x.dataset.j; v.querySelectorAll("#jins button").forEach(y => y.classList.toggle("tan", y === x));
    $("#vQ", v).hidden = jins === "bola"; });
  $("#mOl", v).onclick = () => urin(async () => {
    const d = { jins, boy: $("#mB", v).value, vazn: $("#mV", v).value };
    v.querySelectorAll("[data-k]").forEach(i => d[i.dataset.k] = i.value);
    const r = await api("maslahat", d);
    $("#mNat", v).innerHTML = `<p style="margin:12px 0">🤖 ${e(tc(r.izoh))}</p><div class="chiplar">${r.variantlar.map((x, i) =>
      `<button class="chip ${x.tavsiya ? "tan" : ""}" data-i="${i}">${e(tc(x.nom))}${x.tavsiya ? " ★" : ""}</button>`).join("")}</div>`;
    $("#mNat", v).querySelectorAll(".chip").forEach(c => c.onclick = () => {
      const x = r.variantlar[+c.dataset.i];
      const res = { razmer: x.nom };
      Object.entries(x.olcham).forEach(([k, val]) => { if (val) res[k] = String(val); });
      v.remove(); tanlandi(res);
    });
  });
};

SAHIFALAR.olchamlar = async (el, bolim) => {
  const k = await katOl();
  bolim = bolim || "qollanma";
  let tur = "ayol";
  const o = Object.assign({}, H.men.olchamlar || {});
  const chiz = () => {
    let ich = "";
    if (bolim === "qollanma") {
      ich = `<div class="karta eslatma">📏 ${e(t("Lentani tortmang va bo'sh ham qo'ymang."))} ${e(tc("Yupqa kiyimda, tik turib o'lchang. Hammasi santimetrda."))}</div>
        ${OLCHOVLAR.map(([kk, n, iz, m], i) => `<div class="karta olchov"><div class="olchov-rasm">${olchovRasm(kk)}</div>
          <div><h3>${i + 1}. ${e(t(n))}</h3><p>${e(tc(iz))}</p>
          <label>${e(t(n))} (sm)</label><input data-k="${kk}" inputmode="decimal" placeholder="${m}" value="${e(o[kk] || "")}"></div></div>`).join("")}
        <button class="tugma" id="oSaq">💾 ${e(t("Saqlash"))}</button>
        <button class="tugma tilla" id="msl" style="margin-top:8px">🤖 ${e(t("O'lchamimni aniqlash"))}</button>`;
    } else {
      const jad = tur === "bola"
        ? `<tr><th>${e(t("Bo'y (sm)"))}</th><th>${e(tc("Ko'krak"))}</th><th>${e(tc("Bel"))}</th><th>${e(tc("Son"))}</th></tr>` +
          k.olcham.bola.map(r => `<tr><td><b>${r[0]}</b></td><td>${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td></tr>`).join("")
        : `<tr><th>RU</th><th>INT</th><th>${e(tc("Ko'krak"))}</th><th>${e(tc("Bel"))}</th><th>${e(tc("Son"))}</th></tr>` +
          k.olcham[tur].map(r => `<tr><td><b>${r[0]}</b></td><td>${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td><td>${r[4]}</td></tr>`).join("");
      ich = `<div class="segment" id="jT">${[["ayol", "Ayol"], ["erkak", "Erkak"], ["bola", "Bola"]].map(([a, n]) =>
          `<button data-t="${a}" class="${tur === a ? "tan" : ""}">${e(t(n))}</button>`).join("")}</div>
        <div class="karta"><table class="olch">${jad}</table><p class="xira" style="margin-top:8px">sm · ${e(tc("Ikki o'lcham oralig'ida bo'lsangiz — kattasini tanlang, usta toraytiradi."))}</p></div>
        <button class="tugma tilla" id="msl">🤖 ${e(t("O'lchamimni aniqlash"))}</button>`;
    }
    el.innerHTML = ichkiSarlavha("📐 " + t("O'lchamlar")) + `<main>
      <div class="segment" id="bT"><button data-b="qollanma" class="${bolim === "qollanma" ? "tan" : ""}">📏 ${e(t("Qo'llanma"))}</button>
      <button data-b="jadval" class="${bolim === "jadval" ? "tan" : ""}">📊 ${e(t("Jadval"))}</button></div>${ich}</main>`;
    el.querySelectorAll("#bT button").forEach(b => b.onclick = () => { bolim = b.dataset.b; chiz(); });
    el.querySelectorAll("#jT button").forEach(b => b.onclick = () => { tur = b.dataset.t; chiz(); });
    el.querySelectorAll("[data-k]").forEach(i => i.oninput = () => { o[i.dataset.k] = i.value.trim(); });
    const saq = $("#oSaq");
    if (saq) saq.onclick = () => urin(async () => {
      for (const [kk, n] of OLCHOVLAR) { const v = (o[kk] || "").replace(",", ".");
        if (v && !/^\d{2,3}(\.\d)?$/.test(v)) throw new Error(t(n) + ": " + tc("faqat raqam, santimetrda (masalan: 92)")); }
      H.men = Object.assign(H.men, await api("profil", { olchamlar: o })); bildir("✅ " + t("Saqlandi")); });
    $("#msl").onclick = () => maslahatVaraq(r => urin(async () => {
      H.men = Object.assign(H.men, await api("profil", { olchamlar: Object.assign({}, o, r) })); bildir("✅ " + t("Saqlandi") + ": " + tc(r.razmer)); }));
  };
  chiz();
};

/* ======================= Matolar (rasm bilan) ======================= */
SAHIFALAR.matolar = async (el) => {
  const k = await katOl();
  el.innerHTML = ichkiSarlavha("🧵 " + t("Matolar")) + `<main>${k.matolar.map(m => `<details class="mato"><summary>
    <span class="mato-r" style="background-image:url('/${e(m.rasm)}')"></span><span><b>${e(tc(m.nom))}</b><small>${e(tc(m.mavsum || ""))}</small></span></summary><div>
    <img class="mato-katta" src="/${e(m.rasm)}" alt="${e(m.nom)}" loading="lazy"><p class="xira" style="font-size:12px">${e(tc("Rasm — naqsh namunasi (illustratsiya); aniq rang va sifatni usta ko'rsatadi."))}</p>
    <dl class="maydonlar"><dt>${e(t("Tarkibi"))}</dt><dd>${e(tc(m.tarkib))}</dd><dt>${e(tc("Qalinligi"))}</dt><dd>${e(tc(m.qalinlik || ""))}</dd>
    <dt>${e(tc("Fasli"))}</dt><dd>${e(tc(m.mavsum || ""))}</dd><dt>🎨</dt><dd>${e(tc(m.ranglar || ""))}</dd></dl>
    <p style="margin:6px 0">${e(tc(m.xususiyat))}</p>
    <p>✂️ <b>${e(t("Mos kiyimlar"))}:</b> ${e(tc(m.mos))}</p><p>🧼 <b>${e(t("Parvarish"))}:</b> ${e(tc(m.parvarish))}</p>
    <button class="tugma kichik" style="margin-top:10px" data-m="${e(m.kod)}">✂️ ${e(t("Shu matodan buyurtma"))}</button></div></details>`).join("")}</main>`;
  el.querySelectorAll("[data-m]").forEach(b => b.onclick = () =>
    och("buyurtma", { karta: { tur: null, maydonlar: { mato: b.dataset.m, material: b.dataset.m }, izoh: "" } }, true));
};

/* ======================= Akademiya (9 yo'nalish) ======================= */
const AK_RASM = { tikuvchilik: ["ko'ylak", "yubka"], milliy: ["milliy", "nimcha", "chopon", "chapan"], kashta: ["kashta", "so'zana"],
  zardozlik: ["zardo'z", "zar"], korpacha: ["ko'rpacha", "yostiq"], doppi: ["do'ppi"], quroq: ["quroq"], toquv: ["adras", "atlas"], bezash: ["naqsh", "abrband"] };

SAHIFALAR.akademiya = async (el, kod) => {
  H.kesh.kat = null;
  const k = await katOl();
  const adm = H.men.admin;
  const ochLink = u => tg && tg.openLink ? tg.openLink(u) : window.open(u);
  if (!kod) {
    el.innerHTML = ichkiSarlavha("🎓 " + t("Akademiya")) + `<main><p class="xira" style="margin-bottom:10px">${e(tc("Faqat mato va tikuvchilikka oid hunarlar: darslar boshlang'ichdan murakkabgacha."))}</p>
      ${k.yonalishlar.map(y => `<div class="karta ak-yon ${y.yashirin ? "yashirin" : ""}" data-h="${e(y.kod)}">
      <div class="qator ora"><b>${e(tc(y.nom))}${y.yashirin ? " · 🙈" : ""}</b><span class="xira">${y.darslar.length} ▸</span></div>
      <p class="xira">${e(tc(y.tanishtiruv))}</p></div>`).join("")}
      ${adm ? `<button class="tugma oq" id="akQ">➕ ${e(tc("Yangi yo'nalish"))}</button>` : ""}</main>`;
    el.querySelectorAll("[data-h]").forEach(x => x.onclick = () => och("akademiya", x.dataset.h, true));
    const q = $("#akQ");
    if (q) q.onclick = () => { const v = varaq(`<main><h3 class="bolim-nom">➕ ${e(tc("Yangi yo'nalish"))}</h3><div class="karta">
        ${[["nom", "Nomi"], ["tavsif", "Tavsif"], ["buyumlar", "Nimalar tayyorlanadi"], ["asboblar", "Asboblar va materiallar"]].map(([a, n]) => `<label>${e(t(n))}</label><input data-a="${a}">`).join("")}
        <p class="xira">${e(tc("Faqat mato va tikuvchilikka oid hunar qo'shing."))}</p>
        <button class="tugma" id="akY" style="margin-top:10px">${e(t("Qo'shish"))}</button></div></main>`);
      $("#akY", v).onclick = () => urin(async () => { const d = { amal: "ak_qosh" }; v.querySelectorAll("[data-a]").forEach(i => d[i.dataset.a] = i.value);
        await api("admin/amal", d); v.remove(); och("akademiya"); }); };
    return;
  }
  const y = k.yonalishlar.find(x => x.kod === kod);
  if (!y) throw new Error(t("Topilmadi"));
  const dz = await dizaynlarOl().catch(() => []);
  const sozlar = AK_RASM[kod] || [y.nom.toLowerCase()];
  const rasmlar = dz.filter(d => sozlar.some(s => (d.nom + " " + d.tavsif + " " + (d.kategoriya || "")).toLowerCase().includes(s))).slice(0, 8);
  const darajalar = k.darajalar.map(d => [d, y.darslar.filter(x => (x.daraja || k.darajalar[0]) === d), y.videolar.filter(v => v.daraja === d)]);
  el.innerHTML = ichkiSarlavha("🎓 " + tc(y.nom)) + `<main>
    <div class="karta"><p>${e(tc(y.tanishtiruv))}</p>
      <p style="margin-top:8px">🧵 <b>${e(t("Nimalar tayyorlanadi"))}:</b> ${e(tc(y.buyumlar))}</p>
      <p style="margin-top:6px">🧰 <b>${e(t("Asboblar va materiallar"))}:</b> ${e(tc(y.asboblar))}</p></div>
    ${rasmlar.length ? `<div class="siljish">${rasmlar.map(d => `<div class="tovar" style="width:120px;flex:none" data-id="${e(d.id)}"><div class="r" style="background-image:url('${d.rasm}')"></div><div class="i"><b>${e(tc(d.nom))}</b></div></div>`).join("")}</div>` : ""}
    <div class="bolim-nom">▶️ ${e(t("Darslar"))}</div>
    ${darajalar.map(([d, ds, vs]) => `<div class="karta"><h3>📶 ${e(tc(d))}</h3>
      ${ds.map(x => `<div class="dars"><b>▶️ ${e(x.nom)}</b>${x.tavsif ? `<p class="xira">${e(x.tavsif)}</p>` : ""}<div class="qator wrap" style="margin-top:6px">
        ${x.havola ? `<button class="tugma kichik" data-l="${e(x.havola)}">${e(t("Ochish"))}</button>` : ""}
        ${x.video ? `<button class="tugma kichik" data-v="${x.id}">📲 ${e(t("Telegramga yuborish"))}</button>` : ""}</div></div>`).join("")}
      ${vs.map(v => `<button class="tugma oq kichik" style="margin-top:6px" data-l="${e(v.url)}">YouTube: ${e(tc(v.nom))}</button>`).join("")}</div>`).join("")}
    ${y.videolar.filter(v => v.tur === "shorts").map(v => `<button class="tugma oq" data-l="${e(v.url)}">📱 YouTube Shorts — ${e(tc(y.nom))}</button>`).join("")}
    ${y.ustalar.length ? `<div class="bolim-nom">🪡 ${e(t("Shu yo'nalishdagi hunarmandlar"))}</div>${y.ustalar.map(u => `<div class="karta qator ora" data-u="${e(u.id)}" style="cursor:pointer"><b>🪡 ${e(u.ism)}</b><span class="xira">${e(u.hudud)} ▸</span></div>`).join("")}` : ""}
    ${adm ? `<div class="karta"><h3>🛠 Admin</h3><div class="qator wrap">
      <button class="tugma kichik" id="akV">➕ ${e(tc("Video dars"))}</button><button class="tugma oq kichik" id="akN">✏️ ${e(tc("Nomini o'zgartirish"))}</button>
      <button class="tugma oq kichik" id="akH">${y.yashirin ? "👁 " + e(tc("Ko'rsatish")) : "🙈 " + e(tc("Vaqtincha yashirish"))}</button></div></div>` : ""}</main>`;
  el.querySelectorAll("[data-l]").forEach(b => b.onclick = () => ochLink(b.dataset.l));
  el.querySelectorAll("[data-v]").forEach(b => b.onclick = () => urin(async () => { await api("dars_video", { id: +b.dataset.v }); bildir("✅ " + t("Telegramga yubordik")); }));
  el.querySelectorAll("[data-u]").forEach(b => b.onclick = () => och("usta_profil", b.dataset.u, true));
  el.querySelectorAll(".siljish .tovar").forEach(x => x.onclick = () => dizaynVaraq(dz.find(d => d.id === x.dataset.id)));
  if (adm) {
    $("#akH").onclick = () => urin(async () => { await api("admin/amal", { amal: "ak_yashir", id: kod }); och("akademiya", kod); });
    $("#akN").onclick = () => { const v = varaq(`<main><div class="karta"><label>${e(tc("Yangi nom"))}</label><input id="akNi" value="${e(y.nom)}">
        <button class="tugma" id="akNy" style="margin-top:10px">${e(t("Saqlash"))}</button></div></main>`);
      $("#akNy", v).onclick = () => urin(async () => { await api("admin/amal", { amal: "ak_nom", id: kod, nom: $("#akNi", v).value }); v.remove(); och("akademiya", kod); }); };
    $("#akV").onclick = () => { const v = varaq(`<main><div class="karta"><label>${e(t("Nomi"))}</label><input id="dvN">
        <label>${e(t("Tavsif"))}</label><input id="dvT"><label>📶</label><select id="dvD">${k.darajalar.map(d => `<option>${e(d)}</option>`).join("")}</select>
        <label>YouTube / https://...</label><input id="dvH" placeholder="https://youtube.com/...">
        <button class="tugma" id="dvY" style="margin-top:10px">${e(t("Qo'shish"))}</button></div></main>`);
      $("#dvY", v).onclick = () => urin(async () => { await api("admin/qosh", { tur: "dars", hunar: kod, nom: $("#dvN", v).value, tavsif: $("#dvT", v).value, daraja: $("#dvD", v).value, havola: $("#dvH", v).value });
        v.remove(); och("akademiya", kod); }); };
  }
};

/* ======================= Hunarmandlar va profil ======================= */
function ustaNomi(u) { return u.ustaxona && u.ustaxona !== "-" ? u.ustaxona : u.ism; }

SAHIFALAR.ustalar = async (el) => {
  const r = await api("ustalar");
  H.kesh.ustalar = r.ustalar;
  el.innerHTML = ichkiSarlavha("🪡 " + t("Hunarmandlar")) + `<main>${r.ustalar.map(u => `<div class="karta usta-k" data-u="${e(u.id)}">
    <div class="qator ora"><div><b>🪡 ${e(ustaNomi(u))}</b>${u.shahar ? ` · <span class="xira">${e(u.shahar)}</span>` : ""}
    <div class="xira">${u.yonalish && u.yonalish !== "-" ? e(u.yonalish) + " · " : ""}<span class="yulduz">${u.baholar ? "★ " + u.reyting : "☆"}</span> · ✅ ${u.bajarilgan}${u.pauza ? " · ⏸" : ""}</div></div><span>▸</span></div>
    ${u.portfolio.length ? `<div class="portf">${u.portfolio.slice(0, 4).map(x => `<img src="${x}">`).join("")}</div>` : ""}</div>`).join("")
    || `<div class="bosh-holat"><span>🪡</span>${e(t("Topilmadi"))}</div>`}</main>`;
  el.querySelectorAll("[data-u]").forEach(x => x.onclick = () => och("usta_profil", x.dataset.u, true));
};

SAHIFALAR.usta_profil = async (el, id) => {
  const r = await api("ustalar");
  const u = r.ustalar.find(x => x.id === String(id));
  if (!u) throw new Error(t("Topilmadi"));
  const q = (ic, n, v) => v && v !== "-" ? `<dt>${ic}</dt><dd><b>${e(tc(n))}:</b> ${e(v)}</dd>` : "";
  el.innerHTML = ichkiSarlavha("🪡 " + ustaNomi(u)) + `<main>
    <div class="karta"><h3>${e(ustaNomi(u))}</h3>${u.ustaxona && u.ustaxona !== "-" ? `<p class="xira">👤 ${e(u.ism)}</p>` : ""}
      <p><span class="yulduz">${u.baholar ? "★".repeat(Math.round(u.reyting)) + " " + u.reyting + " (" + u.baholar + ")" : "☆"}</span> · ✅ ${u.bajarilgan} ${e(tc("ta bajarilgan ish"))}${u.pauza ? " · ⏸ " + e(tc("dam olishda")) : ""}</p>
      <dl class="maydonlar">${q("📍", "Hudud", u.shahar)}${q("🧭", "Yo'nalish", u.yonalish)}${q("🧵", "Buyurtma turlari", u.ixtisos)}
      ${q("⏳", "Tajriba", u.tajriba ? u.tajriba + " " + tc("yil") : "")}${q("🗓", "Taxminiy muddat", u.muddat)}${q("🤝", "Narx kelishuvi", u.narx_shart)}</dl>
      <div class="qator wrap" style="margin-top:12px"><button class="tugma kichik" id="upB">✂️ ${e(t("Shu ustaga buyurtma"))}</button>
      <button class="tugma oq kichik" id="upS">✉️ ${e(t("Savol yozish"))}</button></div></div>
    ${u.portfolio.length ? `<div class="bolim-nom">🖼 ${e(t("Portfolio"))}</div><div class="portf katta">${u.portfolio.map(x => `<img src="${x}" data-k="${x}">`).join("")}</div>` : ""}
    <div class="bolim-nom">💬 ${e(t("Sharhlar"))} (${u.sharhlar.length})</div>
    ${u.sharhlar.map(s => `<div class="karta"><span class="yulduz">${"★".repeat(s.baho)}</span> <span class="xira">${e(s.sana)} · ${e(s.mijoz)}${s.kiyim ? " · " + e(tc(s.kiyim)) : ""}</span>
      ${s.matn ? `<p>«${e(s.matn)}»</p>` : ""}</div>`).join("") || `<p class="xira">—</p>`}
    <p class="xira" style="font-size:12px">${e(t("Sharhlar faqat yakunlangan buyurtmalardan."))}</p></main>`;
  $("#upB").onclick = () => och("buyurtma", { usta: u.id }, true);
  $("#upS").onclick = () => { const v = varaq(`<main><h3 class="bolim-nom">✉️ ${e(ustaNomi(u))}</h3><textarea id="usM"></textarea>
      <p class="xira">${e(tc("Javob Telegram bot orqali keladi. Telefon raqamingiz ko'rsatilmaydi."))}</p>
      <button class="tugma" id="usY" style="margin-top:10px">${e(t("Yuborish"))}</button></main>`);
    $("#usY", v).onclick = () => urin(async () => { await api("usta_xabar", { usta: u.id, matn: $("#usM", v).value }); v.remove(); bildir("✅ " + t("Telegramga yubordik")); }); };
  el.querySelectorAll(".portf img").forEach(i => i.onclick = () => varaq(`<img src="${i.dataset.k}" style="width:100%">`));
};

/* Hunarmand paneliga «Profilni tahrirlash» */
(function () {
  const asl = SAHIFALAR.usta;
  SAHIFALAR.usta = async (el, p) => {
    await asl(el, p);
    const m = el.querySelector("main"); if (!m) return;
    const b = document.createElement("button");
    b.className = "tugma oq"; b.style.marginTop = "12px"; b.textContent = "✏️ " + t("Profilni tahrirlash");
    m.insertBefore(b, m.children[1] || null);
    b.onclick = () => urin(async () => {
      const r = await api("ustalar");
      const u = r.ustalar.find(x => x.id === String(H.men.uid)) || {};
      const f = [["ism", "Ism"], ["ustaxona", "Ustaxona nomi"], ["shahar", "Shahar"], ["yonalish", "Yo'nalish"], ["ixtisos", "Nima tikasiz?"],
        ["tajriba", "Tajriba (yil)"], ["muddat", "Odatdagi tikish muddati"], ["narx_shart", "Narx kelishuv shartlari"]];
      const v = varaq(`<main><h3 class="bolim-nom">✏️ ${e(t("Profilni tahrirlash"))}</h3><div class="karta">
        ${f.map(([k, n]) => `<label>${e(tc(n))}</label><input data-u="${k}" value="${e(u[k] && u[k] !== "-" ? u[k] : "")}">`).join("")}
        <button class="tugma" id="upY" style="margin-top:12px">💾 ${e(t("Saqlash"))}</button></div></main>`);
      $("#upY", v).onclick = () => urin(async () => { const d = {}; v.querySelectorAll("[data-u]").forEach(i => d[i.dataset.u] = i.value);
        await api("usta/profil", d); v.remove(); bildir("✅ " + t("Saqlandi")); });
    });
  };
})();
