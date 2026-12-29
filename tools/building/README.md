# 街の建物の画像

`town/` に入っている画像の作り方です。形と照明はスクリプトで組み立てています。表面の質感と空には Poly Haven の素材（CC0）を使っています。

Blender 5.2 と、Poly Haven の素材（1k の `diff`・`nor_gl`・`rough` の jpg と、空の `kloofendal_48d_partly_cloudy_puresky_2k.hdr`）を1つのフォルダに入れて使います。素材の名前は `city.py` にあります。看板の文字には Windows の游ゴシックを使います。

```
blender --background --factory-startup --python city.py -- 素材の場所 出力先 both 64 3b_1,3b_2,lot
blender --background --factory-startup --python pack.py -- 出力先 ../../town 480 80 60
```

- 名前は `大きさ(1〜6)` + `種類(a 住まい、b 街なか、c 名建築、大きさ1と2は 0)` + `_覚えた段階(1〜5)`。末尾に `L` が付くものは明かりだけの絵
- `lot` 空き地、`cloud` 雨雲、`m1`〜`m7` 名所（2区画四方）、`m8` 遊技場（3区画四方）、`m8M` 遊技場の電球を交互に光らせる絵。条件は `index.html` の `MARKS` と `PLACES`
- 幅は、建物が480、名所が640、遊技場が960

絵を差し替えたら、`index.html` の `TOWN_VER` と `sw.js` の `TOWN` の番号を同じ数だけ上げます。形や高さを変えたときは、`TOWN_META`（高さ÷幅と、区画の中心の位置）も直します。終わったら `node tools/csp.mjs` を実行します。
