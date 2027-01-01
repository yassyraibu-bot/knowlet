// 復習の時期と順番、バックアップの自動保存とお知らせの検査。架空の問題だけを使い、時計を進めて確かめる。通信はすべて止める。
// 使い方: node tools/consistency/daily.js [画像を置くフォルダ]   （Playwright が必要）
const {chromium} = require("playwright"), http = require("http"), fs = require("fs"), path = require("path");
const ROOT = path.resolve(process.env.APP_DIR || path.join(__dirname, "../..")), SHOT = process.argv[2];
const MIME = {html: "text/html", js: "text/javascript", webp: "image/webp", png: "image/png", webmanifest: "application/json"};
const Q = Array.from({length: 40}, (_, i) => ({id: "t" + i, type: "mc", difficulty: 1 + (i % 3), category: ["分野" + (i % 4)], genre: "架空の科目", author: "ai", explanation: "説明", updatedAt: 1, question: `架空の問題${i}はどれですか`, choices: ["あ" + i, "い" + i, "う" + i, "え" + i], answer: 0}));
const IPHONE = "Mozilla/5.0 (iPhone; CPU iPhone OS 19_0 like Mac OS X) AppleWebKit/605.1.15 Version/19.0 Mobile/15E148 Safari/604.1";
let ng = 0;
const ok = (n, c, x) => { console.log((c ? "ok  " : "NG  ") + n, x === undefined ? "" : JSON.stringify(x)); if (!c) ng++; };

