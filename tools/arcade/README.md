# 遊技場の絵と音

- 音: `owl_set.py` で音の設計を書き、[sfx-skill](https://github.com/owoevan-dev/sfx-skill)（MIT、コミット acad15e）で書き出して mp3 にした。録音は使わず、すべて合成。
  - `zone`=追加8ゲーム確定、`cut`=カットイン、`seven`=7揃い、`prem`=特別な7揃い。`_a` `_b` `_c` は鉄、炎、地鳴り
  - `bgm0` `bgm1` `bgm2` は繰り返し用。1周 14.72 / 5.44 / 14.72 秒の後ろに、頭の1秒をつないである（0.3秒から1周分を繰り返す）
- 絵: `owld.py`（ふくろう）と `symd.py`（リールの絵柄。`gold7` は極の間の金の7で、`ygold.webp`）を Blender（bpy）で描き、WebP にした
- 書体: Yuji Boku と Shippori Mincho B1（どちらも SIL OFL）から、画面で使う字だけを取り出した。文字を足したら作り直す

`arcade/` のファイルを差し替えたら、`index.html` の `ARC_VER` と `sw.js` の `ARC` の番号を同じ数だけ上げる。
