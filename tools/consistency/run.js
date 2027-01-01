// 画面どうしの食い違いを探す検査。架空の問題と成績をいくつもの組み合わせで作り、実際の画面に出た文字と数を突き合わせる。
// 使い方: node tools/consistency/run.js [組み合わせの数=12]   （Playwright が必要。通信はすべて止める）
// 別のフォルダのアプリを調べるときは、環境変数 APP_DIR にそのフォルダを入れる。
const {chromium} = require("playwright"), http = require("http"), fs = require("fs"), path = require("path");
const ROOT = path.resolve(process.env.APP_DIR || path.join(__dirname, "../..")), N = +process.argv[2] || 12;
const MIME = {html: "text/html", js: "text/javascript", webp: "image/webp", png: "image/png", webmanifest: "application/json"};

// 毎回同じ並びになる乱数
const rand = (s) => () => { s = (s * 16807) % 2147483647; return s / 2147483647; };

function questions(R) {
  const out = [];
  for (let i = 0; i < 90; i++) {
    const g = i % 3 ? "架空の科目A" : "架空の科目B", mc = i % 5 !== 4;
    out.push(Object.assign({id: "t" + i, type: mc ? "mc" : "fill", difficulty: 1 + (i % 3), category: ["分野" + (i % 4)], genre: g, author: "ai", explanation: "説明" + i, updatedAt: 1000 + i},
      mc ? {question: `架空の問題${i}はどれですか`, choices: ["あ" + i, "い" + i, "う" + i, "え" + i], answer: 0} : {question: `架空の文${i}は ___ です`, answer: ["答" + i]}));
  }
  out.slice(0, 5).forEach((q, i) => out.push(Object.assign({}, q, {id: "old" + i, updatedAt: 1}))); // 同じ問題の古い版
  out.push(Object.assign({}, out[7], {id: "wait", question: "承認を待っている問題ですか", author: "u1", approval: "pending"}));
  return out;
}

