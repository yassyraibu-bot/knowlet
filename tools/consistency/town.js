// 街を歩く画面の検査。架空の問題と記録だけを使い、押した所へ着くか、建物と名所の説明、名所から街へ戻る動き、解いた後に建つ場面を調べる。
// 使い方: node tools/consistency/town.js   （Playwright が必要。通信はすべて止める。約30秒。SHOT=フォルダ を付けると画面の絵も残す）
const {chromium} = require("playwright"), http = require("http"), fs = require("fs"), path = require("path");
const ROOT = path.resolve(process.env.APP_DIR || path.join(__dirname, "../..")), MIME = {html: "text/html", js: "text/javascript", webp: "image/webp", png: "image/png", mp3: "audio/mpeg", woff2: "font/woff2", webmanifest: "application/json"};
const qs = Array.from({length: 60}, (_, i) => ({id: "t" + i, type: "mc", difficulty: 1 + (i % 3), category: ["分野" + (i % 4)], genre: "架空の科目", author: "ai", explanation: "説明" + i, updatedAt: 1000 + i, question: `架空の問題${i}はどれですか`, choices: ["あ" + i, "い" + i, "う" + i, "え" + i], answer: 0}));
const MARKS = ["fd0", "fd1", "fd9", "fdgd", "fd2", "fd3", "fd4", "fd5", "fd6", "fd7", "fd8", "sv0", "svd1", "svd2", "svd3", "svd4", "svd5", "svd6", "svd7", "svb0", "svb1", "svb2", "sv1", "sv2", "sv3"];
let ng = 0; const eq = (what, a, b) => { const x = JSON.stringify(a), y = JSON.stringify(b); if (x !== y) { ng++; console.log(`NG ${what}: ${x}（正しくは ${y}）`); } };

