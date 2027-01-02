// 同じ数字や状態を、別々の場所で計算し直していないかを調べる（画面の食い違いの元になるため）。
// tools/csp.mjs の最初に必ず実行され、見つかると CSP を書き換えずに止まる。単独では node tools/check.mjs
// 決まりに合わない所が見つかったら、下の表の関数を使う形に直す。新しく数え方を足すときは、関数を1つ作って表に足す。
import {readFileSync} from "node:fs";

const read = (f) => readFileSync(new URL("../" + f, import.meta.url), "utf8");
// [何を調べるか, 探す書き方, 書いてよい関数, 代わりに使うもの]
const RULES = [
  ["1日の目標", /settings\.dailyGoal/, ["(先頭)", "showStorageBanner", "goalN", "renderHome"], "goalN()、todayGoal()"],
  ["今日の達成", /todayRec\(\)/, ["todayRec", "todayGoal", "settleToday", "todayTown", "todayNext", "renderHome", "showResult"], "todayGoal().done"],
  ["名所が開く日数", /needOf\(/, ["needOf", "placeState", "openMarkRoad", "renderSettings"], "placeState()"],
  ["今月の達成日数", /monthGoals\(/, ["monthGoals", "monthRoad", "cityCard", "pastBox", "memTown"], "monthRoad()"],
  ["目標を達成した日", /goalDays\(/, ["goalDays", "monthGoals", "storyNext", "storyTown", "stBest", "rinDays", "fogStart", "folkOn", "planPick"], "monthRoad()"],
  ["街が消えることを書いてよいか", /bought\("sv2"\)/, ["storyTold", "storyNext", "storySeen"], "storyTold()"],
  ["名所の思い出の印", /(myMarks\(\)|mine)\.m\b/, ["placeState", "markInfo", "fogStart"], "placeState().mark"],
  ["名所の状態の文", /開いています|間に合いません|閉まっています|まで入れます/, ["placeState", "untilText"], "placeState().hint"],
  ["見つけた名所か", /bought\("fd/, ["placeKnown", "foundPut", "fogStart", "canPeek"], "placeKnown()、knownArt()"],
  ["時計の話で会った住人か", /bought\("wr/, ["wqMet"], "wqMet()、wqNext()"],
  ["間違えたままの問題", /\|\|\{\}\)\.bad/, ["isBad"], "isBad()"],
  ["復習の時期", /(\bp|progress\[[^\]]+\]\)?)\.due\b/, ["srsSetDay", "updateSRS", "isDue", "dueQuestions", "srsPull", "srsFix", "srsFixBox"], "isDue()、dueQuestions()"],
  ["出題できる問題", /questionsActive\(/, ["questionsActive", "similarGroups", "cleanupDuplicates", "dedupeNew", "renderGen", "questionFormCard"], "serveQs()、servable()"],
  ["名所の答えの記録", /recordResult\(/, ["placeRec", "recordResult", "quickAnswer", "renderMC", "renderFill", "renderReason", "afterAnswer"], "placeRec()（正解した分のコインを街の建築代金に残さない）"],
  ["言葉のずれ", /難易度|未挑戦|未出題|出題者|セッションごと|お気に入り登録|カテゴリ(?!ー)|"4択"/, ["expertOf", "buildPrompt", "genPrompt"], "難しさ、まだ解いていない、作成者、1回のクイズごと、コレクション、カテゴリー、選択式"],
  ["品の値段", /\.p\s*[<>]=?\s*(b|bal)\b/, [], "shopPrice()、shopLeft()"],
];

export function check() {
  const html = read("index.html"), sw = read("sw.js"), out = [];
  const lines = html.split(/\r?\n/), at = lines.findIndex((l) => l.includes("APP_VERSION="));
  let fn = "(先頭)";
  lines.forEach((l, i) => {
    if (i < at) return;
    const m = /^(?:async )?function (\w+)/.exec(l);
    if (m) fn = m[1];
    if (l.length > 20000) return;
    const code = l.replace(/\/\*.*?\*\//g, "");
    if (/^\s*(\/\*|<li>)/.test(code) && !code.includes("${")) return;
    for (const [name, re, ok, use] of RULES) if (re.test(code) && !ok.includes(fn)) out.push(`${i + 1}行目 ${fn}: ${name}は ${use} を使う`);
  });
  // 番号は index.html と sw.js で同じにする
  const num = (s, re, w) => { const m = re.exec(s); if (!m) out.push(w + " が見つかりません"); return m && m[1]; };
  for (const [w, a, b] of [["版", /APP_VERSION=(\d+)/, /dq-cache-v(\d+)/], ["ARC_VER", /ARC_VER=(\d+)/, /kn-arcade-(\d+)/], ["TOWN_VER", /TOWN_VER=(\d+)/, /kn-town-(\d+)/], ["SOUND_VER", /SOUND_VER=(\d+)/, /kn-sound-(\d+)/]]) {
    const x = num(html, a, w), y = num(sw, b, "sw.js の " + w);
    if (x !== y) out.push(`${w}の番号が違います（index.html ${x}、sw.js ${y}）`);
  }
  // 名所の条件の文と、判定に使う数
  const marks = /const MARKS=\[null,([\s\S]*?)\];/.exec(html);
  if (!marks) out.push("MARKS が見つかりません");
  else for (const m of marks[1].matchAll(/name:"(.+?)",how:"(.+?)",need:(\d+)/g)) {
    const n = m[2].replace(/1日の/, "").match(/\d+/);
    if (!n || n[0] !== m[3]) out.push(`名所「${m[1]}」の条件の文と数が違います（${m[2]}、${m[3]}）`);
  }
  return out;
}

if (process.argv[1] && import.meta.url.endsWith("/" + process.argv[1].split(/[\\/]/).pop())) {
  const out = check();
  console.log(out.length ? "NG\n" + out.join("\n") : "OK");
  process.exit(out.length ? 1 : 0);
}