// ブラウザの中で動く。今の状態で全部の画面を開き、食い違いを文で返す
function look() {
  const bad = [], $a = (q, r) => [...(r || document).querySelectorAll(q)], tx = (e) => (e ? e.innerText.replace(/\s+/g, " ").trim() : ""), num = (re, t) => { const m = re.exec(t); return m ? +m[1].replace(/,/g, "") : null; };
  const same = (what, o) => { const v = Object.entries(o).filter(([, x]) => x !== null && x !== undefined); if (new Set(v.map(([, x]) => String(x))).size > 1) bad.push(what + ": " + v.map(([k, x]) => k + "=" + x).join("、")); };
  const open = () => { for (let i = 0, n; i < 3 && (n = $a("#main .foldh[aria-expanded=false]")).length; i++) n.forEach((b) => b.click()); };
  setNav("home"); renderHome(); open();
  // 1日の目標
  const day = tx(document.querySelector("#main .today")), rm = tx(document.querySelector(".road .rm")), done = /達成しました/.test(day);
  const rest = (t) => (/今日の分は達成しました/.test(t) ? 0 : num(/今日の分は、?あと ?(\d+) ?問/, t));
  if (findNext()) openMarkRoad(); else $a(".road .rm")[0].click(); /* 灯りが届いているときは、押すと場面が始まる */ const mr = tx(document.querySelector(".roadinfo")), rows = {}; $a(".rlist>div").forEach((d) => { rows[d.querySelector("b").textContent] = {c: d.className, t: tx(d.querySelector("em"))}; }); $a(".modal").forEach((x) => x.remove());
  $a(".road .rt")[0].click(); const tr = tx(document.querySelector(".roadinfo")); $a(".modal").forEach((x) => x.remove());
  openCoinMenu(); const cm = {}, cmT = tx(document.querySelector("#cm")); $a("#cm .card").forEach((c) => { const e = c.querySelector(".n b"); cm[c.querySelector("strong").textContent] = c.classList.contains("on") ? "まで入れます" : e ? tx(e) : ""; });
  const coin = {右上: tx(document.querySelector("#walNow b")).replace(/\D/g, ""), 一覧: tx(document.querySelector("#cm .tx b")).replace(/\D/g, "")}; $a("#cm").forEach((x) => x.remove());
  same("今日の目標まであと何問", {出題画面: done ? 0 : num(/あと ?(\d+) ?問で目標/, day) ?? num(/\/ ?(\d+)問/, day), 次の名所: rest(rm), 名所の開き方: rest(mr), 建物の育て方: /今日の目標を達成した/.test(tr) ? 0 : num(/今日の目標まで、あと(\d+)問/, tr), コインの一覧: rest(cmT)});
  same("目標の問題数", {出題画面: num(/\/ ?(\d+)問/, day), 入力欄: $a(".goals input")[0].value, 名所の開き方: num(/1日の目標（(\d+)問）/, mr)});
  same("コイン", coin);
  // 名所。1つの名所が、どの画面でも同じ状態に見えるか
  const list = {}; $a(".fold.sub").forEach((f) => { const b = f.querySelector(".foldh b").cloneNode(true), s = b.querySelector("small"); if (s) s.remove(); const n = b.textContent; if (list[n]) bad.push("名所が一覧に2回出ています: " + n); list[n] = {small: tx(f.querySelector(".foldh small")), hint: tx(f.querySelector(".foldh>span")), box: tx(f.querySelector(".arcbox")), go: $a(".arcbox .btn", f).length > 0}; });
  const names = PLACES.filter(placeKnown).map((P) => P.name), fogged = PLACES.filter((P) => !placeKnown(P)).map((P) => P.name), tags = $a(".citytag").map((e) => e.textContent), lamp = $a(".mkrow button").reduce((o, b) => { o[tx(b)] = b.classList.contains("has"); return o; }, {});
  names.forEach((n) => {
    const kind = (t) => (/まで入れます|いつでも入れます/.test(t) ? "入れる" : /あと/.test(t) ? "あと" + num(/あと ?(\d+)/, t) + "日" : t ? "今月は入れない" : null);
    same("名所「" + n + "」に入れるか", {一覧: kind(list[n] && list[n].hint), 街の札: tags.includes(n) || PLACES.some((P) => P.name === n && placeState(P, monthRoad()).any) ? "入れる" : kind(list[n].hint) === "入れる" ? "札なし" : null, 名所の開き方: kind(rows[n] && rows[n].t), コインの一覧: kind(cm[n] || ""), 説明: list[n].go ? "入れる" : /今月は入れません/.test(list[n].box) ? "今月は入れない" : "あと" + num(/あと ?(\d+) ?日の達成/, list[n].box) + "日"});
    if (!list[n].small) bad.push("名所「" + n + "」の名前の下に、条件が書かれていません");
    if (n in lamp && tags.includes(n) && !lamp[n]) bad.push("名所「" + n + "」は街に出ているのに、名所の並びでは建っていない絵");
  });
  // 見つけていない名所の名前は、どこにも出ない
  const all = [tx(document.querySelector("#main")), mr, tr, cmT].join(" "); fogged.forEach((n) => { if (n in list || n in rows || n in cm || tags.includes(n) || (n.length > 1 && all.includes(n))) bad.push("見つけていない名所「" + n + "」の名前が出ています"); });
  const op = num(/名所 (\d+)か所/, tx($a(".foldh").find((b) => /街の成長/.test(b.textContent))));
  same("入れる名所の数", {見出し: op, 街の札: tags.length + PLACES.filter((P) => placeState(P, monthRoad()).any).length, 一覧: Object.values(list).filter((x) => /まで入れます|いつでも入れます/.test(x.hint)).length});
  // 色ごとの問題数と、押したときの説明
  $a(".grow .lad").forEach((d) => { const v = $a("button", d).map((b) => num(/(\d+)/, tx(b))), up = num(/問題が、(\d+)問/, tx(d.closest(".grow"))) || 0; let u = 0;
    $a("button", d).forEach((b, i) => { b.click(); const m = document.querySelector(".modal"), t = tx(m); $a(".lvlist em", m).forEach((e, j) => same("色" + (j + 1) + "の問題数", {一覧: v[j], 説明: num(/(\d+)/, tx(e))})); same("色" + (i + 1) + "の問題数", {一覧: v[i], 押した色: num(/」は (\d+) ?問/, t)}); u += num(/このうち(\d+)問/, t) || 0; same("色の問題数の合計", {一覧: v.reduce((x, y) => x + y, 0), 説明: num(/の(\d+)問を、/, t)}); m.remove(); });
    same("今日上がる問題数", {一覧: up, 説明の合計: u}); });
  // 期限とお知らせ
  same("いつまで入れるか", Object.fromEntries(Object.entries(list).filter(([, x]) => /まで入れます/.test(x.hint)).map(([n, x]) => [n, x.hint])));
  const inBox = $a("#main .news").map(tx).find((t) => /が開きました 1?\d月|が開きました 今日/.test(t)) || "", R0 = monthRoad(), told = openNews().seen;
  PLACES.forEach((P) => { const S0 = placeState(P, R0), on = S0.open && placeKnown(P); if (on && !S0.any && !told.includes(P.art) && !inBox.includes(P.name)) bad.push("名所「" + P.name + "」が開いたのに、お知らせがありません"); if (!on && inBox.split("が開きました")[0].includes(P.name)) bad.push("名所「" + P.name + "」は入れないのに、開いたお知らせが出ています"); });
  // 出題できる問題
  resetFilter(); renderHome(); open();
  const pt = tx(document.getElementById("home_poolcount")) || document.getElementById("home_poolcount").textContent, g = num(/(\d+)問$/, tx(document.querySelector(".gchip.on"))), wk = num(/苦手な問題 (\d+)問/, $a("#main h2").map(tx).join(" ")), sl = num(/間違えたままの問題 (\d+) 問/, tx(document.querySelector("#main"))) || 0;
  same("間違えたままの問題", {出題画面: sl, 雨雲: serveCount((q) => (progress[q.id] || {}).bad)});
  function serveCount(f) { const s = new Set(); poolFromFilter().filter(f).forEach((q) => s.add(q.id)); return s.size; }
  openGenreSwitcher(); const sw = num(/(\d+)問/, tx($a(".modal button").find((b) => b.textContent.includes(currentGenre)))); $a(".modal").forEach((x) => x.remove());
  setNav("stats"); renderStats(); const st = $a("#main .stat .box .n").map((e) => +e.textContent.replace(/\D/g, "")), seg = num(/今の苦手 (\d+)問/, tx(document.getElementById("weak"))) || 0;
  same("出題できる問題の数", {ジャンルの札: g, 切り替えの一覧: sw, 条件に合う: num(/条件に合う問題: (\d+)/, pt), 全体: num(/全 (\d+) 問/, pt), 成績: st[0]});
  same("苦手な問題の数", {出題画面: wk || 0, 成績: seg});
  same("答えた回数", {合計: st[1], 正解と間違い: st[2] + st[3]});
  setNav("manage"); renderManage(); same("管理画面の出題できる数", {管理: num(/出題できる問題 (\d+) 問/, tx(document.getElementById("qlist"))), 成績: st[0]});
  setNav("home"); renderHome();
  if (/\b(NaN|undefined|null)\b/.test(document.querySelector("#main").innerText)) bad.push("NaN か undefined が出ています");
  return bad;
}

