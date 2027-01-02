# 公開の手順

1. `index.html` を直したら `node tools/csp.mjs` を実行する（しないとアプリが起動しない）
2. `index.html` の `APP_VERSION` と `sw.js` の `CACHE` の番号を同じ数だけ上げる
3. main に入れると、GitHub Pages が自動で公開する。数分たっても公開ページの版が変わらないときは、main にもう一度変更を入れると公開処理が動く

4. 見た目の飾り（組みひもの帯と三つの渦）は `python3 tools/theme/orn.py` で作り直せる。出てきた行を `index.html` の `:root` に入れる
5. 起動画面（index.html の先頭の `<style>` と `#boot`）を変えたら、`node tools/launch/make.js` で iPhone の起動の絵を作り直す（Playwright が必要）
6. 同じ数や状態（名所が開いているか、今日の目標まであと何問か、出題できる問題の数、間違えたままの問題など）は、画面ごとに計算し直さず、決まった関数だけで計算する。`tools/check.mjs` がこれを調べ、外れた書き方があると手順1が止まる。どの関数を使うかは、このファイルの中に書いてある
7. 数や状態の表示を変えたら、`node tools/consistency/run.js` を実行する（Playwright が必要、1分以内）。架空の成績をいくつもの組み合わせで作り、画面どうしの表示が食い違っていないかを調べる

復習の時期、出す順、バックアップの自動保存を変えたら、`node tools/consistency/daily.js` も実行する（架空の問題で時計を進めて確かめる）

冒険者ギルドの数え方、ほうび、戦いを変えたら、`node tools/consistency/guild.js` を実行する（架空の記録だけを使う、約15秒）。品や記録の書き方は `index.html` の「冒険者ギルド」の先頭に書いてある

名所、クイズの始まり、成績の説明、コインの受け取り、休みの券を変えたら、`node tools/consistency/places.js` を実行する（架空の記録だけを使う、約10秒。`SHOT=フォルダ` を付けると画面の絵も残す）。名所で答えを記録するときは `placeRec` を使う。画面に出す言葉は `tools/check.mjs` が古い言い方を見つける

名所やギルドの中を歩く主人公（立ち寄る所、しぐさ、絵）を変えたら、`node tools/consistency/walk.js` を実行する（約20秒）

街を歩く画面（`openWalk`）、街の区画の並び、近くで歩く画面（`streetView`）、街へ戻るボタンを変えたら、`node tools/consistency/town.js` を実行する（約1分。近くの画面は WebGL を使うので、ほかの検査と同時に動かすと時間切れになることがある）

物語の場面、街が消えることを書いた文、月替わりの決まりを変えたら、`node tools/consistency/story.js` を実行する（約30秒。`SHOT=フォルダ` を付けると場面の絵も残す）。画面の文で街が消えることに触れるときは、必ず `storyTold()` を確かめる（第一章を見るまでは書かない）

名所の名前、手がかり、見つかる場面、管理者の下見を変えたら、`node tools/consistency/fog.js` を実行する（約30秒。`SHOT=フォルダ` を付けると場面の絵も残す）。名所の名前や絵を画面に出すときは、必ず `placeKnown()` を確かめる。見つけていない名所の名前は、管理者の下見の中にしか書かない

名所へ行く理由（四時で止まった時計の話。index.html の `WQ`）、「会いに行く」、第五章で時計を返す場面を変えたら、`node tools/consistency/watch.js` を実行する（約20秒。`SHOT=フォルダ` も使える）。せりふの字を足したら `tools/building/story/font.py` で書体を作り直し、ファイル名も変える。

画面の見た目（CSS、絵、出題画面の行、窓、名所の中）を変えたら、`node tools/consistency/phone.js 390` と `node tools/consistency/phone.js 320` を実行する（それぞれ約90秒）。スマホの幅で全部の画面を開き、はみ出し、大きすぎる絵、つぶれた絵、切れた文字を探す。ページの横幅だけを測る検査では、`body` の `overflow-x:clip` のためにはみ出しに気づけない。
