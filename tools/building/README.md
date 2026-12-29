# 建物の塔と街の画像

`index.html` の `ARTS` に入っている画像の作り方です。形も照明もスクリプトで組み立てていて、外部の素材は使っていません。

Python 3.13 と `pip install bpy pillow numpy`（bpy は Blender 本体、GPL-3.0）が必要です。

```
python floors.py /tmp/d30 24 30 day      # 横から見た絵（塔）
python floors.py /tmp/l30 32 30 light    # 同じ角度の、明かりだけの絵
python floors.py /tmp/d50 24 50 day      # 見下ろした絵（街）
python floors.py /tmp/l50 32 50 light
python post.py                           # /tmp/{d,l}{30,50} を読み、out/*.webp を書き出す
```

最後に頭文字を足すと、その部品だけを描きます（例: `... 30 day R,B`）。

- `F段階むずかしさ` 1階分。段階は 1 骨組み、2 壁、3 明かり、4 花、5 金。むずかしさは階の高さ（1、1.35、1.7倍）
- `R段階形` 屋根。形はジャンルごとで、1 寄棟、2 時計台、3 ドーム、4 とんがり
- `M番号` 街の名所（見下ろした絵だけ、大きさは240）。1 噴水、2 時計塔、3 橋、4 図書館、5 観覧車、6 城、7 灯台。条件は `index.html` の `MARKS`
- `B` 土台、`K` 工事中のクレーン

できた WebP を base64 にして `ARTS` を差し替えたら、`node tools/csp.mjs` を実行します。階の高さや視点を変えたときは、`index.html` の `FL_H` と `drawBuilding` の数字も合わせます。