(async () => {
  const sv = http.createServer((q, s) => fs.readFile(path.join(ROOT, path.normalize(decodeURIComponent(q.url.split("?")[0]))), (e, d) => { s.writeHead(e ? 404 : 200, {"content-type": MIME[q.url.split("?")[0].split(".").pop()] || "application/octet-stream"}); s.end(e ? "" : d); }));
  await new Promise((r) => sv.listen(0, "127.0.0.1", r));
  const url = `http://127.0.0.1:${sv.address().port}/index.html`, b = await chromium.launch();
  // kind: pc=フォルダを選べる  ip=iPhone のつもり
  const dev = async (time, kind = "pc", store = {}) => {
    const c = await b.newContext(Object.assign({locale: "ja-JP", timezoneId: "Asia/Tokyo", reducedMotion: "reduce", serviceWorkers: "block", deviceScaleFactor: SHOT ? 2 : 1}, kind === "pc" ? {viewport: {width: 1280, height: 900}} : {viewport: {width: 390, height: 844}, isMobile: true, hasTouch: true, userAgent: IPHONE}));
    await c.route(/^https:/, (r) => r.abort());
    await c.addInitScript(([s, kind]) => {
      if (!localStorage.getItem("seeded")) { for (const k in s) localStorage.setItem(k, JSON.stringify(s[k])); localStorage.setItem("dq_curuser_v1", "u1"); localStorage.setItem("seeded", "1"); }
      if (kind === "pc") { window.__picks = 0; window.showDirectoryPicker = async () => { window.__picks++; return (await navigator.storage.getDirectory()).getDirectoryHandle("バックアップ", {create: true}); }; }
      else { window.showDirectoryPicker = undefined; navigator.canShare = () => true; navigator.share = async (d) => { if (window.__abort) throw new DOMException("x", "AbortError"); window.__shared = d.files[0].name; }; }
    }, [Object.assign({dq_userq_v1: Q, dq_genres_v1: ["架空の科目"], dq_users_v1: [{id: "u1", name: "テスト", pin: "", leader: true}], dq_settings_v1: {dailyGoal: 10, apiKey: "DUMMY-KEY", sync: {token: "DUMMY-TOKEN", gistId: "", auto: false}}, dq_coinbyu_v1: {u1: {d: {}, g: {}, p: Object.fromEntries(["sv0", "svd1", "svd2", "svd3", "svd4", "svd5", "svd6", "svd7"].map((a, i) => ["aaaaaaa" + i, {t: 1 + i, c: 0, w: 0, a}]))}} /* 物語の最初の場面は見た後とする */}, store), kind]);
    const p = await c.newPage(); p.setDefaultTimeout(5000); p.on("pageerror", (e) => ok("pageerror " + e.message, false));
    await p.clock.install({time: new Date(time)}); await p.goto(url); await p.waitForFunction(() => document.querySelector("#main").children.length > 0);
    return p;
  };
  const at = (p, t) => p.clock.setSystemTime(new Date(t));
  const J = "+09:00", day = (n, h) => `2030-01-${String(n).padStart(2, "0")}T${h}:00${J}`;

  // ---- 復習 ----
  let p = await dev(day(10, "21:00"));
  const ans = (id, c) => p.evaluate(([id, c]) => { session = {qs: [], idx: 0, correct: 0, results: [], keep: true}; recordResult(allQuestions().find((q) => q.id === id), c); const x = progress[id]; return [x.reps, x.interval, +x.ease.toFixed(1)]; }, [id, c]);
  const due = (id) => p.evaluate((id) => dueQuestions().some((q) => q.id === id), id);
  let r; for (let i = 0; i < 5; i++) r = await ans("t0", true);
  ok("同じ日に5回正解しても1日後のまま", r[0] === 1 && r[1] === 1 && r[2] === 2.6, r);
  ok("その日は出ない", !await due("t0")); await at(p, day(10, "23:59")); ok("日付が変わる直前も出ない", !await due("t0"));
  await at(p, day(11, "00:00")); ok("次の日の0時から出る", await due("t0"));
  await at(p, day(11, "07:00")); r = await ans("t0", true); r = await ans("t0", true); ok("別の日の正解で3日", r[0] === 2 && r[1] === 3, r);
  await at(p, day(13, "23:00")); ok("3日の2日目は出ない", !await due("t0")); await at(p, day(14, "00:01")); ok("3日目の0時から出る", await due("t0"));
  r = await ans("t0", true); ok("次は約8日", r[0] === 3 && r[1] > 7 && r[1] < 9, r);
  r = await ans("t0", false); ok("間違えると最初から", r[0] === 0 && r[1] === 0, r);
  ok("10分たつまで出ない", !await due("t0")); await at(p, day(14, "00:12")); ok("10分後に出る", await due("t0"));
  r = await ans("t0", true); r = await ans("t0", true); ok("間違えた後の正解は1日", r[0] === 1 && r[1] === 1, r);
  r = await p.evaluate(() => { const q = allQuestions().find((q) => q.id === "t1"); for (let i = 0; i < 3; i++) recordSkip(q); return progress.t1.interval; }); ok("スキップも1日1回", r === 1, r);
  // 1日より短い間隔
  r = await p.evaluate(() => { const was = settings.srs; settings.srs = {step1: .5, step2: 3, lapseMin: 10, ease: 2.5}; updateSRS("t2", true); settings.srs = was; return isDue(progress.t2); }); ok("半日の間隔は、すぐには出ない", !r);
  await at(p, day(14, "13:00")); ok("半日後に出る", await due("t2")); await p.evaluate(() => updateSRS("t2", true)); ok("もう一度正解すると、また半日後", !await due("t2"));
  // 出す順
  const order = await p.evaluate(() => {
    const now = Date.now(), D = 864e5; progress = progByU.u1 = {}; cityByU.u1 = {};
    ["t3", "t4"].forEach((i) => progress[i] = {seen: 1, wrong: 1, correct: 0, last: now - D, bad: 1, g: 1, gs: 1, reps: 0, interval: 0, ease: 2.3, due: now - D});
    ["t5", "t6", "t7"].forEach((i) => progress[i] = {seen: 1, wrong: 0, correct: 1, last: now - D, g: 1, gs: 1, reps: 1, interval: 1, ease: 2.6, due: now + 36e5});
    ["t8", "t9"].forEach((i) => progress[i] = {seen: 1, wrong: 0, correct: 1, last: now, g: 1, gs: 1, reps: 1, interval: 1, ease: 2.6, due: now + D});
    filter.count = 40; resetFilter(); renderHome(); const text = document.querySelector(".duecount").textContent;
    document.querySelector(".quick .go").click(); const a = session.qs.map((q) => q.id); quizActive = false; session = null; clearResume(); setNav("home"); renderHome();
    delete progress.t8; delete progress.t9; cityByU.u1 = {}; const d = dailyPick(); startDaily(d, 0); const e = session.qs.map((q) => q.id); return {a, d: d.id, e, text};
  });
  const grp = (a) => [a.slice(0, 2), a.slice(2, 5), a.slice(-2)].map((x) => x.slice().sort().join());
  ok("クイズを始める: 間違えたまま、復習、まだ、今日解いた の順", grp(order.a).join("|") === "t3,t4|t5,t6,t7|t8,t9" && order.a.length === 40, grp(order.a));
  ok("今日の1問の続きも同じ順", ["t3", "t4"].includes(order.d) && grp(order.e).slice(0, 2).join("|") === "t3,t4|t5,t6,t7", grp(order.e).slice(0, 2));
  ok("復習ボタンの数", order.text === "5", order.text); // 間違えたまま2問＋復習3問
  await p.context().close();

  // ---- 延びすぎた復習を早める ----
  p = await dev(day(10, "09:00"));
  const fx = await p.evaluate(() => {
    const D = 864e5, now = Date.now(), mk = (id, o, last) => { progress[id] = Object.assign({seen: 5, wrong: 0, correct: 5, last: last, g: 1, gd: 1, gs: 5, bad: 0, reps: 5, interval: 65.8, ease: 3, due: last + 65.8 * D}, o); };
    mk("t0", {}, now - 3 * D); mk("t1", {g: 2, wrong: 1}, now); mk("t2", {g: 5}, now); mk("t3", {ck: now}, now); mk("t4", {g: 3, reps: 3, interval: 8.1, due: now + 8.1 * D}, now);
    saveProgress(); cityByU.u1 = {}; const raw = JSON.stringify(progress), rest = () => JSON.stringify([coinByU, cityByU, history, Object.values(progress).map((x) => [x.seen, x.wrong, x.correct, x.g, x.last, isWeak(x)])]), r0 = rest();
    _setSec = "general"; setNav("settings"); render("settings"); const box = () => document.querySelector("#srsfix"), b = (t) => [...box().querySelectorAll("button")].find((x) => x.textContent.includes(t)), text = box().textContent, untouched = JSON.stringify(progress) === raw;
    const old = JSON.parse(raw); b("早める").click(); const after = JSON.parse(JSON.stringify(progress)), same = rest() === r0, t2 = box().textContent;
    const m = [mergeProg(JSON.parse(JSON.stringify(old.t0)), JSON.parse(JSON.stringify(after.t0))).reps, mergeProg(JSON.parse(JSON.stringify(after.t0)), JSON.parse(JSON.stringify(old.t0))).reps];
    const q = allQuestions().find((x) => x.id === "t1"); session = {qs: [], idx: 0, correct: 0, results: [], keep: true}; recordResult(q, false); const t1 = JSON.stringify(progress.t1);
    render("settings"); b("元に戻す").click(); const un = progress.t0;
    return {text, untouched, after, same, t2, m, t1same: JSON.stringify(progress.t1) === t1, un: [un.reps, un.interval, un.due === old.t0.due], back: mergeProg(JSON.parse(JSON.stringify(after.t0)), JSON.parse(JSON.stringify(un))).reps, keep: ["t2", "t3", "t4"].every((i) => JSON.stringify(after[i]) === JSON.stringify(old[i])), again: box().textContent};
  });
  ok("開いただけでは変えない、2問だけ見つける", fx.untouched && /、2問あります/.test(fx.text) && /1問が今日の復習/.test(fx.text), fx.text.slice(0, 90));
  ok("続けて正解した日数ぶんの間隔に直す", fx.after.t0.reps === 1 && fx.after.t0.interval === 1 && fx.after.t1.reps === 2 && fx.after.t1.interval === 3, [fx.after.t0, fx.after.t1]);
  ok("金、スキップ、正しい問題は変えない", fx.keep); ok("コイン、街、成績、苦手は変わらない", fx.same); ok("直した後の表示", /見つかりませんでした/.test(fx.t2) && /2問は、1\/16まで/.test(fx.t2), fx.t2.slice(0, 120));
  ok("同期しても直した方が残る", fx.m.join() === "1,1", fx.m); ok("元に戻す（答えた問題はそのまま）", fx.t1same && fx.un.join() === "5,65.8,true" && /1問の復習日を元に/.test(fx.again), fx.un); ok("戻した方が同期でも残る", fx.back === 5);
  if (SHOT) { await p.evaluate(() => { progress.t1 = Object.assign({}, progress.t0, {g: 2}); render("settings"); document.querySelector("#srsfix details").open = true; document.querySelector("#boot")?.remove(); }); await p.waitForTimeout(200); await p.locator("#srsfix").screenshot({path: path.join(SHOT, "延びすぎた復習.png")}); }
  await p.context().close();

  // ---- バックアップ（フォルダがある端末） ----
  const files = () => p.evaluate(async () => { const h = await (await navigator.storage.getDirectory()).getDirectoryHandle("バックアップ", {create: true}), a = []; for await (const [n, f] of h.entries()) a.push([n, await (await f.getFile()).text()]); return a; });
  const ask = () => p.evaluate(() => { const c = document.querySelector("#bkask"); return c ? c.querySelector("p").textContent : ""; });
  const open = async (t) => { if (t) await at(p, t); await p.reload(); await p.evaluate(() => { const e = document.querySelector("#boot"); if (e) e.click(); }); await p.clock.runFor(3000); await p.waitForTimeout(250); };
  const press = async (t) => { await p.evaluate((t) => [...document.querySelectorAll("#bkask button")].find((x) => x.textContent === t).click(), t); await p.waitForTimeout(300); };
  p = await dev(day(10, "21:00")); await open();
  ok("保存先が未定ならお知らせ", /保存先のフォルダを決めると/.test(await ask()), await ask());
  await press("保存する"); let f = await files(); ok("選んで保存", f.length === 1 && /保存しました/.test(await ask()), await ask());
  ok("キーとトークンは入らない", JSON.parse(f[0][1])._backup === 1 && !/DUMMY/.test(f[0][1]));
  await open(day(10, "23:00")); ok("同じ日は保存しない", (await files()).length === 1 && !await ask());
  await open(day(11, "07:00")); f = await files(); ok("次の日に開くと自動で保存（選ぶ画面なし）", f.length === 2 && !await ask() && await p.evaluate(() => window.__picks === 0), f.map((x) => x[0]));
  await open(day(11, "09:00")); ok("1日1回だけ", (await files()).length === 2);
  await at(p, day(12, "07:00")); await p.evaluate(() => Promise.all([bkOnce(), bkOnce()])); ok("同時に2回動いても1つ", (await files()).length === 3);
  const deny = (q, r) => p.context().addInitScript(([q, r]) => { FileSystemHandle.prototype.queryPermission = async () => window.__q || q; FileSystemHandle.prototype.requestPermission = async () => { window.__asked = 1; if (r === "granted") window.__q = r; return r; }; }, [q, r]);
  await deny("prompt", "granted"); await open(day(13, "07:00"));
  ok("許可が切れていたら、勝手に聞かずお知らせ", /許可が要ります/.test(await ask()) && (await files()).length === 3 && !await p.evaluate(() => window.__asked), await ask());
  if (SHOT) await p.screenshot({path: path.join(SHOT, "お知らせ_PC.png")});
  await press("あとで"); await open(day(13, "12:00")); ok("あとで: その日は出ない", !await ask());
  await open(day(14, "07:00")); ok("次の日にまた出る", /許可が要ります/.test(await ask())); await press("保存する"); ok("押すと許可を聞いて保存", (await files()).length === 4 && /保存しました/.test(await ask()));
  await p.evaluate(() => { _setSec = "sync"; setNav("settings"); render("settings"); }); await p.waitForTimeout(200); if (SHOT) await p.locator(".bkdest").screenshot({path: path.join(SHOT, "設定_PC.png")});
  ok("設定に前回の保存", /「バックアップ」フォルダ（前回の保存/.test(await p.locator(".bkdest p").first().textContent()));
  await p.locator(".bkdest input[type=checkbox]").uncheck(); await open(day(20, "07:00")); ok("止めると保存もお知らせもしない", (await files()).length === 4 && !await ask());
  await p.context().close();

  // ---- フォルダを決められない端末 ----
  p = await dev(day(1, "21:00"), "ip"); await open(); ok("iPhone: 記録がなければお知らせ", /まだバックアップの記録がありません/.test(await ask()), await ask());
  if (SHOT) await p.screenshot({path: path.join(SHOT, "お知らせ_iPhone.png")});
  ok("横にはみ出さない", await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await p.evaluate(() => { window.__abort = 1; }); await press("保存する"); ok("途中でやめると記録しない", /保存していません/.test(await ask()) && await p.evaluate(() => !bkLast()));
  await p.evaluate(() => { window.__abort = 0; }); await press("保存する"); ok("共有すると記録", await p.evaluate(() => !!window.__shared && bkLast().by === "share"));
  await open(day(7, "23:00")); ok("6日では出ない", !await ask()); await open(day(8, "07:00")); ok("7日たつと出る", /7日たちました/.test(await ask()), await ask());
  await press("あとで"); await open(day(10, "23:00")); ok("あとで: 2日後は出ない", !await ask()); await open(day(11, "07:00")); ok("3日後にまた出る", /10日たちました/.test(await ask()));
  await p.context().close();
  // 何も入っていない端末
  p = await dev(day(1, "21:00"), "ip", {dq_userq_v1: []}); await open(); ok("問題も成績もなければ出さない", !await ask()); await p.context().close();
  await b.close(); sv.close(); console.log(ng ? "NG " + ng : "OK"); process.exit(ng ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
