// 四時で止まった時計の検査（v148）。架空の問題と記録だけを使い、会う順、次に行く理由、前から使っている人、月替わり、途中で閉じたとき、持ち主が先に分かった人、終章のあと、第五章で返す場面を調べる
// 使い方: node tools/consistency/watch.js   （Playwright が必要。通信はすべて止める。約20秒）。SHOT=フォルダ を付けると場面の絵も残す
const {chromium} = require("playwright"), http = require("http"), fs = require("fs"), path = require("path");
const ROOT = path.resolve(process.env.APP_DIR || path.join(__dirname, "../..")), SHOT = process.env.SHOT, MIME = {html: "text/html", js: "text/javascript", webp: "image/webp", png: "image/png", mp3: "audio/mpeg", woff2: "font/woff2"};
const qs = Array.from({length: 60}, (_, i) => ({id: "t" + i, type: "mc", difficulty: 1 + (i % 3), category: ["分野" + (i % 4)], genre: "架空の科目A", author: "ai", explanation: "説明" + i, updatedAt: 1000 + i, question: `架空の問題${i}はどれですか`, choices: ["あ" + i, "い" + i, "う" + i, "え" + i], answer: 0}));
let ng = 0; const eq = (what, a, b) => { const x = JSON.stringify(a), y = JSON.stringify(b); if (x !== y) { ng++; console.log(`NG ${what}: ${x}（正しくは ${y}）`); } };
(async () => {
  const sv = http.createServer((q, s) => fs.readFile(path.join(ROOT, path.normalize(decodeURIComponent(q.url.split("?")[0]))), (e, d) => { s.writeHead(e ? 404 : 200, {"content-type": MIME[q.url.split("?")[0].split(".").pop()] || "application/octet-stream"}); s.end(e ? "" : d); }));
  await new Promise((r) => sv.listen(0, "127.0.0.1", r));
  const url = `http://127.0.0.1:${sv.address().port}/index.html`, b = await chromium.launch({args: ["--autoplay-policy=no-user-gesture-required"]}), J = (d, h = 9) => `${d}T${String(h).padStart(2, "0")}:00:00+09:00`;
  const D = (m, a) => a.map((d) => 20300000 + m * 100 + d), city = (days) => Object.fromEntries(days.map((d) => [d, {b: "", ok: 1, l: 1}]));
  const open = async (day, o = {}) => {
    const c = await b.newContext({viewport: {width: o.w || 390, height: o.h || 844}, locale: "ja-JP", timezoneId: "Asia/Tokyo", reducedMotion: o.move ? "no-preference" : "reduce", serviceWorkers: "block"}); await c.route(/^https:/, (r) => r.abort()); if (o.block) await c.route(o.block, (r) => r.abort());
    await c.addInitScript((s) => { for (const k in s) if (localStorage.getItem(k) === null) localStorage.setItem(k, typeof s[k] === "string" ? s[k] : JSON.stringify(s[k])); }, Object.assign({dq_userq_v1: qs, dq_genres_v1: ["架空の科目A"], dq_curgenre_v1: "架空の科目A", dq_users_v1: [{id: "u1", name: "検査用", pin: "", leader: true}], dq_curuser_v1: "u1", dq_coinbyu_v1: {u1: {d: {}, g: {}, p: Object.fromEntries(["sv0", "svd1", "svd2"].map((a, i) => ["aaaaaaa" + i, {t: 1 + i, c: 0, w: 0, a}]))}}}, o.store));
    const p = await c.newPage(); p.setDefaultTimeout(9000); p.says = []; p.on("pageerror", (e) => { ng++; console.log("NG エラー: " + e.message); }); p.on("dialog", (d) => { p.says.push(d.message()); d.accept(); });
    await p.clock.setSystemTime(new Date(J(day))); await p.goto(url); await p.waitForFunction(() => document.querySelector("#main").children.length > 0 && !document.getElementById("boot")); return p;
  };
  const build = (p, days) => p.evaluate((days) => { const gl = cityByU[currentUser] || (cityByU[currentUser] = {}); days.forEach((d, j) => { let s = ""; for (let i = 0; i < 12; i++) s += qMark("t" + ((d * 7 + i) % 60)) + String.fromCharCode(97 + i % 3); gl[d] = {b: s, ok: 1, l: 1}; }); saveCity(); render("home"); }, days);
  const at = async (p, day, h) => { await p.clock.setSystemTime(new Date(J(day, h))); await p.evaluate(() => render("home")); };
  const shot = async (p, n) => { if (SHOT) await p.screenshot({path: path.join(SHOT, n + ".png")}); };
  const shown = async (p, want = true) => { if (want) { await p.waitForSelector("#find"); return true; } await p.waitForTimeout(1600); return !!(await p.$("#find")); };
  const known = (p) => p.evaluate(() => FOG_ORDER.filter(knownArt)), label = (p) => p.evaluate(() => { const f = findNext(); return f && f.art; });
  const end = async (p) => { await p.keyboard.press("Escape"); await p.waitForSelector("#find .fin .b"); const t = await p.evaluate(() => document.querySelector("#find .fin").innerText); await p.click("#find .fin .b"); await p.waitForTimeout(50); return t; };
  const seed = (p, a, t0 = 1) => p.evaluate(([a, t0]) => { a.forEach((k, i) => gdPut(k, 0, 0, t0 + i)); render("home"); }, [a, t0]);
  const home = (p) => p.evaluate(() => { clearTimeout(_stTm); const r = document.querySelector(".road .rw"), m = document.querySelector(".road .rm"); return [r && r.querySelector("strong").textContent, [...document.querySelectorAll(".road .why")].map((e) => e.innerText).join("|"), m && m.querySelector("strong").textContent]; });
  const line = (p) => p.evaluate(() => document.querySelector("#find .cap").textContent);
  const visit = async (p) => { await p.click(".road .rw"); await p.waitForSelector("#find .cap p"); const L = []; for (let i = 0; i < 9 && !(await p.$("#find .fin h2")); i++) { L.push(await line(p)); await p.waitForTimeout(480); await p.keyboard.press("Enter"); await p.waitForTimeout(30); } L.push(await p.evaluate(() => document.querySelector("#find .fin").innerText)); return L; };
  const back = async (p) => { await p.click("#find .fin .b:last-child"); await p.waitForTimeout(40); };
  const ST = ["sv0", "svd1", "svd2", "svd3", "svd4", "svd5", "svd6", "svd7", "sv2", "sv3"], FD = ["fd0", "fd1", "fd9", "fdgd", "fd2", "fd3", "fd4", "fd5", "fd6", "fd7", "fd8"], SEC = /死ん|死ぬ|亡くな|消え|ドルカ|晦/;

  /* 初めて使う人: 見つけた場面から続けて時計の話へ。途中で閉じると印は付かない */
  const fresh = async () => {
    const p = await open("2030-01-01"); eq("最初の理由", /泉の底で光るものを/.test((await home(p))[1]), true); await build(p, D(1, [1])); await shown(p); await p.keyboard.press("Escape"); await p.waitForSelector("#find .fin .q"); await p.click("#find .fin .q"); await p.waitForFunction(() => /泉の底で、何か/.test(document.querySelector("#find .cap")?.textContent || "")); await shot(p, "w1a");
    eq("途中では会っていない", await p.evaluate(() => wqMet(1)), 0); await p.reload(); const h = await home(p); eq("会いに行ける", [/噴水/.test(h[0]), /泉の底/.test(h[1])], [true, true]); const L = await visit(p); eq("噴水のせりふ", [/懐中時計だね/.test(L.join()), /直せる人をさがす/.test(L[L.length - 1]), /時計塔|時計師/.test(L[L.length - 1])], [true, true, false]); await shot(p, "w1z"); await back(p);
    eq("次は時計塔", [(await home(p))[0], /時計の話の続きは、まだ建っていない所（あと2日で達成）/.test((await home(p))[1]), /時計塔|時計師/.test((await home(p)).join())], [null, true, false]); await shot(p, "home1"); eq("同期先へ渡る印", await p.evaluate(() => Object.values((coinByU[currentUser] || {p: {}}).p).filter((x) => x.a === "wr1").map((x) => [x.c, x.w])), [[0, 0]]); await p.context().close();
  };
  /* 前から使っている人: 噴水から順に9か所。会うたびに次の理由が出て、最後は持ち主を待つ */
  const old = async () => {
    const p = await open("2030-01-26", {store: {dq_citybyu_v1: {u1: city(D(1, Array.from({length: 25}, (_, i) => i + 1)))}}}); await seed(p, FD.concat(ST, ["svm203001"])); const all = [];
    for (let i = 0; i < 9; i++) { const h = await home(p), want = await p.evaluate(() => [wqPlace(wqNext()).name, WQ[wqNext()].why]); eq("行き先" + i, [h[0].includes(want[0]), h[1].includes(want[1])], [true, true]); const L = await visit(p); all.push(...L); await shot(p, "s" + i); await back(p); }
    eq("早すぎる言葉", SEC.test(all.join()), false); const h = await home(p); eq("持ち主を待つ", [h[0], /月のない夜に、時計を持ち主に返す/.test(h[1]), /25日/.test(h[1])], [null, true, false]); await shot(p, "home9");
    await p.evaluate(() => { const d = [...document.querySelectorAll("details,.fold")].length; const b = el("div"); storyBox(b); b.id = "sb"; document.body.appendChild(b); }); eq("記録に9つ", await p.evaluate(() => [...document.querySelectorAll("#sb .strow")].filter((e) => /止まった時計/.test(e.textContent)).length), 9);
    await p.evaluate(() => { [...document.querySelectorAll("#sb .strow")].pop().querySelector("button").click(); document.getElementById("sb").remove(); }); await p.waitForSelector("#find"); await p.keyboard.press("Escape"); eq("見返しは次の理由を出さない", await p.evaluate(() => /次に行く理由/.test(document.querySelector("#find .fin").innerText)), false); await back(p); await p.evaluate(() => { render("home"); });
    await seed(p, ["sv4"], 50); eq("正体が見えたあとの案内", /毎月25日から月末まで、ギルドの依頼板/.test((await home(p))[1]), true);
    /* 第五章 */
    const five = () => p.evaluate(async () => { clearTimeout(_stTm); openStory({k: "moon", a: "moon", base: 20300100, t: 1}, true); }); await five(); await p.waitForSelector("#story"); const T = []; for (let i = 0; i < 40 && !T.join().includes("また、ふえた"); i++) { T.push(await p.evaluate(() => document.querySelector("#story .cap").textContent)); if (/時計は、持っていて/.test(T[T.length - 1])) await shot(p, "moon"); await p.waitForTimeout(450); await p.keyboard.press("Enter"); await p.waitForTimeout(60); }
    const U = T.filter((x, i) => x !== T[i - 1]), a = U.findIndex((x) => /自分の顔/.test(x)), o = U.findIndex((x) => /時計は、持っていて/.test(x)); eq("顔が分かってから、時計を託される", [a > 0, o - a, U.some((x) => /泉の底に、時計を落として/.test(x))], [true, 1, false]); await p.context().close();
  };
  /* 月替わり、覚えている住人、先に持ち主と会った人、終章のあと、ゲスト、リセット */
  const late = async () => {
    const p = await open("2030-02-02"); await seed(p, FD.concat(ST, ["svm203001", "wr1", "wrgd", "wr2"])); await build(p, D(1, [1, 2, 3, 4, 5, 6])); let h = await home(p); eq("翌月の噴水", [/忘れているリンに、もう一度時計を見せる/.test(h[1]), /話の続きは、灯台/.test(h[1])], [true, true]); await shot(p, "feb");
    await p.evaluate(() => openMarkRoad()); eq("一覧の理由", await p.evaluate(() => [...document.querySelectorAll(".rlist .wy")].map((e) => e.textContent).slice(0, 2)), ["忘れているリンに、もう一度時計を見せる", "忘れているグランに、もう一度時計を見せる"]); await shot(p, "list"); await p.evaluate(() => document.querySelectorAll(".modal").forEach((e) => e.remove()));
    await seed(p, ["svp1"], 30); eq("覚えている", /覚えているリンに、会いに行く/.test((await home(p))[1]), true);
    await seed(p, ["sv4", "sv5"], 40); eq("先に持ち主と会った", await p.evaluate(() => [wqTalk(3, Date.now()).why, /引いた手が違う/.test(wqTalk(3, Date.now()).say[0]), /開いたぜ/.test(wqTalk(3, 20).say[0]), watchPic(wqHold()).width]), ["灯りの人が、どう過ごしたかを聞く", true, true, 52]);
    eq("前の順で橋に先に会った人の灯台", await p.evaluate(() => { const a = wqTalk(7, 20).why; gdPut("wr3", 0, 0, 10); const b = wqTalk(7, 20).why, c = coinsOf(currentUser).p; for (const k in c) if (c[k].a === "wr3") delete c[k]; return [/夜どおし/.test(a), /毎晩通る灯り/.test(b)]; }), [true, true]); eq("早すぎる言葉を書かない", SEC.test(await p.evaluate(() => JSON.stringify(WQ))), false); await p.evaluate(() => resetAll()); eq("最初から", await p.evaluate(() => [wqMet(1), wqNext()]), [0, 1]); await p.evaluate(() => undoReset()); eq("取り消し", await p.evaluate(() => [!!wqMet(2), wqNext()]), [true, 7]); await p.context().close();
    const n = await open("2030-02-02"); await seed(n, FD.concat(ST, ["sv4", "sv5"])); eq("時計を見つけずに別れた人", await n.evaluate(() => [wqNext(), document.querySelectorAll(".why").length]), [null, 0]); await n.context().close();
    const w = await open("2030-01-26", {w: 1280, h: 800, block: false, store: {dq_citybyu_v1: {u1: city(D(1, [1, 2, 3, 4, 5, 6]))}}}); await seed(w, FD.concat(ST, ["wr1", "wrgd"])); await home(w); await shot(w, "pc"); for (const wd of [320, 390, 1280]) { await w.setViewportSize({width: wd, height: 800}); eq("横のはみ出し" + wd, await w.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true); } await w.context().close();
  };
  await Promise.all([fresh(), old(), late()].map((q) => q.catch((e) => { ng++; console.log("NG " + e.stack.slice(0, 700)); }))); await b.close(); sv.close(); console.log(ng ? ng + "件の食い違い" : "時計の話: すべて合っています"); process.exit(ng ? 1 : 0);
})();
