# 遊技場の絵と音

- 音: `owl_set.py` で音の設計を書き、[sfx-skill](https://github.com/owoevan-dev/sfx-skill)（MIT、コミット acad15e）で書き出して mp3 にした。録音は使わず、すべて合成。
  - `zone`=追加8ゲーム確定、`cut`=カットイン、`seven`=7揃い、`prem`=特別な7揃い。`_a` `_b` `_c` は鉄、炎、地鳴り
  - `bgm0` `bgm1` `bgm2` は繰り返し用。1周 14.72 / 5.44 / 14.72 秒の後ろに、頭の1秒をつないである（0.3秒から1周分を繰り返す）
- 絵: Blender（bpy）で描き、`pack.py` で WebP にした。`base.py` は共通の部品
  - `owld.py`=ふくろう、`sym2.py`=リールの絵柄（`ygold` は極の間の金の7）、`cab.py`=筐体（`lamp` は光る所だけの絵で、画面の上で足し合わせて点滅させる）、`parts.py`=レバー、停止ボタン、小冊子の表紙
  - `end.py`=終了画面の飾り、`endc.py`=ふくろうと重ねて `end1` から `end5` に仕上げる。4は設定4以上、5は設定6だけで出る
  - 表紙と銘板の字は Yuji Boku から取り出した `boku.ttf`（梟ノ刻極金眼）と `boku2.ttf`（遊技ノ書説明）を、`mrg.py` で作って同じフォルダに置く
- 書体: Yuji Boku と Shippori Mincho B1（どちらも SIL OFL）から、画面で使う字だけを取り出した。文字を足したら作り直す

`arcade/` のファイルを差し替えたら、`index.html` の `ARC_VER` と `sw.js` の `ARC` の番号を同じ数だけ上げる。