(async () => {
  const sv = http.createServer((q, s) => fs.readFile(path.join(ROOT, path.normalize(decodeURIComponent(q.url.split("?")[0]))), (e, d) => { s.writeHead(e ? 404 : 200, {"content-type": MIME[q.url.split("?")[0].split(".").pop()] || "application/octet-stream"}); s.end(e ? "" : d); }));
  await new Promise((r) => sv.listen(0, "127.0.0.1", r));
  const base = `http://127.0.0.1:${sv.address().port}`, b = await chromium.launch(); let ng = 0;
  const one = async (i) => {
    const R = rand(1000 + i * 77), dom = [31, 1, 9, 16, 24, 30][i % 6], goal = [10, 10, 5, 50, 12, 1][Math.floor(R() * 6)], ball = R() < 0.4, fog = i % 3;
    const c = await b.newContext({viewport: {width: 390, height: 844}, locale: "ja-JP", timezoneId: "Asia/Tokyo", reducedMotion: "reduce", serviceWorkers: "block"}); await c.route(/^https:/, (r) => r.abort());
    const p = await c.newPage(), err = []; p.on("pageerror", (e) => err.push("エラー: " + e.message));
    await p.clock.install({time: new Date(`2026-12-${String(dom).padStart(2, "0")}T11:00:00+09:00`)});
    await c.addInitScript((s) => { if (localStorage.getItem("seeded")) return; for (const k in s) localStorage.setItem(k, typeof s[k] === "string" ? s[k] : JSON.stringify(s[k])); localStorage.setItem("seeded", "1"); },
      {dq_userq_v1: questions(R), dq_genres_v1: ["架空の科目A", "架空の科目B"], dq_curgenre_v1: "架空の科目A", dq_users_v1: [{id: "u1", name: "検査用", pin: "", leader: true}], dq_curuser_v1: "u1", dq_settings_v1: {dailyGoal: goal}});
    await p.goto(base + "/index.html"); await p.waitForFunction(() => document.querySelector("#main").children.length > 0);
    // 架空の成績。答えた日、間違い、出題からの除外、達成した日、買った気球、今日の分をばらつかせる
    await p.evaluate(({seed, dom, goal, ball, fog}) => {
      let s = seed; const R = () => (s = (s * 16807) % 2147483647) / 2147483647, D = 864e5, now = Date.now(), qs = allQuestions(), gl = (cityByU[currentUser] = {}), k = Math.floor(dayNum(now) / 100) * 100;
      clearTimeout(_stTm); window.storyTick = () => {}; /* 見つかる場面と物語は、ここでは開かない */ const b = document.getElementById("boot"); if (b) b.remove();
      qs.forEach((q) => { if (R() < 0.35) return; const w = R() < 0.4 ? 1 + Math.floor(R() * 3) : 0, c = 1 + Math.floor(R() * 3), last = now - (1 + Math.floor(R() * 20)) * D, bad = w && R() < 0.5 ? 1 : 0; progress[q.id] = Object.assign(getProg(q.id), {seen: w + c, gs: w + c, wrong: w, correct: c, last, lastResult: !bad, g: 1 + Math.floor(R() * 5), gd: dayNum(last), gx: 0, bad, ww: w || undefined, wc: bad ? 0 : Math.floor(R() * 3), due: last + D * 9 * R() * 4}); });
      ["t3", "t8", "t11"].forEach((id) => R() < 0.7 && setHidden(id, true));
      const rate = R(), pack = (n, o) => cityPack(qs.slice(o, o + n).map((q) => ({k: qMark(q.id), l: 1, c: cutOf(q)})));
      for (let d = 1; d < dom; d++) { const ok = R() < rate ? 1 : 0; gl[k + d] = {b: pack(ok ? 12 : 3, d % 40), ok, l: 1}; history.push({t: now - (dom - d) * D, last: now - (dom - d) * D, total: 14, correct: 9}); }
      const n = Math.floor(R() * 14); if (n) gl[k + dom] = {b: pack(n, 5), ok: 0, l: 1}; // 目標に届いていても達成の記録がない（同期で合わさった形）
      qs.slice(20, 23).forEach((q) => { const p = getProg(q.id); p.seen++; p.wrong++; p.gs = p.seen; p.last = p.ck = now; p.lastResult = false; p.bad = 1; }); // 時計塔だけで答えた問題
      const o = coinsOf(currentUser); o.p.seedaaaa = {t: now - 40 * D, c: 0, w: 1234, a: "clock"}; if (ball) o.p.seedbbbb = {t: now - 2 * D, c: 100, w: 0, a: "itball"};
      /* 名所の霧。0=どれも見つけた 1=前から使っている人（開いている所だけ見つけた扱い） 2=初めて使う人 */
      store.set(LS_FOG, {}); if (fog === 0) fogPlaces().forEach((P) => foundPut(P.art, now)); if (fog === 2) store.set(LS_FOG, {u1: 1});
      store.set(LS_PROGBYU, progByU); saveCity(); saveHistory(); saveCoins(); setGenre("架空の科目A");
    }, {seed: 5000 + i * 131, dom, goal, ball, fog});
    const tell = async (w) => { for (const x of [...new Set((await p.evaluate(look)).concat(err.splice(0)))]) { ng++; console.log(`NG 組み合わせ${i + 1}（12月${dom}日、目標${goal}問${ball ? "、気球あり" : ""}、霧${fog}）${w}: ${x}`); } };
    await tell("はじめ");
    // 目標を減らす、増やす
    for (const v of [2, 25]) { await p.evaluate((v) => { setNav("home"); renderHome(); const e = document.querySelector(".goals input"); e.value = v; e.onchange(); }, v); await tell(`目標を${v}問に変更`); }
    // 出題画面を出したまま、日付が変わる
    await p.evaluate(() => { setNav("home"); renderHome(); document.activeElement.blur(); }); await p.clock.setFixedTime(new Date(`2026-12-${String(dom).padStart(2, "0")}T11:00:00+09:00`).getTime() + 864e5);
    await p.evaluate(() => document.dispatchEvent(new Event("visibilitychange")));
    if (/達成しました|今日の学習 [1-9]/.test(await p.evaluate(() => document.querySelector("#main .today").innerText))) { ng++; console.log(`NG 組み合わせ${i + 1}: 日付が変わっても、出題画面が前の日のまま`); }
    await tell("翌日"); await c.close();
  };
  // 4つずつ同時に調べる
  let next = 0; await Promise.all([0, 1, 2, 3].map(async () => { while (next < N) await one(next++); }));
  await b.close(); sv.close(); console.log(ng ? `NG ${ng}件` : `OK（${N}通り）`); process.exit(ng ? 1 : 0);
})();
