// index.html の Content-Security-Policy を、今の <script> の中身に合わせて書き直す。
// 使い方: node tools/csp.mjs         … 書き直す
//         node tools/csp.mjs --check … 合っているか確認だけする（ずれていれば終了コード 1）
import {readFileSync, writeFileSync} from "node:fs";
import {createHash} from "node:crypto";
import {fileURLToPath} from "node:url";
import {check} from "./check.mjs";

const ng = check();
if (ng.length) {
  console.error("NG: 画面の食い違いの元になる書き方があります（tools/check.mjs）\n" + ng.join("\n"));
  process.exit(1);
}

const file = fileURLToPath(new URL("../index.html", import.meta.url));
const html = readFileSync(file, "utf8");
const lf = html.replace(/\r\n?/g, "\n");
const hashes = [...lf.matchAll(/<script>([\s\S]*?)<\/script>/g)]
  .map((m) => `'sha256-${createHash("sha256").update(m[1], "utf8").digest("base64")}'`);
const policy = [
  "default-src 'none'",
  `script-src ${hashes.join(" ")}`,
  "worker-src 'self'",
  "manifest-src 'self'",
  "connect-src 'self' https://api.anthropic.com https://api.github.com https://gist.githubusercontent.com",
  "img-src 'self' data: blob: https:",
  "style-src 'unsafe-inline'",
  "font-src data:",
  "base-uri 'none'",
  "form-action 'none'",
].join("; ");
const out = html.replace(/(<meta http-equiv="Content-Security-Policy" content=")[^"]*(">)/, (_, a, b) => a + policy + b);
if (!out.includes(policy)) throw new Error("CSP の meta が見つかりません");
if (process.argv.includes("--check")) {
  console.log(out === html ? "OK" : "NG: node tools/csp.mjs を実行してください");
  process.exit(out === html ? 0 : 1);
}
writeFileSync(file, out);
console.log(`CSP を更新しました（script ${hashes.length} 個）`);
