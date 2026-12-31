# 公開の手順

1. `index.html` を直したら `node tools/csp.mjs` を実行する（しないとアプリが起動しない）
2. `index.html` の `APP_VERSION` と `sw.js` の `CACHE` の番号を同じ数だけ上げる
3. main に入れると、GitHub Pages が自動で公開する。数分たっても公開ページの版が変わらないときは、main にもう一度変更を入れると公開処理が動く

4. 見た目の飾り（組みひもの帯と三つの渦）は `python3 tools/theme/orn.py` で作り直せる。出てきた行を `index.html` の `:root` に入れる
