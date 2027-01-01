// 物語の場面（予兆、街が消える日、月替わり）の検査。架空の問題と記録だけを使い、時計を進めて確かめる。通信はすべて止める。
// 使い方: node tools/consistency/story.js   （Playwright が必要。約40秒）。SHOT=フォルダ を付けると場面の絵も残す
const {chromium} = require("playwright"), http = require("http"), fs = require("fs"), path = require("path");
const ROOT = path.resolve(process.env.APP_DIR || path.join(__dirname, "../..")), SHOT = process.env.SHOT, MIME = {html: "text/html", js: "text/javascript", webp: "image/webp", png: "image/png", mp3: "audio/mpeg", woff2: "font/woff2"};
const qs = Array.from({length: 60}, (_, i) => ({id: "t" + i, type: "mc", difficulty: 1 + (i % 3), category: ["分野" + (i % 8)], genre: "架空の科目A", author: "ai", explanation: "説明" + i, updatedAt: 1000 + i, question: `架空の問題${i}はどれですか`, choices: ["あ" + i, "い" + i, "う" + i, "え" + i], answer: 0}));
let ng = 0; const eq = (what, a, b) => { const x = JSON.stringify(a), y = JSON.stringify(b); if (x !== y) { ng++; console.log(`NG ${what}: ${x}（正しくは ${y}）`); } };
(async () => {
  const sv = http.createServer((q, s) => fs.readFile(path.join(ROOT, path.normalize(decodeURIComponent(q.url.split("?")[0]))), (e, d) => { s.writeHead(e ? 404 : 200, {"content-type": MIME[q.url.split("?")[0].split(".").pop()] || "application/octet-stream"}); s.end(e ? "" : d); }));
  await new Promise((r) => sv.listen(0, "127.0.0.1", r));
  const url = `http://127.0.0.1:${sv.address().port}/index.html`, b = await chromium.launch({args: ["--autoplay-policy=no-user-gesture-required"]}), J = (d, h = 9) => `${d}T${String(h).padStart(2, "0")}:00:00+09:00`;
  const open = async (day, o = {}) => {
    const c = await b.newContext({viewport: {width: o.w || 390, height: o.h || 844}, locale: "ja-JP", timezoneId: "Asia/Tokyo", reducedMotion: o.move ? "no-preference" : "reduce", serviceWorkers: "block"}); await c.route(/^https:/, (r) => r.abort());
    await c.addInitScript((s) => { for (const k in s) if (localStorage.getItem(k) === null) localStorage.setItem(k, typeof s[k] === "string" ? s[k] : JSON.stringify(s[k])); }, Object.assign({dq_userq_v1: qs, dq_genres_v1: ["架空の科目A"], dq_curgenre_v1: "架空の科目A", dq_users_v1: [{id: "u1", name: "検査用", pin: "", leader: true}], dq_curuser_v1: "u1"}, o.store));
    const p = await c.newPage(); p.setDefaultTimeout(9000); p.on("pageerror", (e) => { ng++; console.log("NG エラー: " + e.message); }); p.on("dialog", (d) => d.accept());
    await p.clock.setSystemTime(new Date(J(day))); await p.goto(url); await p.waitForFunction(() => document.querySelector("#main").children.length > 0 && !document.getElementById("boot")); return p;
  };
  /* days（20300105 の形）に、建物が建った記録を足して、出題画面を描き直す */
  const build = (p, days) => p.evaluate((days) => { const gl = cityByU[currentUser] || (cityByU[currentUser] = {}); days.forEach((d, j) => { let s = ""; for (let i = 0; i < 10 + j % 4 * 5; i++) s += qMark("t" + ((d * 7 + i) % 60)) + String.fromCharCode(97 + (j % 5) * 3 + i % 3); gl[d] = {b: s, ok: 1, l: 1 + j % 5}; }); fogPlaces().forEach((P) => foundPut(P.art, Date.now())); saveCity(); render("home"); }, days); // 名所はどれも見つけた後とする（見つかる場面は fog.js で調べる）
  const at = async (p, day, h) => { await p.clock.setSystemTime(new Date(J(day, h))); await p.evaluate(() => render("home")); };
  const kind = (p) => p.evaluate(() => { const j = storyNext(); return j && [j.k, j.base, j.until]; });
  const shown = async (p, want = true) => { if (want) { await p.waitForSelector("#story", {timeout: 8000}); return true; } await p.waitForTimeout(1600); return !!(await p.$("#story")); };
  /* 学習、街、コイン、名所の記録。物語の「見た」印だけを除く */
  const rec = (p) => p.evaluate(() => { const c = JSON.parse(JSON.stringify(coinsOf(currentUser))); for (const k in c.p) if (/^st/.test(c.p[k].a)) { if (c.p[k].c || c.p[k].w) c.bad = 1; delete c.p[k]; } return JSON.stringify([progress, history, cityByU[currentUser], c, myMarks(), coinBalance(), payDue().sum, gdState().xp, streakInfo().run]); });
  const marks = (p) => p.evaluate(() => Object.values(coinsOf(currentUser).p).map((v) => v.a).filter((a) => /^st/.test(a)).sort());
  const text = (p) => p.evaluate(() => document.querySelector("#story").innerText), skip = (p) => p.evaluate(() => [...document.querySelectorAll("#story button")].find((x) => x.textContent === "とばす").click()), home = async (p) => { await p.click("#story .fin button"); await p.waitForTimeout(50); };
  const words = (p) => p.evaluate(() => { document.querySelectorAll(".fold .foldh[aria-expanded=false]").forEach((x) => x.click()); document.querySelectorAll(".fold .foldh[aria-expanded=false]").forEach((x) => x.click()); let t = document.querySelector("#main").textContent; openMarkRoad(); t += [...document.querySelectorAll(".modal")].pop().textContent; document.querySelectorAll(".modal").forEach((e) => e.remove()); render("settings"); t += [...document.querySelectorAll("#main .card")].find((x) => /使い方メモ/.test(x.textContent)).textContent; render("home"); return [/街から消え|月が変わ|街に残る名所|毎月1日に閉まり|月末に閉まり/.test(t), /まで入れます/.test(t)]; });
  const D = (m, a) => a.map((d) => 20300000 + m * 100 + d);

  /* ふつうの流れ: 3日目、7棟の次の日、初めての月替わり、その次 */
  const main = async () => {
    const p = await open("2030-01-02"); await build(p, D(1, [1, 2])); eq("2日目は何もない", [await kind(p), await shown(p, false)], [null, false]);
    eq("見るまで、街が消えると書かない", await words(p), [false, true]);
    await at(p, "2030-01-03"); await build(p, D(1, [3])); const r0 = await rec(p); await shown(p); eq("3日目は予兆", [await kind(p), /ねじを巻いた/.test(await text(p))], [["omen", 20300100, 20300103], true]);
    await skip(p); await p.waitForTimeout(100); eq("予兆の印", [await marks(p), await p.$("#story")], [["st1"], null]); eq("予兆で記録が変わらない", await rec(p) === r0, true); eq("同じ日に2つ目は出ない", await shown(p, false), false);
    await at(p, "2030-01-07"); await build(p, D(1, [4, 5, 6, 7])); eq("7棟目の日はまだ", [await kind(p), await shown(p, false)], [null, false]); eq("7棟でも、まだ書かない", await words(p), [false, true]);
    await at(p, "2030-01-08", 7); const r1 = await rec(p); await shown(p); eq("次の日に街が消える", [await kind(p), /7つ目の建物/.test(await text(p))], [["week", 20300100, 20300107], true]);
    /* 途中で閉じて開き直すと、残っているものの画面から */
    eq("途中ではまだ印がない", await marks(p), ["st1"]); await p.reload(); await p.waitForSelector("#story .bag dl", {timeout: 9000}); const t1 = await text(p); eq("開き直すと残ったものから", [/覚えたことは、消えなかった/.test(t1), /すべてそのまま残っています/.test(t1), /連続日数/.test(t1)], [true, true, true]);
    eq("7棟の印", await marks(p), ["st1", "st2"]); await skip(p); await p.waitForSelector("#story .fin button"); eq("章の名前", /第一章[\s\S]*消えた七日/.test(await text(p)), true); await home(p); eq("7棟の後も記録と街は同じ", [await rec(p) === r1, await p.evaluate(() => monthRoad().n), await p.$("#story")], [true, 7, null]);
    eq("見た後は書く", await words(p), [true, true]); eq("もう出ない", await shown(p, false), false);
    await at(p, "2030-01-31", 22); await build(p, D(1, [9, 10, 31])); eq("月末の夜はまだ", await kind(p), null); await at(p, "2030-02-01", 7); const r2 = await rec(p); await shown(p); eq("月替わりは第二章", await kind(p), ["second", 20300100, 20300131]); await skip(p); await p.waitForSelector("#story .bag dl"); await skip(p); await p.waitForSelector("#story .fin button"); eq("第二章の名前", /二度目の朝/.test(await text(p)), true); await home(p); eq("第二章の印と記録", [await marks(p), await rec(p) === r2], [["st1", "st2", "st3", "stm203001"], true]);
    /* 何か月も空いたときは、最後に建てた月で1回だけ */
    await build(p, D(2, [1, 2])); await at(p, "2030-06-10"); await shown(p); eq("空いた月は1回だけ、短く", await kind(p), ["short", 20300200, 20300231]); await skip(p); await p.waitForTimeout(100); eq("短い場面のあと", [await kind(p), (await marks(p)).length, await p.$("#story")], [null, 5, null]);
    /* 物語の記録から、もう一度見る */
    eq("物語の記録", await p.evaluate(() => storySeen().map((j) => [j.k, j.base])), [["omen", 20300100], ["week", 20300100], ["second", 20300100]]);
    const m0 = await marks(p); await p.evaluate(() => { document.querySelector(".strow button") || [...document.querySelectorAll(".foldh")].find((x) => /物語の記録/.test(x.textContent)).click(); document.querySelectorAll(".strow button")[1].click(); }); await shown(p); eq("もう一度見る", /7つ目の建物/.test(await text(p)), true); await p.keyboard.press("Escape"); await p.waitForSelector("#story .bag dl"); await p.keyboard.press("Escape"); await home(p); eq("もう一度見ても印は増えない", await marks(p), m0);
    /* リセットと取り消し */
    await p.evaluate(() => resetAll()); eq("最初からで消える", [await marks(p), await p.evaluate(() => storyTold())], [[], false]); await p.evaluate(() => undoReset()); eq("取り消すと戻る", await marks(p), m0); await p.context().close();
  };
  /* 7棟になる前に月が変わった。2棟以下なら出さない */
  const early = async () => {
    const p = await open("2030-01-03"); await build(p, D(1, [1, 2, 3])); await shown(p); await skip(p); await build(p, D(1, [20])); await at(p, "2030-02-01"); await shown(p); eq("7棟の前の月替わり", await kind(p), ["first", 20300100, 20300131]); await skip(p); await p.waitForSelector("#story .bag dl"); eq("戻らない月の文", /前の月/.test(await text(p)), true); await skip(p); await home(p); eq("第一章と月の印", await marks(p), ["st1", "st2", "stm203001"]);
    await build(p, D(2, [1, 2, 3, 4, 5, 6, 7])); await at(p, "2030-02-09"); eq("2月の7棟では出ない", await kind(p), null); await at(p, "2030-03-01"); eq("次の月替わりは第二章", (await kind(p))[0], "second"); eq("記録は2章", await p.evaluate(() => storySeen().map((j) => [j.k, j.base])), [["omen", 20300100], ["first", 20300100]]); await p.context().close();
    const q = await open("2030-01-05"); await build(q, D(1, [1, 2])); await at(q, "2030-02-01"); eq("2棟では出ない", [await kind(q), await shown(q, false)], [null, false]); await build(q, D(2, [1, 2])); eq("翌月は数え直し", await kind(q), null); await q.context().close();
  };
  /* すでに長く使っている人、2台、ゲスト、ほかの画面が開いているとき */
  const others = async () => {
    const p = await open("2030-01-20"); await build(p, D(1, [1, 2, 3, 4, 5, 6, 7, 8, 9]).concat([20291201, 20291202, 20291203, 20291204, 20291205, 20291206, 20291207])); eq("使っていた人も予兆から", (await kind(p))[0], "omen"); await shown(p); await skip(p); eq("同じ日に続けて出ない", await kind(p), null); await at(p, "2030-01-21"); eq("次の日に第一章", await kind(p), ["week", 20300100, 20300109]);
    const s = await p.evaluate(() => JSON.stringify(coinsOf(currentUser))); eq("古い同期先の記録と合わせても1回", await p.evaluate((s) => { const a = mergeCoin(JSON.parse(s), {d: {}, g: {}, p: {zzzzzzzz: {t: Date.now() - 5e7, c: 0, w: 0, a: "st2"}}}); coinByU[currentUser] = a; return storyNext(); }, s), null); await p.context().close();
    const g = await open("2030-01-09", {store: {dq_guest: "1", dq_citybyu_v1: {}}}); eq("ゲストには出ない", await g.evaluate(() => { cityByU[currentUser] = {}; for (let d = 20300101; d < 20300109; d++) cityByU[currentUser][d] = {b: "", ok: 1, l: 1}; return [storyNext(), storyTold()]; }), [null, true]); await g.context().close();
    const m = await open("2030-01-03"); await m.evaluate(() => openMarkRoad()); await build(m, D(1, [1, 2, 3])); eq("説明を開いている間は待つ", await shown(m, false), false); await m.evaluate(() => document.querySelectorAll(".modal").forEach((e) => e.remove())); await shown(m); await m.context().close();
    const o = await open("2030-01-03"); await o.route(/st_tsugo/, (r) => r.abort()); await build(o, D(1, [1, 2, 3])); await o.waitForTimeout(3500); eq("絵が届かなければ始めない", [await o.$("#story"), await marks(o), await o.evaluate(() => _stOn)], [null, [], false]); await o.context().close();
  };
  /* 動きのある設定で、場面を最後まで描けること。画面からはみ出さないこと */
  const play = (w, h, kinds) => async () => {
    const p = await open("2030-01-02", {w, h, move: true}); await p.evaluate(() => { clearTimeout(_stTm); window.storyTick = () => {}; }); await p.evaluate(() => { for (let i = 0; i < 34; i++) progress["t" + i] = {seen: 2, correct: 2, wrong: 0, g: 2}; for (let d = 20300101; d < 20300118; d++) coinsOf(currentUser).g[d] = "****"; }); await build(p, D(1, [1, 2, 3, 5, 6, 7, 8, 9, 12, 14, 15, 17])); await p.clock.setSystemTime(new Date(J("2030-02-01")));
    for (const [k, until] of kinds) { await p.evaluate(([k, until]) => { openStory({k: k, base: 20300100, until: until, day: k === "week" ? until + 1 : 0}, true); }, [k, until]); await shown(p); let n = 0;
      for (; n < 30 && !(await p.$("#story .fin button")) && (await p.$("#story")); n++) { await p.waitForTimeout(SHOT ? 1500 : 560); if (SHOT && await p.$("#story")) await p.screenshot({path: path.join(SHOT, `${k}_${w}_${String(n).padStart(2, "0")}.png`)}); eq(k + "のはみ出し", await p.evaluate(() => { const e = document.querySelector("#story"); return !e || e.scrollWidth <= innerWidth && [...e.querySelectorAll(".cap p,.bag p,.bag dl,.bar")].every((q) => { const r = q.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1; }); }), true); await p.evaluate(() => { const e = document.querySelector("#story .stg"); if (e) e.click(); }); }
      eq(k + "が最後まで進む", n < 30, true); if (await p.$("#story .fin button")) await home(p); eq(k + "が閉じる", await p.$("#story"), null); }
    await p.context().close();
  };
  await Promise.all([main(), early(), others(), play(390, 844, [["omen", 20300103], ["week", 20300108], ["short", 20300131]])(), play(1280, 800, [["second", 20300131], ["first", 20300131]])()].map((q) => q.catch((e) => { ng++; console.log("NG " + e.stack.slice(0, 600)); })));
  await b.close(); sv.close(); console.log(ng ? `NG ${ng}件` : "OK"); process.exit(ng ? 1 : 0);
})();
