// 場所の中を歩く主人公の検査（v143）。架空の問題だけを使う。名所7か所を開き、立ち寄る所が画面に見えているか、10分ぶん動かして、絵の番号、歩く範囲、住人を突き抜けないか、足が止まらないかを調べる。ギルドでは用のある所へ着くかを見る。
// 使い方: node tools/consistency/walk.js   （Playwright が必要。通信はすべて止める。約20秒。SHOT=フォルダ を付けると画面の絵も残す）
const {chromium} = require("playwright"), http = require("http"), fs = require("fs"), path = require("path");
const ROOT = path.resolve(process.env.APP_DIR || path.join(__dirname, "../..")), SHOT = process.env.SHOT, MIME = {html: "text/html", js: "text/javascript", webp: "image/webp", png: "image/png", mp3: "audio/mpeg", woff2: "font/woff2"};
const qs = Array.from({length: 60}, (_, i) => ({id: "t" + i, type: "mc", difficulty: 1 + (i % 3), category: ["分野" + (i % 8)], genre: "架空の科目A", author: "ai", explanation: "説明" + i, updatedAt: 1000 + i, question: `架空の問題${i}はどれですか`, choices: ["あ" + i, "い" + i, "う" + i, "え" + i], answer: 0}));
let ng = 0; const eq = (what, a, b) => { const x = JSON.stringify(a), y = JSON.stringify(b); if (x !== y) { ng++; console.log(`NG ${what}: ${x}（正しくは ${y}）`); } };
(async () => {
  const sv = http.createServer((q, s) => fs.readFile(path.join(ROOT, path.normalize(decodeURIComponent(q.url.split("?")[0]))), (e, d) => { s.writeHead(e ? 404 : 200, {"content-type": MIME[q.url.split("?")[0].split(".").pop()] || "application/octet-stream"}); s.end(e ? "" : d); }));
  await new Promise((r) => sv.listen(0, "127.0.0.1", r));
  const b = await chromium.launch(), open = async (reduce, w = 390, h = 740) => {
    const c = await b.newContext({viewport: {width: w, height: h}, locale: "ja-JP", timezoneId: "Asia/Tokyo", reducedMotion: reduce ? "reduce" : "no-preference", serviceWorkers: "block"}); await c.route(/^https:/, (r) => r.abort());
    await c.addInitScript((s) => { for (const k in s) if (localStorage.getItem(k) === null) localStorage.setItem(k, typeof s[k] === "string" ? s[k] : JSON.stringify(s[k])); }, {dq_userq_v1: qs, dq_genres_v1: ["架空の科目A"], dq_curgenre_v1: "架空の科目A", dq_users_v1: [{id: "u1", name: "検査用", pin: "", leader: true}], dq_curuser_v1: "u1", dq_settings_v1: {dailyGoal: 10}});
    const p = await c.newPage(); p.on("pageerror", (e) => { ng++; console.log("NG エラー: " + e.message); });
    await p.goto(`http://127.0.0.1:${sv.address().port}/index.html`); await p.waitForFunction(() => document.querySelector("#main").children.length > 0); await p.evaluate(() => { const e = document.getElementById("boot"); if (e) e.remove(); coinsOf(currentUser).p.seedaaaa = {t: Date.now() - 20 * 864e5, c: 0, w: 1000, a: "clock"}; }); return p;
  };
  const OPEN = {fountain: () => openSpot("fountain"), wheel: () => openSpot("wheel"), light: () => openSpot("light"), clock: () => openClock(), bridge: () => openBridge(), castle: () => openCastle(), library: () => openLibrary(), shop: () => openShop(), arcade: () => openArcade(true)};
  // 計算だけで10分ぶん動かす
  const sim = async () => {
    const p = await open(), r = await p.evaluate(() => Object.keys(HD_WALK).map((id) => {
      const D = hdScene(id), h = D.hero, N = D.npc, me = HD_POS[id].me, bad = new Set(); D.show(true); D.show(false); let work = new Set(), talk = 0, off = 0, stop = 0, trips = 0, was = false, px = h.x, py = h.y, jump = 0, seen = new Set();
      for (let i = 0; i < 600 * 30; i++) { h.tick(1 / 30); const near = h.by((me[0] - .235) * 780, (me[1] - .02) * 910, 20, 240); if (N) { N.tick(1 / 30, near); off = near === N.talking ? 0 : off + 1; if (off > 45) bad.add("住人がこちらを向かない、または仕事に戻らない"); if (N.talking) talk++; else work.add(N.frame); if (!(N.frame >= 0 && N.frame < 12)) bad.add("住人の絵 " + N.frame); } const f = h.frame(); seen.add(f); if (!(f >= 0 && f < 88)) bad.add("絵の番号 " + f);
        const X = h.x / 780, Y = h.y / 910; if (!(X > .1 && X < .9 && Y > .6 && Y < 1.07)) bad.add("範囲 " + X.toFixed(2) + "," + Y.toFixed(2)); if (N && Math.hypot(h.x - me[0] * 780, (h.y - me[1] * 910) / .45) < 60) bad.add("住人に重なる " + X.toFixed(2) + "," + Y.toFixed(2));
        jump = Math.max(jump, Math.hypot(h.x - px, h.y - py)); px = h.x; py = h.y; if (h.moving && !was) trips++; was = h.moving; stop = h.moving ? 0 : stop + 1; if (stop > 12 * 30) bad.add("12秒より長く立ったまま"); }
      if (jump > 12) bad.add("瞬間移動 " + jump); if (N && ![...NPC_ACT[id]].every((a) => work.has(a[0]))) bad.add("出ない仕事の絵"); if (N && (talk < 600 || talk > 600 * 30 * .7)) bad.add("話す長さ " + Math.round(talk / 30) + "秒"); if (trips < 40) bad.add("歩いた回数 " + trips); return [id, [...bad], seen.size]; }));
    r.forEach(([id, bad]) => eq(id, bad, [])); console.log("使った絵の数: " + r.map((x) => x[0] + " " + x[2]).join("、")); await p.context().close();
  };
  // 本物の画面で、立ち寄る所が見えるか（横0〜幅、せりふの帯と、ボタンの面に足もとが隠れないか）
  const see = (w, h) => async () => {
    for (const id of Object.keys(OPEN)) { const p = await open(false, w, h); await p.evaluate(`(${OPEN[id]})()`); await p.waitForSelector(".hdw.ok.on", {timeout: 6000}); await p.waitForTimeout(SHOT ? 3600 : 300);
      const r = await p.evaluate((id) => { const c = document.querySelector(".hdw canvas").getBoundingClientRect(), q = document.querySelector(".rsl,#shop .sp").getBoundingClientRect(), s = document.querySelector(".hdw").getBoundingClientRect(), me = HD_POS[id].me; return HD_WALK[id].concat([id === "shop" ? [.33, .765] : [me[0] - .235, me[1] - .02]]).filter(([x, y]) => { const X = c.left + x * c.width, Y = c.top + y * c.height; return X < s.left + 24 || X > s.right - 24 || Y > q.top + 4; }).map((a) => a.map((v) => typeof v === "number" ? +v.toFixed(3) : v)).concat([]).map((a) => [...a, Math.round(c.left + a[0] * c.width), Math.round(c.top + a[1] * c.height - q.top)]); }, id);
      eq(`${id} ${w}×${h} で見えない所`, r, []); if (SHOT) await p.screenshot({path: path.join(SHOT, id + w + ".png")}); await p.context().close(); }
  };
  const still = async () => { const p = await open(true); await p.evaluate(() => openSpot("fountain")); await p.waitForSelector(".hdw.ok.on"); const g = () => p.evaluate(() => document.querySelector(".hdw canvas").toDataURL().length); await p.waitForTimeout(300); const a = await g(); await p.waitForTimeout(500); eq("動きを減らす設定では動かない", await g(), a); await p.context().close(); };
  const guild = async () => {
    const p = await open(); await p.evaluate(() => { const f = gdScene; gdScene = (...a) => (window.__K = f(...a)); openGuild(); }); await p.waitForSelector("#gd [data-g=smith]"); const at = () => p.evaluate(() => [Math.round(__K.walk.x), Math.round(__K.walk.y), __K.walk.moving, __K.V.arm]), shot = async (n) => { if (SHOT) await p.screenshot({path: path.join(SHOT, "guild_" + n + ".png")}); };
    await p.waitForTimeout(3300); eq("受付へ", await at(), [372, 988, false, false]); await shot("hall");
    for (const [g, want] of [["smith", [290, 1002, false, false]], ["herb", [612, 1002, false, false]], ["gear", [372, 1046, false, true]]]) { await p.click(`#gd [data-g=${g}]`); await p.waitForTimeout(2600); eq(g, await at(), want); await shot(g); if (g !== "gear") eq(g + "の人が手を止める", await p.evaluate(() => __K.npc.map((n) => n.talking)), g === "smith" ? [false, true, false] : [false, false, true]); await p.click("#gd .bk0"); await p.waitForTimeout(200); }
    eq("広間に戻ると剣をしまう", (await at())[3], false); await p.click("#gd .bk0"); await p.waitForTimeout(300); eq("出る", await p.$("#gd"), null); await p.context().close();
  };
  await Promise.all([sim(), see(390, 740)(), see(1280, 800)(), still(), guild()]);
  await b.close(); sv.close(); console.log(ng ? `食い違い ${ng}件` : "歩く主人公の検査: すべて合っています"); process.exit(ng ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
