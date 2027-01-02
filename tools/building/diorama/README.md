# 名所の入口の箱庭と、住人の絵

pip の `bpy`、numpy、scipy、pillow だけで描く。写真や外の素材は使っていない。絵、名前、せりふはすべてオリジナル。

- `hd.py`=名所7か所とお店の箱庭。ドットの模様を貼った立体を描く。`../guild/` の `bg.py`、`spr.py` と同じ場所に置き、`python3 hd.py fountain 1 40` のように動かす（1枚30〜60秒）
- `hdpost.py`=光のにじみ、色、ふちの暗さ、切り抜き。できるファイルは `town/hd_*.webp`（900×1050）。立つ位置などは `index.html` の `HD_POS`
- 泉は2枚（v153 から）。`hd.py spring`=街ができる前の泉（`hd_spring2.webp`、序章と1日目）、`hd.py fountain`=噴水が建ったあと（`hd_fountain4.webp`。v161 で、吹き上がる水を1本の柱から弧の束に替えた。前の絵は `hd_fountain2.webp`）。同じ場所に見えるよう、堤、水門の輪、灯り、海、見る角度をそろえてある。遊ぶ最中の背景（`../spots/f.py`）も同じ景色。絵を描き直したらファイル名を変え、`index.html` の `HD_IMG` を直す（端末に残った前の絵が出るため）。`hd_fountain.webp`、`p_fo_far.webp`、`p_fo_nea.webp` は v152 までの版のために残してある
- v154 から、灯りのない泉 `hd.py spring0`（`hd_spring0.webp`）と、舟と足あとの砂浜 `hd.py shore`（`hd_shore.webp`）を追加。`spring` の足あとの向きも変えたが、`hd_spring2.webp` は前の絵のまま使っている
- `res.py`=住人7人（表情は n ふつう、b まばたき、h 正解、s 残念）。`SM=1` を付けると小さい全身になる
- `sheets.py`=1枚にまとめる。`town/rs_all.webp`（全身）、`rs_face.webp`（顔）、`rs_hero.webp`（主人公）、`rs_owl.webp`（お店の梟）
- `npc.py`、`npcpack.py`=住人7人とギルドの3人の、持ち場でのしぐさ（v143 から。1人12枚、4つ同時で約2分）。`town/rs_act.webp`、`town/gd_npc.webp`。仕事の順番は `index.html` の `NPC_ACT`。`rs_all.webp` は v142 までの版のために残してある
- 動く光、粒、水面、影は `index.html` の `hdScene`。住人の名前とせりふは `RS`
- パスは作ったときの場所のまま。動かすときは直す
- `town/` の `sh_room`、`sh_ct`、`sh_n` などと `gd_spr`、`go_gd` は v139 までの絵。古い版を開いている端末のために残してある

## 遊んでいる最中の動く絵（v141 から）
- `play.py 組 名前 [大きさ] [回数]`: 噴水 fo、観覧車 wh、灯台 lt、橋 bs、城 cs、時計塔 ck、図書館 lb。形と画角は `../spots/`、`../inner/`、`../clock.py`、`../library.py` のまま使い、描く直前に材質をドットの模様へ張り替える。だから絵の位置合わせ（index.html の数字）は変わらない。例: `python3 play.py fo nea 1 32`
- `playpost.py 元 出力 名前...`: 光のにじみ、色の対比、ドットの空と海。出力は `p_名前.webp`。`cs_sky` は城の空。
- 名前: fo（fo far nea）wh（bg wh legB legF g0 g1 top）lt（bgn bgd tow rk1-3 sha shb）bs（bg clfL clfR towB towF girB girF barge cart w1 w1r w2 w2r）cs（k p g1-3 d1-10 l0 l1）ck（1 2 3 b r）lb（p w s0-3 c0-4）
- 必要なのは pip の bpy、numpy、Pillow だけ。外の写真や3Dの素材は使わない。図書館の置物は箱と回転体で作る（`lmodel`）。4コアで、全部で約20分。
- 前の絵（wh_*、lt_*、fo_*、bs_*、cs_*、ck*、lb_*）は、v140 までの版のために残してある。

## 遊技場の広間（v144 から）
- `pixmach.py 台の画面 machpix.png`: 遊技場の台の画面を、箱庭に貼るドットの絵にする。`hd.py arcade 1 36` と `hdpost.py arcade` で `town/hd_arcade.webp` ができる
- 台守りのネヴは `res.py`、`npc.py` の `nev`。`town/rs_act2.webp` の8段目。`rs_act.webp`（7段）は v143 の版のために残してある
- お店の箱庭（`hd_shop`）は v140 のまま。主人公の立ち寄る所は `index.html` の `HD_WALK`
