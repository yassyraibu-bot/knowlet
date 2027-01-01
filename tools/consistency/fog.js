// 霧の中の名所の検査（v147、順は v156）。架空の問題と記録だけを使い、見つけるまで名前が出ないこと、見つかる順、途中で閉じたとき、月替わり、前から使っている人、ゲスト、管理者の下見を調べる。
// 使い方: node tools/consistency/fog.js   （Playwright が必要。通信はすべて止める。約20秒）。SHOT=フォルダ を付けると場面の絵も残す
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
  const end = async (p) => { await p.keyboard.press("Escape"); await p.waitForSelector("#find .fin .b"); const t = await p.evaluate(() => document.querySelector("#find .fin").innerText); await p.click("#find .fin .b:last-child"); await p.waitForTimeout(50); return t; };
  /* 画面の文をすべて集める。ok に書いた番号のほかの名所の名前が出ていたら返す。下見の折りたたみは別に調べる */
  const leaks = (p, ok) => p.evaluate((ok) => {
    const W = {1: /噴水|泉守り/, 9: /お店|店主/, gd: /ギルド|依頼板/, 2: /時計塔/, 3: /石工|(?<!石)橋/, 4: /図書館|司書/, 5: /観覧車/, 6: /城/, 7: /灯台/, 8: /遊技場|梟ノ刻|花火/}, out = [], T = [], un = () => { for (let i = 0; i < 4; i++) document.querySelectorAll("#main .foldh[aria-expanded=false]").forEach((x) => x.click()); document.querySelectorAll("#main details").forEach((x) => { x.open = true; }); };
    const attr = (r) => [...r.querySelectorAll("[aria-label],[alt],[title],[placeholder]")].map((e) => ["aria-label", "alt", "title", "placeholder"].map((a) => e.getAttribute(a) || "").join(" ")).join(" ");
    const add = (n, r) => T.push([n, r.textContent + " " + attr(r)]);
    for (const v of ["home", "stats", "settings", "manage"]) { render(v); un(); add(v, document.querySelector("#main")); } render("home");
    openMarkRoad(); add("道", [...document.querySelectorAll(".modal")].pop()); document.querySelectorAll(".modal").forEach((e) => e.remove());
    if (!isGuest()) { openCoinMenu(); const c = document.querySelector("#cm").cloneNode(true); c.querySelectorAll(".peek").forEach((e) => e.remove()); add("コインの一覧", c); document.querySelector("#cm").remove(); }
    for (const [n, t] of T) for (const k in W) if (!ok.map(String).includes(k)) { const m = W[k].exec(t); if (m) out.push(n + ": " + t.slice(Math.max(0, m.index - 12), m.index + 14)); }
    return out; }, ok);

  /* 初めて使う人: 1日ずつ見つかる */
  const fresh = async () => {
    const p = await open("2030-01-01"); eq("最初は何も見つけていない", [await known(p), await label(p), await p.evaluate(() => [canPeek(), bought("fd0")])], [[], null, [false, 0]]); eq("最初に名前が出ない", await leaks(p, []), []);
    eq("最初の手がかり", await p.evaluate(() => document.querySelector(".road .rm").innerText.includes(FOG[1].c)), true); eq("街の霧", await p.evaluate(() => document.querySelectorAll(".cityfog").length), 1); await shot(p, "home0"); await p.evaluate(() => openCoinMenu()); eq("下見は出さない", await p.$("#cm .peek"), null); await shot(p, "coin0"); await p.evaluate(() => document.querySelector("#cm").remove());
    await build(p, D(1, [1])); await shown(p); eq("見つかる途中は印がない", await known(p), []); await p.reload(); await shown(p); await shot(p, "find1"); const t = await end(p); eq("噴水だけ", [/噴水/.test(t), /お店/.test(t), /まで入れます/.test(t), /消え|残/.test(t)], [true, false, true, false]); eq("1日目", await known(p), [1]); eq("1日目は続かない", await shown(p, false), false); eq("お知らせは重ねない", await p.evaluate(() => newPlaces().length), 0); eq("1日目の後に名前が出ない", await leaks(p, [1]), []); await shot(p, "home1");
    await at(p, "2030-01-02"); await build(p, D(1, [2])); await shown(p); eq("2日目はお店", /お店[\s\S]*いつでも入れます/.test(await end(p)), true); eq("ギルドの行はまだない", await p.evaluate(() => !!document.querySelector(".road .rg")), false); eq("2日目の後に名前が出ない", await leaks(p, [1, 9]), []);
    await at(p, "2030-01-03"); await build(p, D(1, [3])); await shown(p); eq("時計塔", /時計塔/.test(await end(p)), true); await p.waitForSelector("#story"); eq("続けて物語の3日目", await p.evaluate(() => /漁師の、トマ/.test(document.querySelector("#story").innerText)), true); await p.keyboard.press("Escape"); await p.waitForTimeout(100);
    /* 街に残す条件を先に満たしても、見つけるまでは出さない */
    await p.evaluate(() => { for (let i = 0; i < 40; i++) progress["t" + i] = {seen: 2, correct: 2, wrong: 0, g: 2}; saveProgress(); }); eq("条件の知らせは見つけてから", await p.evaluate(() => [checkMarks().filter((n) => !knownArt(n)), PLACES.filter((P) => !placeKnown(P) && placeState(P, monthRoad()).seen).length]), [[], 0]);
    /* 翌月。見つけた名所の名前は残る */
    await at(p, "2030-02-20"); await p.evaluate(() => { _stOn = true; }); eq("翌月も見つけたまま", await known(p), [1, 9, 2]); eq("翌月に新しい名前が出ない", await leaks(p, [1, 9, 2]), []); eq("翌月のお店は、達成0日でも入れるが、開いた数とお知らせには入れず、気球の印も付けない", await p.evaluate(() => { const S = placeState(PLACES[0], monthRoad()), m = document.querySelector("#main").innerText; return [S.open, S.any, S.hint, newPlaces().length, /お店が開きました/.test(m), placeState(PLACES[0], {n: 0, left: 0, end: 1}).open]; }), [true, true, "いつでも入れます", 0, false, false]); eq("翌月は名前で案内する", await p.evaluate(() => { const r = [...document.querySelectorAll(".road .rm")][0].innerText; return /噴水|お店/.test(r); }), true); await shot(p, "home_feb");
    await p.evaluate(() => { _stOn = false; resetAll(); }); eq("最初からで霧に戻る", await known(p), []); await p.evaluate(() => undoReset()); eq("取り消すと戻る", await known(p), [1, 9, 2]); eq("日ごとの順", await p.evaluate(() => fogPlaces().map((P) => [P.name, P.need])), [["噴水", 1], ["お店", 2], ["時計塔", 3], ["灯台", 5], ["橋", 6], ["冒険者ギルド", 8], ["図書館", 9], ["観覧車", 12], ["城", 18], ["遊技場", 25]]); await p.context().close();
  };
  /* 前から使っている人。開いている所だけ見つけた扱い、下見は入 */
  const old = async () => {
    const p = await open("2030-01-20", {store: {dq_citybyu_v1: {u1: city(D(1, [1, 2, 3, 4, 5, 6, 7]))}, dq_coinbyu_v1: {u1: {d: {}, g: {}, p: Object.fromEntries(["sv0", "svd1", "svd2", "svd3", "svd4", "svd5", "svd6", "svd7", "sv2"].map((a, i) => ["aaaaaaa" + i, {t: 1 + i, c: 0, w: 0, a}]))}}}}); eq("開いている所は見つけた扱い", await known(p), [1, 9, 2, 7, 3, "gd"]); eq("場面は出ない", await shown(p, false), false); eq("使っていた人にも名前が出ない", await leaks(p, [1, 9, 2, 7, 3, "gd"]), []);
    await p.evaluate(() => openCoinMenu()); eq("下見は閉じている", await p.evaluate(() => { const d = document.querySelector("#cm .peek"); return d && [d.open, [...d.querySelectorAll(".pk span")].map((e) => e.textContent)]; }), [false, ["図書館", "観覧車", "城", "遊技場"]]); await p.click("#cm .peek summary"); await shot(p, "coin_old"); await p.click("#cm .pk .try"); await p.waitForTimeout(1200); eq("試しに入っても見つけたことにしない", [await known(p), await p.evaluate(() => !!document.querySelector(".pl9"))], [[1, 9, 2, 7, 3, "gd"], true]); await p.reload(); await p.waitForFunction(() => document.querySelector("#main").children.length > 0);
    await p.evaluate(() => { render("settings"); document.querySelector("#set_peek input").click(); }); eq("下見を切る", await p.evaluate(() => { render("home"); openCoinMenu(); const r = [canPeek(), !!document.querySelector("#cm .peek")]; document.querySelector("#cm").remove(); return r; }), [false, false]);
    eq("お店の棚", await p.evaluate(() => [shopGoods().map((i) => i.id).filter((x) => ["card", "fire", "owl"].includes(x)), goodsText()]), [[], "今ある品は、すべてそろいました"]);
    /* 2日分が一度に届いた: 図書館のあとに何も続かない。同期先の印と合わせても1回 */
    await build(p, D(1, [8, 9])); await shown(p); eq("図書館", /図書館/.test(await end(p)), true); eq("図書館のあとは続かない", await shown(p, false), false); eq("同期しても1回", await p.evaluate(() => { coinByU[currentUser] = mergeCoin(coinsOf(currentUser), {d: {}, g: {}, p: {zzzzzzzz: {t: 5, c: 0, w: 0, a: "fd4"}}}); return findNext(); }), null); await p.context().close();
  };
  /* 管理者でない人、ゲスト、絵が届かないとき、答えた後のお知らせ */
  const others = async () => {
    const two = [{id: "u1", name: "検査用", pin: "", leader: true}, {id: "u2", name: "検査用2", pin: "", leader: false}], c7 = city(D(1, [1, 2, 3, 4, 5, 6, 7]));
    const m = await open("2030-01-20", {store: {dq_users_v1: two, dq_curuser_v1: "u2", dq_citybyu_v1: {u2: c7}}}); eq("管理者でない人に下見は出ない", await m.evaluate(() => { const r = [canPeek()]; openCoinMenu(); r.push(!!document.querySelector("#cm .peek")); document.querySelector("#cm").remove(); render("settings"); r.push(!!document.querySelector("#set_peek")); return r; }), [false, false, false]); await m.context().close();
    const g = await open("2030-01-09", {store: {dq_guest: "1"}}); eq("ゲストに名前が出ない", await g.evaluate(() => isGuest()), true); eq("ゲストの画面", await leaks(g, []), []); await g.context().close();
    const o = await open("2030-01-01", {block: /town\/hd_/}); await build(o, D(1, [1])); await o.waitForFunction(() => knownArt(1) || document.querySelector("#find"), null, {timeout: 9000}); eq("絵が届かなければ、ふつうのお知らせ", await o.evaluate(() => [!!document.querySelector("#find"), _fdOn, /噴水.*が開きました/.test(document.querySelector("#main").innerText)]), [false, false, true]); await o.context().close();
    const q = await open("2030-01-01", {store: {dq_settings_v1: {dailyGoal: 1}}}); await q.evaluate(() => startQuiz(poolFromFilter().slice(0, 1))); await q.waitForTimeout(200); await q.evaluate(() => { [...document.querySelectorAll("#main button")].find((x) => /あ\d+/.test(x.textContent)).click(); }); await q.waitForTimeout(300); const t = await q.evaluate(() => document.querySelector("#main").innerText); eq("答えた後のお知らせ", [/次の場所に届きました/.test(t), /噴水|お店/.test(t)], [true, false]); await shot(q, "lit"); await q.context().close();
  };
  /* どの場所の場面も、動きのある設定で最後まで進み、はみ出さない */
  const play = (w, h, arts) => async () => {
    const p = await open("2030-01-26", {w, h, move: true}); await p.evaluate(() => { clearTimeout(_stTm); window.storyTick = () => {}; }); await build(p, D(1, Array.from({length: 25}, (_, i) => i + 1)));
    for (const a of arts) { await p.evaluate((a) => { openFind(fogPlaces().find((P) => String(P.art) === a)); }, a); await shown(p); let n = 0;
      for (; n < 12 && !(await p.$("#find .fin .b")); n++) { await p.waitForTimeout(SHOT ? 1700 : 520); await shot(p, `f${a}_${w}_${n}`); eq("場面" + a + "のはみ出し", await p.evaluate(() => { const e = document.querySelector("#find"); return e.scrollWidth <= innerWidth && [...e.querySelectorAll(".cap p,.bar,.fin p")].every((q) => { const r = q.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1; }); }), true); await p.evaluate(() => document.querySelector("#find .stg").click()); }
      eq("場面" + a + "が終わる", n < 12, true); await p.waitForTimeout(SHOT ? 900 : 30); await shot(p, `f${a}_${w}_end`); await p.click("#find .fin .b:last-child"); eq("場面" + a + "の後", await p.evaluate((a) => [!document.querySelector("#find"), knownArt(a), _fdOn], a), [true, true, false]); }
    await p.context().close();
  };
  await Promise.all([fresh(), old(), others(), play(390, 844, ["1", "gd", "2", "3", "4"])(), play(1280, 800, ["9", "5", "6", "7", "8"])()].map((q) => q.catch((e) => { ng++; console.log("NG " + e.stack.slice(0, 700)); })));
  await b.close(); sv.close(); console.log(ng ? `NG ${ng}件` : "OK"); process.exit(ng ? 1 : 0);
})();
