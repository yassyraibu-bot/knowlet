// 冒険者ギルドの記録の検査。架空の問題と記録だけを使い、数え方、同期での合わさり方、1日の回数、途中で閉じたとき、最初からと取り消し、曲を調べる。
// 使い方: node tools/consistency/guild.js   （Playwright が必要。通信はすべて止める。約20秒。SHOT=フォルダ を付けると画面の絵も残す）
const {chromium} = require("playwright"), http = require("http"), fs = require("fs"), path = require("path");
const ROOT = path.resolve(process.env.APP_DIR || path.join(__dirname, "../..")), MIME = {html: "text/html", js: "text/javascript", webp: "image/webp", png: "image/png", mp3: "audio/mpeg", woff2: "font/woff2", webmanifest: "application/json"};
const qs = Array.from({length: 40}, (_, i) => ({id: "t" + i, type: "mc", difficulty: 1 + (i % 3), category: ["分野" + (i % 5)], genre: i < 35 ? "架空の科目A" : "架空の科目B", author: "ai", explanation: "説明" + i, updatedAt: 1000 + i, question: `架空の問題${i}はどれですか`, choices: ["あ" + i, "い" + i, "う" + i, "え" + i], answer: 0}));
let ng = 0; const eq = (what, a, b) => { const x = JSON.stringify(a), y = JSON.stringify(b); if (x !== y) { ng++; console.log(`NG ${what}: ${x}（正しくは ${y}）`); } };