(async () => {
  const sv = http.createServer((q, s) => fs.readFile(path.join(ROOT, path.normalize(decodeURIComponent(q.url.split("?")[0]))), (e, d) => { s.writeHead(e ? 404 : 200, {"content-type": MIME[q.url.split("?")[0].split(".").pop()] || "application/octet-stream"}); s.end(e ? "" : d); }));
  await new Promise((r) => sv.listen(0, "127.0.0.1", r));
  const b = await chromium.launch();
  /* day 日の h 時。days=[日, 解いた数, 段] の並び。motion=動きを減らさない */
  const open = async (o) => {
    const c = await b.newContext({viewport: {width: o.w || 390, height: o.h || 780}, deviceScaleFactor: process.env.SHOT ? 2 : 1, locale: "ja-JP", timezoneId: "Asia/Tokyo", reducedMotion: o.motion ? "no-preference" : "reduce", serviceWorkers: "block"}); await c.route(/^https:/, (r) => r.abort());
    await c.addInitScript((s) => { for (const k in s) if (localStorage.getItem(k) === null) localStorage.setItem(k, typeof s[k] === "string" ? s[k] : JSON.stringify(s[k])); }, {dq_userq_v1: qs, dq_genres_v1: ["架空の科目"], dq_curgenre_v1: "架空の科目", dq_users_v1: [{id: "u1", name: "検査用", pin: "", leader: true}], dq_curuser_v1: "u1", dq_settings_v1: {dailyGoal: 10}, dq_backup_v1: {}, dq_coinbyu_v1: {u1: {d: {}, g: {}, p: Object.fromEntries((o.marks || MARKS).map((a, i) => ["aaaaaa" + (10 + i), {t: 1 + i, c: 0, w: 0, a}]))}}});
    const p = await c.newPage(); p.setDefaultTimeout(9000); p.on("pageerror", (e) => { ng++; console.log(`NG ${o.name} のエラー: ${e.message}`); });
    const day = String(o.day % 100).padStart(2, "0"), mo = o.mo || "01"; await p.clock.setSystemTime(new Date(`2030-${mo}-${day}T${o.at || "10"}:00:00+09:00`));
    await p.goto(`http://127.0.0.1:${sv.address().port}/index.html`); await p.waitForFunction(() => document.querySelector("#main").children.length > 0);
    await p.evaluate(({days, mo}) => { document.querySelectorAll("#boot,#bkask").forEach((e) => e.remove()); storyTick = () => {}; clearTimeout(_stTm); const gl = cityByU[currentUser] = {}; days.forEach(([d, n, l]) => { let s = ""; for (let i = 0; i < n; i++) s += qMark("t" + ((d * 7 + i) % 60)) + String.fromCharCode(97 + (l - 1) * 3 + i % 3); gl[20300000 + mo * 100 + d] = {b: s, ok: 1, l}; for (let i = 0; i < n; i++) progress["t" + ((d * 7 + i) % 60)] = {seen: l, wrong: 0, correct: l, last: new Date(2030, mo - 1, d, 12).getTime(), g: l, gs: l, gd: 20300000 + mo * 100 + d, bad: 0, reps: l, interval: 3, ease: 2.5, due: 0}; }); store.set("dq_walktip_v1", 1); renderHome(); }, {days: o.days, mo: +mo});
    await p.waitForTimeout(300); await p.evaluate(() => document.querySelectorAll(".modal,#find,#story,#arc,.pl9").forEach((e) => e.remove()));
    const shot = async (n) => { if (process.env.SHOT) { await p.waitForTimeout(o.motion ? 900 : 200); await p.screenshot({path: `${process.env.SHOT}/${o.name}_${n}.png`}); } };
    const go = async () => { await p.click(".walkgo"); await p.waitForSelector("#wlk .wt:not([hidden])"); await p.waitForTimeout(150); };
    /* 街の全体を出してから、区画を1つ押す */
    const tap = async (f) => { if (/全体/.test(await p.textContent("#wlk .wt"))) await p.click("#wlk .wt"); await p.waitForTimeout(o.motion ? 900 : 200); const q = await p.evaluate((f) => { const V = walkLots(), q = V.L.find(new Function("q", "return " + f)), r = document.getElementById("wlk"), w = r.clientWidth, h = r.clientHeight, z = Math.min(w / 400, (h - 60) / V.H); return {x: (q.cx - 200) * z + w / 2, y: (q.cy - V.H / 2) * z + h / 2 + 20}; }, f); await p.mouse.click(q.x, q.y); };
    const box = () => p.waitForSelector("#wlk .wb:not([hidden]) h2").then(() => p.evaluate(() => [document.querySelector("#wlk .wb h2").textContent, [...document.querySelectorAll("#wlk .wb .b")].map((e) => e.textContent)]));
    return {p, go, tap, box, shot, c};
  };
  const mix = (n, skip = []) => Array.from({length: n}, (_, i) => [i + 1, [10, 12, 15, 10, 22, 11, 10, 30][i % 8], [1, 2, 1, 3, 2, 1, 4, 5][i % 8]]).filter((x) => !skip.includes(x[0]));

  const main = async () => {
    const {p, go, tap, box, shot, c} = await open({name: "main", day: 16, days: mix(15, [9, 12])}); await p.evaluate(() => document.querySelector(".walkgo").scrollIntoView({block: "center"})); await shot("home"); await go(); await shot("open");
    eq("説明のない始まり", await p.$eval("#wlk .wb", (e) => e.hidden), true);
    await tap("q.n===5"); let r = await box(); eq("過去の建物の名前", /^1月5日の/.test(r[0]), true); eq("過去の建物のボタン", r[1].some((s) => /この日の問題を解く|雨雲を晴らす/.test(s)), true); await shot("past");
    await tap("q.n===9"); eq("建っていない日", await box(), ["1月9日", []]);
    await tap("q.n===20"); eq("まだ来ていない日", await box(), ["1月20日", []]);
    await tap("q.today"); eq("今日の区画", await box(), ["今日の区画", ["問題を解く"]]); await shot("today");
    // 矢印のキー
    await p.keyboard.press("ArrowUp"); await p.waitForTimeout(150); await box();
    // 名所: 入って、戻ると街に出る
    for (const art of [2, 1, 4]) { const name = await p.evaluate((a) => PLACES.find((P) => P.art === a).name, art); await tap(`q.P&&q.P.art===${art}`); r = await box(); eq(name + "に入るボタン", r[1].some((s) => s === name + "に入る"), true); if (art === 2) await shot("place");
      await p.click(`#wlk .wb .b:text-is("${name}に入る")`); await p.waitForTimeout(700); for (let i = 0; i < 3 && await p.$("#pay, .pl9:has-text('あとで受け取る')"); i++) { await p.evaluate(() => { const x = [...document.querySelectorAll(".pl9 button")].find((e) => /あとで/.test(e.textContent)); if (x) x.click(); }); await p.waitForTimeout(500); }
      eq(name + "の画面", await p.evaluate(() => [!document.querySelector("#wlk"), !!document.querySelector(".pl9,#arc")]), [true, true]);
      await p.evaluate(() => (document.querySelector(".pl9 header button, .pl9 .bk0, #arc .bk0, #arc button")).click()); await p.waitForTimeout(900); eq(name + "から戻ると街に出る", await p.evaluate(() => [...document.querySelectorAll(".pl9,#arc")].map((e) => e.id)), ["wlk"]); if (!await p.$("#wlk")) await go(); }
    await tap('q.P&&q.P.id==="guild"||q.P&&q.P.art==="gd"'); r = await box(); eq("ギルドの入口", r[1].some((s) => /に入る$/.test(s)), true); await shot("guild");
    // 近くで歩く: 矢印のキーで進み、建物を押すと着く。全体に戻しても同じ所にいる
    const near = async () => { await p.click("#wlk .wt"); await p.waitForFunction(() => document.querySelector("#wlk").dataset.near && document.querySelector("#wlk .wl").hidden); await p.waitForTimeout(400); };
    await tap("q.n===10"); await box(); await near(); eq("近くの画面", await p.evaluate(() => [document.querySelector("#wlk").dataset.near, document.querySelector("#wlk .wg").hidden, document.querySelector("#wlk .wt").textContent]), ["2", false, "街の全体に戻る"]); await shot("near");
    await p.mouse.click(195, 340); eq("近くで、正面の建物を押す", /^1月10日の/.test((await box())[0]), true); await shot("nearbox"); await p.keyboard.press("ArrowRight"); await p.waitForTimeout(150); await p.keyboard.press("ArrowRight"); eq("矢印で、となりの家の前に着く", /^1月11日の/.test((await box())[0]), true);
    await p.click("#wlk .wt"); eq("全体に戻る", await p.evaluate(() => [document.querySelector("#wlk").dataset.near, document.querySelector("#wlk .wg").hidden]), ["", true]);
    // 出題画面に戻ると、ふだんの画面のまま
    await p.evaluate(() => document.querySelector("#wlk header button").click()); await p.waitForTimeout(400); eq("戻ったあと", await p.evaluate(() => [document.querySelectorAll(".pl9").length, _view, _wkBack]), [0, "home", false]);
    await go(); await tap("q.today"); await box(); await p.click("#wlk .wb .b"); await p.waitForTimeout(300); eq("街から問題を解く", await p.evaluate(() => [quizActive, !!document.querySelector("#wlk")]), [true, false]);
    // 街から始めた問題は、やめても、解き終わっても街へ戻れる。ふつうに始めた問題には出ない
    let asked = ""; p.on("dialog", (d) => { asked = d.message(); d.accept(); }); await p.click("button:text-is('中断して街へ')"); await p.waitForSelector("#wlk .wt:not([hidden])"); eq("やめて街へ戻る", [asked, await p.evaluate(() => [quizActive, _view])], ["クイズを中断して街に戻りますか？", [false, "home"]]);
    await tap("q.n===5"); await box(); await p.click("#wlk .wb .b"); await p.waitForTimeout(300); await p.evaluate(() => { session.qs.length = 1; }); const one = async () => { await p.evaluate(() => { const q = session.qs[0]; [...document.querySelectorAll("#main button")].find((x) => x.textContent.includes(q.choices[1])).click(); }); await p.waitForTimeout(150); await p.evaluate(() => [...document.querySelectorAll("button")].filter((x) => /^(次|結果)/.test(x.textContent.trim()) && x.offsetParent)[0].click()); await p.waitForTimeout(700); await p.evaluate(() => document.querySelectorAll(".modal,#story,#find").forEach((e) => e.remove())); }; await one(); await p.click("button:text-matches('問を復習$')"); await p.waitForTimeout(200); eq("続けて復習しても街へ戻れる", await p.evaluate(() => [...document.querySelectorAll("button")].some((e) => e.textContent === "中断して街へ")), true); await one(); await shot("result");
    await p.click("button:text-matches('^街へ戻る$|街に建つところを見る|街で育つところを見る')"); await p.waitForSelector("#wlk .wt:not([hidden])"); eq("解き終えて街へ戻る", await p.evaluate(() => _view), "home"); await p.evaluate(() => document.querySelector("#wlk header button").click()); await p.waitForTimeout(300);
    await p.evaluate(() => document.getElementById("home_start").click()); await p.waitForTimeout(200); eq("ふつうに始めた問題", await p.evaluate(() => [!!session.walk, [...document.querySelectorAll("button")].some((e) => e.textContent === "中断して街へ")]), [false, false]); await c.close();
  };
  /* 1問も解いていない日に10問解き、結果画面から街へ出る */
  const built = async () => {
    const {p, box, shot, c} = await open({name: "build", day: 16, days: mix(15), motion: true}); await p.evaluate(() => document.getElementById("home_start").click()); await p.waitForTimeout(300);
    for (let i = 0; i < 10; i++) { await p.evaluate(() => { const q = session.qs[session.idx]; [...document.querySelectorAll("#main button")].find((x) => x.textContent.includes(q.choices[q.answer])).click(); }); await p.waitForTimeout(150); await p.evaluate(() => [...document.querySelectorAll("button")].filter((x) => /^(次|結果)/.test(x.textContent.trim()) && x.offsetParent)[0].click()); await p.waitForTimeout(150); }
    await p.waitForTimeout(600); await p.evaluate(() => document.querySelectorAll(".modal,#story,#find").forEach((e) => e.remove())); await shot("result"); const btn = await p.$("button:text-matches('街に建つところを見る|街で育つところを見る')"); eq("結果画面のボタン", !!btn, true); if (!btn) return; await btn.click();
    await p.waitForSelector("#wlk .wt:not([hidden])"); await p.waitForTimeout(500); if (process.env.SHOT) await p.screenshot({path: process.env.SHOT + "/build_walk.png"}); await p.waitForFunction(() => _wkAt || document.querySelector("#wlk .wb:not([hidden])")).catch(() => {}); if (process.env.SHOT) await p.screenshot({path: process.env.SHOT + "/build_pop.png"});
    const r = await box(); eq("建った後", [/^今日の/.test(r[0]), await p.$eval("#wlk .wb p", (e) => /街に残ります/.test(e.textContent))], [true, true]); await shot("done"); await c.close();
  };
  /* 始めたばかり、4週と6週の月、夜と夕方、パソコンの幅、ゲスト */
  const look = async (o) => { const {p, go, tap, box, shot, c} = await open(o); await go(); await shot("open"); await tap("q.today"); await box(); await shot("today"); await p.click("#wlk .wt"); await p.waitForFunction(() => document.querySelector("#wlk").dataset.near && document.querySelector("#wlk .wl").hidden); await shot("near"); eq(o.name + " はみ出し", await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true); if (o.name === "first") { await tap("q.mist"); eq("霧の中", (await box())[0], "霧の中"); await shot("mist"); } await c.close(); };
  /* 月の形（週の数と1日の曜日）すべてで、歩く線が、建物、住人、木を通らず、全部の所へ着けることを調べる。灯台は桟橋の先に立つ */
  const ways = async () => { const {p, c} = await open({name: "ways", day: 3, days: []}); const bad = await p.evaluate(() => { const B = [], seg = ([p, q], x0, x1, y0, y1) => Math.max(p[0], q[0]) > x0 && Math.min(p[0], q[0]) < x1 && Math.max(p[1], q[1]) > y0 && Math.min(p[1], q[1]) < y1;
    for (const days of [28, 29, 30, 31]) for (let first = 0; first < 7; first++) { const wk = Math.ceil((first + days) / 7), L = []; for (let d = 1; d <= days; d++) { const c = first + d - 1; L.push({n: d, a: c % 7, b: Math.floor(c / 7), z: 1}); } fogPlaces().forEach((P) => { const s = spotOf(P.art, wk, first); L.push({P, a: s[0], b: s[1], z: s[2]}); });
      for (const skip of [null, ...fogPlaces()]) { const M = L.filter((q) => !skip || q.P !== skip).map((q) => Object.assign({}, q, {at: null})), R = walkRoads(M, wk), W = R.lines(), at = `${days}日・${first}曜・${skip ? skip.name + "なし" : "全部"}`, name = (q) => q.P ? q.P.name : q.n + "日";
        M.forEach((q) => { if (W.some((w) => seg(w, q.a + .02, q.a + q.z - .02, q.b + .02, q.b + q.z - .02))) B.push(at + " 道が通り抜ける: " + name(q)); if (q.na != null && W.some((w) => seg(w, q.na - .1, q.na + .1, q.nb - .06, q.nb + .06))) B.push(at + " 住人が道の上: " + name(q)); if (!R.route([0, 0], q.at).length || R.route([0, 0], q.at)[0].join() !== "0,0") B.push(at + " 着けない: " + name(q)); if (q.P && Math.hypot(Math.max(q.a - q.at[0], 0, q.at[0] - q.a - q.z), Math.max(q.b - q.at[1], 0, q.at[1] - q.b - q.z)) > .3) B.push(at + " 離れた所で止まる: " + name(q)); });
        streetTrees(M, wk, W).forEach((t) => { if (W.some((w) => seg(w, t[0] - .2, t[0] + .2, t[1] - .2, t[1] + .2))) B.push(at + " 木が道の上"); }); } }
    return B; }); eq("すり抜けのない道", [bad.length, bad.slice(0, 4)], [0, []]); await c.close(); };
  const guest = async () => { const {p, c} = await open({name: "guest", day: 3, days: []}); await p.evaluate(() => { const f = isGuest; isGuest = () => true; openWalk(); isGuest = f; }); await p.waitForTimeout(200); eq("ゲストは歩けない", await p.$("#wlk"), null); await c.close(); };
  const S = ["sv0", "svd1"], J = {main, ways, built, guest, first: () => look({name: "first", day: 2, days: [[1, 10, 1]], marks: S}), feb: () => look({name: "feb", mo: "09", day: 20, at: "17", days: mix(19)}), six: () => look({name: "six", mo: "06", day: 29, at: "21", days: mix(28)}), pc: () => look({name: "pc", day: 31, days: mix(30), w: 1280, h: 800})};
  const only = process.argv.slice(2); await Promise.all(Object.keys(J).filter((k) => !only.length || only.includes(k)).map((k) => J[k]().catch((e) => { ng++; console.log(`NG ${k}: ${e.message.split("\n").slice(0, 3).join(" ")}`); })));
  await b.close(); sv.close(); console.log(ng ? `${ng}件の食い違い` : "街を歩く画面の検査: 食い違いなし"); process.exit(ng ? 1 : 0);
})();
