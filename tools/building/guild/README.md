# 冒険者ギルドの絵

pip の `bpy` 5.3.1、numpy、pillow だけで描く。写真の素材は使っていない。人と番人は、立体を小さく描いて色数を絞り、ドット絵にしている。

- `spr.py`=ドット絵の部品、`people3.py`=主人公と店の人、`boss.py`=番人、`icons.py`=品、`bg.py` `bg3.py`=広間と祭壇の背景、`post3.py`=背景の仕上げ、`pack3.py`=ドット絵を1枚にまとめる、`go.py`=コインの一覧の絵、`bag.py`=報酬の袋（`town/gd_bag.webp`）
- できるファイル: `town/gd_spr.webp`（劣化なし。中の位置は `index.html` の `GD_SP`）、`gd_hall.webp`、`gd_field.webp`、`go_gd.webp`
- 置き場所は `/home/user/guild/` を前提にした所がある。動かすときは直す
- `town/gd2.woff2` は Shippori Mincho ExtraBold（OFL、github.com/google/fonts の ofl/shipporimincho）から、ギルドの決まった文に出る字だけを抜き出したもの。文を変えたら `pyftsubset` で作り直す。問題やカテゴリーの名前には使わない
- 絵を差し替えるときは、`TOWN_VER` を上げるか、ファイル名を変える
- v140 から: `kemo.py`=獣人の主人公（deer、squirrel、wolf。武器4段ぶん）と店の人、`pack5.py`=姿ごとの4枚（`gd_spr_*.webp`。並びは同じ）、`go5.py`=入口の絵（`go_gd_*.webp`）。人の姿の主人公は、古い `gd_spr.webp` の絵をそのまま使う

## 依頼板、新しい敵、新しい品（v142 から）
- `mons.py 名前`=敵5体（moss、shroom、knight、ent、dragon。待つ2枚、力をためる、襲う、ひるむ、倒れるの6枚）、`icons2.py`=品15個、`pack.py 出力先`=`town/gd_more.webp` にまとめる（位置は `index.html` の `GD_MO`）
- `board.py`=依頼板（`town/gd_board.webp`）、`board.py 1 32 a`（b、c）=手に取った依頼書（`town/gd_paper_a.webp` など）。紙の位置 `SL` は `index.html` の `SLOT` と同じ。字と敵の絵は画面側で重ねる。描いたあと `boardpost.py` で光をにじませて webp にする
- 外の写真や3Dの素材は使っていない。パスは作ったときの場所のまま。動かすときは直す
- 書体は `town/gd3.woff2`（`gd2.woff2` に、新しい文の字を足したもの。作り方は同じ）。`gd2.woff2` は v141 までの版のために残してある。v146 からは `town/gd4.woff2`（「晦」「挑」「朝」を足したもの）、v150 からは `town/gd5.woff2`（「考」「げ」を足したもの）

## 街の中を歩く主人公（v143 から）
- `walk.py 姿 出力先`（deer、squirrel、wolf、human。1つ約5分、4つ同時で約8分）=歩く8方向×6枚、立つ8方向×2枚、しぐさ24枚。剣は鞘に入れて背負い、盾も背中（`kemo.py` の `sheath`）。頭だけの向きは `hy`、`ht`
- `walkpack.py 元のフォルダ town`=`town/wk_*.webp`（64×92 が横11、縦8）。表示される WK_FOOT を `index.html` に入れる
- 動き方は `index.html` の `heroWalk`、立ち寄る所は `HD_WALK`（名所）と `gdScene` の `walk`（ギルド）。変えたら `node tools/consistency/walk.js`