(async () => {
  const sv = http.createServer((q, s) => fs.readFile(path.join(ROOT, path.normalize(decodeURIComponent(q.url.split("?")[0]))), (e, d) => { s.writeHead(e ? 404 : 200, {"content-type": MIME[q.url.split("?")[0].split(".").pop()] || "application/octet-stream"}); s.end(e ? "" : d); }));
  await new Promise((r) => sv.listen(0, "127.0.0.1", r));
  const url = `http://127.0.0.1:${sv.address().port}/index.html`, b = await chromium.launch({args: ["--autoplay-policy=no-user-gesture-required"]});
  const open = async () => {
    const c = await b.newContext({viewport: {width: 390, height: 740}, locale: "ja-JP", timezoneId: "Asia/Tokyo", reducedMotion: "reduce", serviceWorkers: "block"}); await c.route(/^https:/, (r) => r.abort());
    await c.addInitScript((s) => { if (localStorage.getItem("seeded")) return; for (const k in s) localStorage.setItem(k, typeof s[k] === "string" ? s[k] : JSON.stringify(s[k])); localStorage.setItem("seeded", "1"); }, {dq_userq_v1: qs, dq_genres_v1: ["架空の科目A", "架空の科目B"], dq_curgenre_v1: "架空の科目A", dq_users_v1: [{id: "u1", name: "検査用", pin: "", leader: true}], dq_curuser_v1: "u1", dq_settings_v1: {dailyGoal: 10}});
    const p = await c.newPage(); p.on("pageerror", (e) => { ng++; console.log("NG エラー: " + e.message); });
    const load = async () => { await p.goto(url); await p.waitForFunction(() => document.querySelector("#main").children.length > 0, null, {timeout: 8000}); await p.evaluate(() => { const e = document.getElementById("boot"); if (e) e.remove(); GD_PLACE.need = 0; }); }; // 達成日数に関わらず、ギルドは建っていることにする（建つ日数は fog.js で調べる）
    await load(); await p.evaluate(() => { foundPut("gd", Date.now()); renderHome(); }); return {p, load}; // ギルドは見つけた後とする
  };
  // 数え方と同期
  const count = async () => {
    const {p} = await open(), r = await p.evaluate(() => {
      const o = {}, g = gdGenre(), t = Date.now() - 20 * 864e5, P = () => coinsOf(currentUser).p, pick = (S) => ({lv: S.lv, xp: S.xp, inv: S.inv, up: S.up, win: S.win, n: S.n, know: S.know, left: S.left, w: S.w, bal: coinBalance()});
      P().seedaaaa = {t: t - 9, c: 0, w: 1000, a: "clock"};
      o.first = pick(gdState());
      // 全部の品が出て勝つ、苔石10個ずつが重なる、薬を1つ使う、鋼の剣を2台で別々に買う、鍛える
      gdPut("gb0w1ev101" + g, 0, 5, t); gdPut("gb0w1eg002" + g, 0, 3, t + 1); gdPut("gis1", 180, 0, t + 2); gdPut("gis1", 180, 0, t + 3); gdPut("gf31", 10, 0, t + 4); gdPut("gip0", 15, 0, t + 5);
      o.rich = pick(gdState());
      // 2台の記録を合わせる。順番が逆でも、2回合わせても同じ
      const a = JSON.parse(JSON.stringify(coinsOf(currentUser))), c = JSON.parse(JSON.stringify(a)); a.p.onlyaaaa = {t: t + 10, c: 0, w: 4, a: "gb0w1e1000" + g}; c.p.onlybbbb = {t: t + 11, c: 0, w: 0, a: "gb0l0a0000" + g};
      const key = (m) => JSON.stringify(Object.keys(m.p).sort().map((k) => [k, m.p[k]])), m1 = mergeCoin(a, c), m2 = mergeCoin(c, a); o.same = key(m1) === key(m2) && key(mergeCoin(m1, c)) === key(m1);
      coinByU[currentUser] = m1; o.merged = pick(gdState());
      // 今日の戦いは1日の回数と、今週の弱点に数える。ほかのジャンルの弱点は数えない
      gdPut("gb0q0a0002" + g, 0, 0); gdPut("gb0q000001" + "zz", 0, 0); const S = gdState(); o.today = [S.left, S.know];
      // 壊れた記録は無視する
      const n = gdState().n; P().badaaaaa = {t, c: 0, w: 0, a: "gb0w1"}; o.bad = gdState().n === n;
      // 弱点は同じ週なら変わらない
      const M = gdQs().M, w1 = gdWeak(M), w2 = gdWeak(new Map([...M].reverse())); o.weak = [w1.length, JSON.stringify(w1) === JSON.stringify(w2), gdWeak(new Map([["a", []], ["b", []]])).length, gdWeak(new Map([["a", []]])).length];
      // 最初からにすると消え、取り消すと戻る
      const before = gdState().xp; resetAll(); o.reset = gdState().n; undoReset(); o.undo = gdState().xp === before;
      const nn = gdState().n; resetProgress(); o.only = gdState().n === nn; return o;
    });
    eq("はじめの持ち物", r.first, {lv: 1, xp: 0, inv: {sword0: 1, potion: 2, hipotion: 0, shard: 0}, up: {}, win: 0, n: 0, know: 0, left: 3, w: "sword0", bal: 1000});
    eq("勝ち、重なった品、買い物、鍛える", r.rich, {lv: 2, xp: 100, inv: {sword0: 1, potion: 3, hipotion: 0, shard: 9, sword2: 1, shield2: 1, sword3: 1, sword1: 1}, up: {sword3: 1}, win: 2, n: 2, know: 0, left: 3, w: "sword3", bal: 1000 + 8 - 180 - 10 - 15});
    eq("同期の順番", r.same, true); eq("同期したあと", [r.merged.win, r.merged.n, r.merged.xp, r.merged.inv.shard], [3, 4, 160, 10]); eq("今日の回数と弱点", r.today, [1, 2]); eq("壊れた記録", r.bad, true); eq("弱点の数", r.weak, [2, true, 1, 0]); eq("最初から", r.reset, 0); eq("取り消し", r.undo, true); eq("成績だけのリセット", r.only, true);
  };
  const ready = (p) => p.waitForFunction(() => document.querySelector("#gd [data-h]") || document.querySelector("#gd [data-take]") || document.querySelector("#gd [data-c]:not([disabled])"), null, {timeout: 9000});
  const tap = (p, ok) => p.evaluate((ok) => { const q = document.querySelector("#gd .q").textContent, x = allQuestions().find((y) => y.question === q); [...document.querySelectorAll("#gd [data-c]")].find((e) => (e.textContent === x.choices[0]) === ok).click(); }, ok);
  // 戦いのあとの受付。報酬があれば、受け取ってから結果に進む
  const end = async (p, take) => { await p.waitForSelector("#gd [data-take], #gd [data-h]", {timeout: 9000}); if (await p.$("#gd [data-take]")) { if (take) await p.click("#gd [data-take]"); else await p.click("#gd .bk0"); } await p.waitForSelector("#gd [data-h]", {timeout: 9000}); };
  const go = async (p) => { await p.evaluate(() => openGuild()); await p.waitForSelector("#gd [data-g=board]"); };
  // 依頼板から i 番目の依頼を受ける（2 = 番人）
  const take = async (p, i) => { await p.click("[data-g=board]"); await p.click(`[data-q="${i}"]`); await p.click("[data-go]"); };
  // 途中で閉じる、退く、1日の回数、稽古
  const play = async () => {
    const {p, load} = await open(); await go(p); await take(p, 2); await ready(p); await p.waitForTimeout(300); eq("戦いの曲", await p.evaluate(() => document.getElementById("gd").dataset.song), "saidan"); await tap(p, true); await p.waitForTimeout(200); await load();
    await go(p); eq("途中で閉じた戦い", await p.evaluate(() => { const S = gdState(); return [S.n, S.win, S.xp, S.left, !!gdLocal().cur]; }), [1, 0, 10, 2, false]);
    await take(p, 2); await ready(p); await p.click("#gd .bk0"); eq("1問も答えずに退く", await p.evaluate(() => [gdState().n, !!gdLocal().cur]), [1, false]);
    await take(p, 2); await ready(p); await tap(p, true); await p.waitForTimeout(1200); await ready(p); await p.click("#gd .bk0"); eq("報酬は受付で見せる前に残高に入り、工事の代金にならない", await p.evaluate(() => [payDue().sum, coinBalance() > 0, !!document.querySelector("#gd [data-take]")]), [0, true, true]); await end(p, true); eq("受け取ったあとの表示", await p.evaluate(() => document.querySelector("#gd .hud").textContent === coinN(coinBalance())), true); eq("退く", await p.evaluate(() => [gdState().n, document.querySelector("#gd h2").textContent]), [2, "戦いから退いた"]);
    await p.click("[data-h]"); await p.evaluate(() => gdPut("gb0l000000" + gdGenre(), 0, 0)); await p.click("[data-g=board]"); await p.click('[data-q="2"]'); eq("4回目は稽古", await p.$eval("[data-go]", (e) => e.textContent), "稽古として受ける");
    const was = await p.evaluate(() => JSON.stringify([gdState().xp, gdState().inv, Object.keys(coinsOf(currentUser).p).length])); await p.click("[data-go]"); let n = 0; for (; n < 9; n++) { await ready(p); if (await p.$("#gd [data-h], #gd [data-take]")) break; await tap(p, true); await p.waitForTimeout(100); } await end(p, false);
    eq("稽古に勝っても、ほうびは増えない", await p.evaluate(() => JSON.stringify([gdState().xp, gdState().inv, Object.keys(coinsOf(currentUser).p).length])), was); eq("稽古の答えも成績に残る", await p.evaluate(() => Object.values(progress).filter((x) => x.seen).length >= 6), true);
    await p.click("[data-h]"); await p.click("#gd .bk0"); eq("街へ戻る", await p.evaluate(() => !document.getElementById("gd") && !!document.querySelector("#main .rg")), true);
  };
  // 1日の目標のお祝いは街に残り、正解した分は残らない。同じ問題は1日1回。ほかの端末の記録と合わせても二重にならない
  const split = async () => {
    const {p} = await open(); await p.evaluate(() => { settings.dailyGoal = 2; }); await go(p); await take(p, 2); for (let i = 0; i < 2; i++) { await ready(p); await tap(p, true); await p.waitForTimeout(900); } await ready(p); await p.click("#gd .bk0"); await end(p, false);
    eq("目標のお祝いだけ街に残る", await p.evaluate(() => { const d = payDue(); return [d.sum, d.pay, d.goals.length, /お祝いの50枚は、街で/.test(document.querySelector("#gd .gain").textContent)]; }), [50, 50, 1, true]);
    eq("同期で増えない", await p.evaluate(() => { const a = coinBalance(), c = JSON.parse(JSON.stringify(coinsOf(currentUser))); coinByU[currentUser] = mergeCoin(c, c); return coinBalance() === a; }), true);
    eq("もう一度解いても増えない", await p.evaluate(() => { const a = coinBalance(), q = allQuestions().find((x) => (progress[x.id] || {}).seen); session = {qs: [], results: [], correct: 0, keep: true}; recordResult(q, true); return [coinBalance() === a, payDue().sum]; }), [true, 50]);
  };
  // 負け、薬、音を消す
  const lose = async () => {
    const {p} = await open(); await go(p); await p.click("#gd header button:last-child"); eq("音を消すと、曲も止まる", await p.evaluate(() => document.getElementById("gd").dataset.song), ""); await p.click("#gd header button:last-child"); eq("音を出すと、曲も戻る", await p.evaluate(() => document.getElementById("gd").dataset.song), "guild");
    await take(p, 2); await ready(p); await tap(p, false); await p.waitForTimeout(1500); await ready(p); await p.click("[data-u=potion]"); eq("薬で25回復", await p.$eval("#gd .me span", (e) => e.textContent), "49 / 50"); await tap(p, false); await p.waitForTimeout(1500); await ready(p); await tap(p, false); await p.waitForSelector("#gd [data-h]", {timeout: 9000});
    eq("負け", await p.evaluate(() => { const S = gdState(); return [S.n, S.win, S.inv.potion, document.querySelector("#gd h2").textContent]; }), [1, 0, 1, "街へ運ばれた"]);
    await p.evaluate(() => { document.querySelector("#gd [data-h]").click(); document.querySelector("#gd .bk0").click(); sound.on = false; }); await go(p); await p.evaluate(() => Snd.sync()); eq("BGMを切った設定", await p.evaluate(() => Snd.now.id), "");
  };
  // ランクごとの依頼、素材、防具を鍛える、胞子、お守り、持ち物と図鑑（v142）
  const SHOT = process.env.SHOT, shot = async (p, n) => { if (SHOT) { await p.waitForTimeout(400); await p.screenshot({path: path.join(SHOT, n + ".png")}); } };
  const ranks = async () => {
    const {p} = await open(); eq("ランクの記録", await p.evaluate(() => {
      const o = {}, g = gdGenre(), t = Date.now() - 20 * 864e5, O = () => gdList().map((m, i) => +gdOpen(gdState(), i)).join(""); coinsOf(currentUser).p.seedaaaa = {t: t - 9, c: 0, w: 5000, a: "clock"};
      o.open0 = O(); gdPut("gb1w1e7000" + g, 0, 3, t); gdPut("gb2w1e1000" + g, 0, 3, t + 1); o.a = [gdState().inv.moss, gdState().inv.cloak, gdState().inv.clover, gdState().inv.spore, O()];
      gdPut("gb0l0a0000" + g, 0, 0, t + 2); o.lose = O(); gdPut("gb0w1e0000" + g, 0, 3, t + 3); o.open4 = O(); gdPut("gb1w1e2000" + g, 0, 3, t + 4); o.dup = [gdState().inv.cloak, gdState().inv.moss];
      gdPut("ga21", 10, 0, t + 5); const S = gdState(); o.forge = [S.inv.moss, S.up.cloak, S.pow("cloak"), S.a, S.c]; gdPut("gb2w1e1000" + g, 0, 3, t + 6); gdPut("gb2w1e1000" + g, 0, 3, t + 7); gdPut("gx1", 0, 0, t + 8); gdPut("gx1", 0, 0, t + 9); o.spore = [gdState().inv.spore, gdState().inv.potion];
      gdPut("gb3w1e1000" + g, 0, 5, t + 10); gdPut("gf01", 10, 0, t + 11); o.thorn = [gdState().inv.thorn, gdState().up.sword0]; gdPut("gb4w1e7000" + g, 0, 5, t + 12); o.open6 = O(); gdPut("gb5w1e7000" + g, 0, 9, t + 13); const Z = gdState(); o.end = [Z.w, Z.a, Z.inv.scale, Z.n];
      gdPut("gb9w1e7000" + g, 0, 0, t + 14); gdPut("ga91", 0, 0, t + 15); o.odd = gdState().n; o.keys = Object.values(GD_IT).every((x) => x.n && x.d) && Object.keys(GD_IT).every((i) => (GD_SP["i_" + i] || GD_MO["i_" + i]) && gdFrom(i, Z) && !/undefined/.test(gdFrom(i, Z))); o.fk = Object.keys(GD_IT).filter((i) => "wa".includes(GD_IT[i].k)).every((i) => /^g[fa][0-6]$/.test(gdFKey(i))); o.mon = GD_MON.every((m) => [0, 1, 2, 3, 4, 5].every((n) => GD_SP[m.sp + n] || GD_MO[m.sp + n] || GD_TS[m.sp + n])); return o;
    }), {open0: "111000", a: [1, 1, 1, 1, "111000"], lose: "111000", open4: "111100", dup: [1, 4], forge: [2, 1, 7, "cloak", "clover"], spore: [0, 3], thorn: [0, 1], open6: "111111", end: ["sword5", "armor5", 1, 10], odd: 10, keys: true, fk: true, mon: true});
    await go(p); await shot(p, "1_hall"); await p.click("[data-g=board]"); await shot(p, "2_board"); await p.click('[data-q="5"]'); await shot(p, "3_paper"); await p.click("#gd .bk0"); eq("戻るで紙だけ閉じる", await p.evaluate(() => [!!document.querySelector("#gd .gov"), !!document.querySelector("#gd .gbd")]), [false, true]); await p.click("#gd .bk0");
    await p.click("[data-g=bag]"); await p.click('[data-p="clover"]'); await shot(p, "4_bag"); eq("装備中の数", await p.$$eval("#gd .gce u", (l) => l.length), 3); await p.click("[data-t=ma]"); await shot(p, "5_mat"); await p.click("[data-t=tw]"); eq("街の品がないとき", await p.$eval("#gd .gds", (e) => e.textContent), "街のお店で買った品が、ここに並びます。"); await p.click("#gd .bk0");
    await p.click("[data-g=dex]"); await shot(p, "6_dex"); eq("モンスターの発見", await p.$eval("#gd .vw .hd b", (e) => e.textContent), "6"); await p.click("[data-t=it]"); await p.click('[data-p="crown"]'); await shot(p, "7_items"); eq("品の発見", await p.evaluate(() => [+document.querySelector("#gd .vw .hd b").textContent === document.querySelectorAll("#gd .gce:not(.no)").length, document.querySelectorAll("#gd .gce").length === Object.keys(GD_IT).length]), [true, true]); await p.click("#gd .bk0"); await p.click("[data-g=smith]"); await shot(p, "8_smith"); await p.click("#gd .bk0"); await p.click("[data-g=herb]"); await shot(p, "9_herb"); await p.click("#gd .bk0"); await p.click("#gd [data-g=gear]"); await shot(p, "10_gear"); await p.click("#gd .bk0");
    // 四つ葉は1戦に1度。使った問題は、建物もコインも増えない。勝てば敵の数と落とした品が残る
    await take(p, 5); await ready(p); await p.click("[data-k]"); eq("四つ葉で1つ消える", await p.evaluate(() => [document.querySelectorAll("#gd .ct").length, document.querySelectorAll("#gd [data-k]").length]), [1, 0]); await shot(p, "11_battle"); const c0 = await p.evaluate(() => coinBalance()); await tap(p, true); await p.waitForTimeout(150); eq("四つ葉で正解してもコインは出ない", await p.evaluate(() => [coinBalance(), payDue().sum]), [c0, 0]);
    await p.waitForTimeout(1200); const hard = []; for (let n = 0; n < 12; n++) { await ready(p); if (await p.$("#gd [data-h], #gd [data-take]")) break; hard.push(await p.evaluate(() => allQuestions().find((y) => y.question === document.querySelector("#gd .q").textContent).difficulty)); await tap(p, true); await p.waitForTimeout(100); } /* 会心が続くと2問で倒せるので、数は決めずに、最初の3問までを見る */ eq("蒼月は、むずかしい問題が先", [hard.length > 1, hard.slice(0, 3).filter((d) => d !== 3)], [true, []]); await shot(p, "12_pay"); await end(p, false); await shot(p, "13_result"); eq("蒼竜に勝った記録", await p.evaluate(() => [gdState().wins[5], document.querySelector("#gd h2").textContent]), [2, "蒼竜を倒した"]);
  };
  // お守りの効果。力尽きる一撃を1度だけこらえる、傷の半分を返す。受けられない依頼は始まらない
  const charm = async () => {
    const {p} = await open(); await p.evaluate(() => { const g = gdGenre(), t = Date.now() - 9 * 864e5; gdPut("gb3w004000" + g, 0, 0, t); gdPut("gb4w004000" + g, 0, 0, t + 1); gdLocal((o) => { o.c = "tear"; }); }); await go(p); await p.click("[data-g=board]"); await p.click('[data-q="3"]'); eq("受けられない依頼", await p.$eval("#gd [data-go]", (e) => [e.disabled, e.textContent]), [true, "まだ受けられません"]); await shot(p, "14_lock"); await p.click("[data-z]"); await p.click("#gd .bk0"); await take(p, 2);
    for (let i = 0; i < 2; i++) { await ready(p); await tap(p, false); await p.waitForTimeout(1500); } await ready(p); eq("古木の涙でこらえる", await p.$eval("#gd .me span", (e) => e.textContent), "1 / 50"); await p.click("#gd .bk0"); await p.waitForSelector("#gd [data-h]"); await p.click("[data-h]"); await p.evaluate(() => gdLocal((o) => { o.c = "crown"; })); await take(p, 2); await ready(p); await tap(p, false); await p.waitForTimeout(1500); eq("茨の冠で半分返す", await p.evaluate(() => Math.round(parseFloat(document.querySelector("#gd .boss i").style.width) * 1.15)), 102);
  };
  await Promise.all([count(), play(), lose(), split(), ranks(), charm()]); await b.close(); sv.close(); console.log(ng ? `NG ${ng}件` : "OK"); process.exit(ng ? 1 : 0);
})().catch((e) => { console.log("NG 途中で止まりました: " + e.message); process.exit(1); });
