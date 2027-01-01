# 名所の入口の箱庭と、住人の絵

pip の `bpy`、numpy、scipy、pillow だけで描く。写真や外の素材は使っていない。絵、名前、せりふはすべてオリジナル。

- `hd.py`=名所7か所とお店の箱庭。ドットの模様を貼った立体を描く。`../guild/` の `bg.py`、`spr.py` と同じ場所に置き、`python3 hd.py fountain 1 40` のように動かす（1枚30〜60秒）
- `hdpost.py`=光のにじみ、色、ふちの暗さ、切り抜き。できるファイルは `town/hd_*.webp`（900×1050）。立つ位置などは `index.html` の `HD_POS`
- `res.py`=住人7人（表情は n ふつう、b まばたき、h 正解、s 残念）。`SM=1` を付けると小さい全身になる
- `sheets.py`=1枚にまとめる。`town/rs_all.webp`（全身）、`rs_face.webp`（顔）、`rs_hero.webp`（主人公）、`rs_owl.webp`（お店の梟）
- 動く光、粒、水面、影は `index.html` の `hdScene`。住人の名前とせりふは `RS`
- パスは作ったときの場所のまま。動かすときは直す
- `town/` の `sh_room`、`sh_ct`、`sh_n` などと `gd_spr`、`go_gd` は v139 までの絵。古い版を開いている端末のために残してある
