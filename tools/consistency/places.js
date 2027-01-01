// 名所のコインの受け取り、途中のクイズ、試験モード、リセットと連続日数など、画面の説明と実際の動きが合っているかの検査（v139）。架空の問題と記録だけを使う。
// 使い方: node tools/consistency/places.js   （Playwright が必要。通信はすべて止める。約20秒）。SHOT=フォルダ を付けると画面の絵も残す
const {chromium} = require("playwright"), http = require("http"), fs = require("fs"), path = require("path");
const ROOT = path.resolve(process.env.APP_DIR || path.join(__dirname, "../..")), SHOT = process.env.SHOT, MIME = {html: "text/html", js: "text/javascript", webp: "image/webp", png: "image/png", mp3: "audio/mpeg", woff2: "font/woff2"};
const qs = Array.from({length: 60}, (_, i) => ({id: "t" + i, type: "mc", difficulty: 1 + (i % 3), category: ["分野" + (i % 8)], genre: i < 50 ? "架空の科目A" : "架空の科目B", author: "ai", explanation: "説明" + i, updatedAt: 1000 + i, question: `架空の問題${i}はどれですか`, choices: ["あ" + i, "い" + i, "う" + i, "え" + i], answer: 0}));
let ng = 0; const eq = (what, a, b) => { const x = JSON.stringify(a), y = JSON.stringify(b); if (x !== y) { ng++; console.log(`NG ${what}: ${x}（正しくは ${y}）`); } };
(async () => {
  const sv = http.createServer((q, s) => fs.readFile(path.join(ROOT, path.normalize(decodeURIComponent(q.url.split("?")[0]))), (e, d) => { s.writeHead(e ? 404 : 200, {"content-type": MIME[q.url.split("?")[0].split(".").pop()] || "application/octet-stream"}); s.end(e ? "" : d); }));
  await new Promise((r) => sv.listen(0, "127.0.0.1", r));
  const url = `http://127.0.0.1:${sv.address().port}/index.html`, b = await chromium.launch();
  const open = async () => {
    const c = await b.newContext({viewport: {width: 390, height: 740}, locale: "ja-JP", timezoneId: "Asia/Tokyo", reducedMotion: "reduce", serviceWorkers: "block"}); await c.route(/^https:/, (r) => r.abort());
    await c.addInitScript((s) => { for (const k in s) if (localStorage.getItem(k) === null) localStorage.setItem(k, typeof s[k] === "string" ? s[k] : JSON.stringify(s[k])); }, {dq_userq_v1: qs, dq_genres_v1: ["架空の科目A", "架空の科目B"], dq_curgenre_v1: "架空の科目A", dq_users_v1: [{id: "u1", name: "検査用", pin: "", leader: true}], dq_curuser_v1: "u1", dq_settings_v1: {dailyGoal: 10}});
    const p = await c.newPage(); p.on("pageerror", (e) => { ng++; console.log("NG エラー: " + e.message); });
    p.says = []; p.yes = true; p.on("dialog", (d) => { p.says.push(d.message()); if (p.yes) d.accept(); else d.dismiss(); });
    await p.goto(url); await p.waitForFunction(() => document.querySelector("#main").children.length > 0); await p.evaluate(() => { const e = document.getElementById("boot"); if (e) e.remove(); }); return p;
  };
  const shot = async (p, n) => { if (SHOT) await p.screenshot({path: path.join(SHOT, n + ".png")}); };
  const click = (p, box, re) => p.evaluate(([box, re]) => { const e = [...document.querySelectorAll(box + " button")].find((x) => new RegExp(re).test(x.textContent)); if (!e) throw new Error("ボタンがない: " + re); e.click(); }, [box, re]);
  const answer = (p, box, ok) => p.evaluate(([box, ok]) => { const t = document.querySelector(box).textContent, q = allQuestions().filter((x) => t.includes(x.question)).sort((a, b) => b.question.length - a.question.length)[0]; const a = q.choices.map(String), c = [...document.querySelectorAll(box + " button")].filter((x) => !x.disabled && a.includes((x.querySelector("span") || x).textContent)); c.find((x) => ((x.querySelector("span") || x).textContent === a[0]) === ok).click(); }, [box, ok]);
  const rich = (p, n) => p.evaluate((n) => { coinsOf(currentUser).p.seedaaaa = {t: Date.now() - 20 * 864e5, c: 0, w: n, a: "clock"}; saveCoins(); }, n);

  const place = (name, box, go, first, steps, after) => async () => {
    const p = await open(); await rich(p, 1000); await p.evaluate(go); await p.waitForFunction(([b]) => [...document.querySelectorAll(b + " button")].some((x) => /練習する/.test(x.textContent)), [box]); await p.waitForTimeout(300); await shot(p, name + "1");
    eq(name + "の説明", await p.evaluate(([b, t]) => document.querySelector(b).textContent.includes(t), [box, first]), true); eq(name + "「ほうびなし」と書かない", await p.evaluate((b) => /ほうびなし/.test(document.querySelector(b).textContent), box), false);
    await click(p, box, "練習する"); await steps(p); await p.waitForTimeout(200); await shot(p, name + "2"); const r = await p.evaluate((b) => [payDue().sum, coinBalance() - 1000, document.querySelector(b).textContent], box); await after(p, r);
    await p.click(box + " .bk0"); await p.waitForTimeout(150); if (await p.$(box)) { await p.click(box + " .bk0"); await p.waitForTimeout(150); } eq(name + "から出る", await p.evaluate(() => [!document.querySelector(".pl9"), walNow === coinBalance() || walTick > 0]), [true, true]); await p.context().close();
  };
  const REC = "正解した分のコインは、練習でももらえます";
  const earned = (name) => (p, r) => { eq(name + "の正解の分は街に残らない", r[0], 0); eq(name + "の正解の分が残高に入る", r[1] > 0, true); eq(name + "の結果に出る", r[2].includes("正解した分のコイン" + r[1] + "枚を受け取りました"), true); };
  const castle = place("城", "#cas", () => openCastle(), REC, async (p) => { await p.waitForSelector("#cas .ch", {timeout: 5000}); await answer(p, "#cas", true); await p.waitForTimeout(3200); await p.waitForSelector("#cas .ch"); await p.click("#cas .bk0"); }, earned("城"));
  const fountain = place("噴水", "#spot", () => openSpot("fountain"), REC, async (p) => { await p.waitForSelector("#spot .ch", {timeout: 9000}); await answer(p, "#spot", true); await p.waitForFunction(() => /水を止める/.test(document.querySelector("#spot").textContent), null, {timeout: 9000}); await click(p, "#spot", "水を止める"); }, earned("噴水"));
  const bridge = place("橋", "#brg", () => openBridge(), REC, async (p) => { await p.waitForSelector("#brg .ch", {timeout: 9000}); await answer(p, "#brg", true); await p.waitForTimeout(1500); await p.click("#brg .bk0"); }, earned("橋"));
  const clock = place("時計塔", "#ck", () => openClock(), "正解しても、街の建物は育たず", async (p) => { await p.waitForSelector("#ck .ch"); await answer(p, "#ck", true); await p.waitForTimeout(300); await p.click("#ck .bk0"); }, async (p, r) => { eq("時計塔の練習はコインが増えない", r.slice(0, 2), [0, 0]); });

  const quiz = async () => {
    const p = await open(), idx = () => p.evaluate(() => { const r = getResume(); return r && [r.qids.length, r.idx]; });
    const pause = () => p.evaluate(() => { quizActive = false; startQuiz(serveQs().slice(0, 10), true); recordResult(session.qs[0], true); quizActive = false; render("home"); });
    await pause(); p.says.length = 0; p.yes = false; await click(p, "#main", "^クイズを始める"); eq("途中のクイズを残す", await idx(), [10, 1]); eq("確かめる文", /途中のクイズ（1 \/ 10問）を破棄/.test(p.says[0]), true);
    await p.evaluate(() => startRankQuiz(serveQs().slice(0, 2))); eq("ランキングでも残す", await idx(), [10, 1]); await p.evaluate(() => catQuiz("分野1")); eq("成績のカテゴリーでも残す", await idx(), [10, 1]);
    p.yes = true; await click(p, "#main", "^クイズを始める"); eq("破棄して始める", (await idx())[1], 0);
    const n = p.says.length; await p.evaluate(() => { quizActive = false; clearResume(); render("home"); filter.examMode = true; startQuiz(serveQs().slice(0, 2)); }); eq("途中のクイズがなければ聞かない", p.says.length, n); eq("復習などは試験モードにしない", await p.evaluate(() => session.exam), false);
    await p.evaluate(() => { quizActive = false; clearResume(); render("home"); }); await click(p, "#main", "^クイズを始める"); eq("クイズを始めるは試験モード", await p.evaluate(() => session.exam), true);
    eq("成績から解いても出題設定は変わらない", await p.evaluate(() => { quizActive = false; clearResume(); filter.diffs = new Set([3]); filter.cats = new Set(); catQuiz("分野0", true); const r = [[...filter.diffs], [...filter.cats], filter.unseenOnly, session.qs.every((q) => q.category[0] === "分野0")]; filter.diffs = new Set(); filter.examMode = false; quizActive = false; clearResume(); return r; }), [[3], [], false, true]);
    eq("苦手のボタン", await p.evaluate(() => { serveQs().slice(0, 15).forEach((q, i) => Object.assign(getProg(q.id), {seen: 20, gs: 20, wrong: 20 - i, correct: 1, last: Date.now() - (i < 10 ? 0 : 3 * 864e5), g: 1, bad: 1})); filter.count = 5; return [weakGo(weakList()).textContent, weakGo(weakList(true), "この中から").textContent, weakGo(weakList().slice(0, 3)).textContent]; }), ["苦手な5問を解く", "この中から5問を解く", "3問を解く"]);
    for (const [v, n2] of [["stats", "成績"], ["home", "出題"], ["add", "追加"]]) { await p.evaluate((v) => render(v), v); await p.waitForTimeout(150); if (SHOT) await p.screenshot({path: path.join(SHOT, n2 + ".png"), fullPage: true}); }
    await p.context().close();
  };
  const other = async () => {
    const p = await open();
    const r = await p.evaluate(() => {
      const o = {}, D = Date, now = D.now(), real = D.now; for (let i = 6; i >= 1; i--) { D.now = () => now - i * 864e5; session = {qs: [], idx: 0, correct: 0, results: [], exam: false, keep: true}; recordLens(serveQs()[i], null); } D.now = real;
      const m = {qs: [], idx: 0, correct: 0, results: [], exam: false, keep: true}; placeRec(m, serveQs()[0], true); placeOut(m); o.rest = [m.rest, _restNews]; render("home"); o.card = !!document.getElementById("restNews");
      const c0 = JSON.parse(JSON.stringify(cityByU[currentUser])); o.run = streakInfo().run; resetProgress(); o.after = [streakInfo().run, streakInfo().rest, history.length];
      /* 同期で合わさっても残る。建物の日数や目標は増えない */
      const a = mergeCity(c0, cityByU[currentUser]), b2 = mergeCity(cityByU[currentUser], c0); cityByU[currentUser] = a; o.sync = streakInfo().run; cityByU[currentUser] = b2; o.sync2 = streakInfo().run; o.ok = Object.values(b2).filter((x) => x.ok).length; render("home"); render("stats");
      resetAll(); o.all = streakInfo().run; undoReset(); o.undo = streakInfo().run;
      render("settings"); const s = document.querySelector("#sr_s1"); s.value = 0; document.querySelector("#sr_save").click(); o.srs = settings.srs.step1; s.value = 2; document.querySelector("#sr_save").click(); o.srs2 = settings.srs.step1;
      sound.on = true; sound.vb = 0; openMoreMenu(); const bs = [...document.querySelectorAll(".morelist button")], g = bs[bs.length - 1]; o.bgm = [g.textContent]; g.click(); o.bgm.push(g.textContent, sound.vb); g.click(); o.bgm.push(g.textContent); document.querySelectorAll(".modal").forEach((e) => e.remove());
      const bk = BOOKS[0]; coinsOf(currentUser).p.bookaaaa = {t: now - 1e3, c: 0, w: 0, a: "bk" + bk.id}; const before = [payDue().sum, coinBalance()], lm = {qs: [], idx: 0, correct: 0, results: [], exam: false, keep: true}; placeRec(lm, ownedBookQs()[0], true); o.book = [payDue().sum - before[0], coinBalance() - before[1] === lm.earn && lm.earn > 0];
      userQ.forEach((q) => { q.question += " $x^2$"; }); store.set(LS_USERQ, userQ); return o;
    });
    eq("名所でもらったお休み券", r.rest.concat(r.card), [true, true, true]); eq("リセットの前の連続日数", r.run, 7); eq("成績だけリセットしても連続日数とお休み券は残る", r.after, [7, 1, 0]); eq("同期しても残る", [r.sync, r.sync2, r.ok], [7, 7, 0]); eq("全部を最初から", [r.all, r.undo], [0, 7]);
    eq("間隔0は保存しない", [r.srs, r.srs2], [1, 2]); eq("音量0のBGM", r.bgm, ["BGMを流す", "BGMを止める", 60, "BGMを流す"]); eq("図書館の正解の分", r.book, [0, true]);
    for (const [f, t] of [["openCastle()", "数式や図のない選択式の問題が12問以上あると入れます（今は0問）"], ['openSpot("light")', "選択肢が4つの問題が6問以上"], ["openBridge()", "8問以上"], ["openGuild()", "（今は0問）"]]) eq("足りないとき " + f, await p.evaluate(([f, t]) => { document.querySelectorAll(".toast,#toast").forEach((e) => (e.textContent = "")); (0, eval)(f); return document.body.textContent.includes(t); }, [f, t]), true);
    await p.evaluate(() => { fogPlaces().forEach((P) => foundPut(P.art, Date.now())); render("settings"); }); const memo = await p.evaluate(() => document.querySelector("#main").textContent); eq("使い方メモに全部の名所がある", await p.evaluate(() => PLACES.filter((P) => ![...document.querySelectorAll("#main li b")].some((b) => b.textContent === P.name)).map((P) => P.name)), []); eq("メモの式の書き忘れ", /\$\{|undefined|NaN/.test(memo), false);
    await p.context().close();
  };
  const shop = async () => {
    const p = await open(); await rich(p, 3000); await p.evaluate(() => { Math.random = () => 0; openShop(); }); await p.waitForTimeout(300); await p.evaluate(() => document.querySelectorAll("#shop button[class*=it], #shop .ls button")[0]?.click()); await p.waitForTimeout(200); await click(p, "#shop", "交渉|まけて"); await p.waitForFunction(() => /受けて立つ/.test(document.querySelector("#shop").textContent), null, {timeout: 9000}); await click(p, "#shop", "受けて立つ"); await p.waitForSelector("#shop .cm.ch");
    await answer(p, "#shop", true); await p.waitForTimeout(900); await answer(p, "#shop", false); await p.waitForTimeout(300); await shot(p, "店"); const r = await p.evaluate(() => [payDue().sum, coinBalance() - 3000, document.querySelector("#shop").textContent]); eq("店の交渉の正解の分", [r[0], r[1] > 0, r[2].includes("正解した分のコイン" + r[1] + "枚")], [0, true, true]); await p.context().close();
  };
  const arcade = async () => { const p = await open(); await rich(p, 1000); await p.evaluate(() => { openArcade(); }); const ok = await p.waitForFunction(() => /正解した分のコインも入ります/.test(document.querySelector("#arc")?.innerText || ""), null, {timeout: 20000}).then(() => true, () => false); await shot(p, "遊技場"); eq("遊技場の説明", ok, true); await p.context().close(); };
  const all = {castle, fountain, bridge, clock, quiz, other, shop, arcade}, want = process.argv.slice(2);
  await Promise.all(Object.keys(all).filter((k) => !want.length || want.includes(k)).map((k) => all[k]().catch((e) => { ng++; console.log("NG " + k + ": " + e.message.slice(0, 500)); })));
  await b.close(); sv.close(); console.log(ng ? "NG " + ng + "件" : "OK"); process.exit(ng ? 1 : 0);
})();
