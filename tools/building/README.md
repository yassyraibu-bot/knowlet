# 街の建物の画像

`town/` に入っている画像の作り方です。形と照明はスクリプトで組み立てています。表面の質感と空には Poly Haven の素材（CC0）を使っています。

Blender 5.2 と、Poly Haven の素材（1k の `diff`・`nor_gl`・`rough` の jpg と、空の `kloofendal_48d_partly_cloudy_puresky_2k.hdr`）を1つのフォルダに入れて使います。素材の名前は `city.py` と `celt.py` にあります。街の外観は「霧の丘の石の町」（苔むした石、茅と石板の急な屋根、丸い塔、橙色の灯り）でそろえています。`city.py` が土台（光、カメラ、部品）で、`celt.py` が材質と石造りの部品、`celt_d.py` が毎日の建物の一部、`celt_m.py` が名所の外観です。前の外観（`city.py` と `meisho.py` の建物）は使っていません。`cloud` と `balloon` だけは `city.py` で描いたものです。

```
blender --background --factory-startup --python celt.py -- 素材の場所 出力先 both 64 3b_1,3b_2,lot
blender --background --factory-startup --python pack.py -- 出力先 ../../town 480 80 60
```

- 名前は `大きさ(1〜6)` + `種類(a 住まい、b 街なか、c 名建築、大きさ1と2は 0)` + `_覚えた段階(1〜5)`。末尾に `L` が付くものは明かりだけの絵
- `lot` 空き地、`cloud` 雨雲、`m1`〜`m7` と `m9`（お店）名所（2区画四方）、`balloon` お店で買う気球、`m8` 遊技場（3区画四方）、`m8M` 遊技場のランタンを交互に光らせる絵（`both` の代わりに `blink` で描くと、`m8L` と `m8M` が出る）。条件は `index.html` の `MARKS` と `PLACES`
- 幅は、建物が480、名所が640、遊技場が960
- `lb_p.webp`・`lb_w.webp`（図書館の館内。縦長、横長）、`lb_s0`〜`lb_s3`（本棚の正面。AI、ディスプレイ、投資、学び方の順）、`lb_c0`〜`lb_c4`（本の表紙。4は読み終えた金の本）は図書館の絵。`blender --background --factory-startup --python library.py -- 素材の場所 出力先 hallp 160 1080` のように描く（ほかは `hallw 160 1800`、`shelf0`〜`shelf3` が `120 1700`、`cov0`〜`cov4` が `64 440`）。webp と、本棚と本の位置の json が出る。位置を変えたら `index.html` の `LIB_POS` も直す。素材の場所の `models/` に、Poly Haven の家具の3D（CC0、gltf の 1k。名前は `library.py` の `model(` にある）も置く
- `lib4.woff2` は図書館の見出しの書体（Shippori Mincho B1、`OFL-ShipporiMinchoB1.txt`）で、本の題名、棚の名前、見出しに出てくる文字だけを入れてある。本や棚を足したら作り直し、名前の数字を上げる
- `coin2.webp`（梟の金貨）、`coin2s.webp`（半回転する20枚の連番）、`coin2f.webp`（積むための寝かせた絵）は右上のコインと受け取りの絵。`python coin.py 出力先 owl 1 480 64`（1枚）、`owl 20 200 40`（連番）、`owl 0 320 64`（寝かせた絵）で描き（`bpy` が要る）、幅240、1枚160の横並び、200×116 にする
- `go_m番号.webp` は、右上のコインを押すと開く一覧の、名所の絵（840×360、見せたい物を右に寄せる）。名所の中の絵を切り出して作る。名所を足したら1枚足す（ないときは街の名所の絵が出る）
- `key.webp`、`hanko.webp` は建築代金を受け取る画面の鍵、判子。`python props.py 出力先`（`bpy` が要る）で描き、余白を切って長い辺を240にする。受領書の書体は、アプリの見出しと同じ KnCelt
- `ck_r.webp`（大時計の部屋）は `inner/` で `python clock.py -- - 出力先 room 28 960 KaiseiDecol-Bold.ttf の場所` のように描く（`bpy` だけでよい）。`ck1.webp`〜`ck3.webp`（歯車）と `ckb.webp`（鐘）は、このフォルダの `clock.py` で描く（`python clock.py -- 素材の場所 出力先 gear1 80 560`。ほかは `gear2 80 480`、`gear3 80 640`、`bell 112 760`。古い部屋の絵を描く `room` は使っていない）。文字盤の中心は絵の中心、ガラスの半径は高さの0.289倍で、針はこれに合わせて重ねている。見出しの書体は、アプリの見出しと同じ KnCelt
- `cs_*.webp` は城の中の絵（`d1`〜`d10` 十の門の扉。左の1枚で、右は左右を返して使う。`g1`〜`g3` 門の構え、`p` 門の奥の石段、`k` 王の塔、`l1` `l0` ランタンの灯りあり、なし）。`inner/` で `python castle.py -- - 出力先 door1 40 640` のように描く（ほかは `gate1`〜`gate3` が `48 900`、`path 40 900`、`keep 48 1000`、`lamp1` `lamp0` が `48 300`）。`inner/base.py` が石、木、石板、組みひもの材質と部品で、写真の素材を使わず `bpy` だけで描ける。`castle.py`（このフォルダの古いほう）は、お店の `keeper.py` が部品を読むので残してある
- `bs_*.webp` は橋の中の部品（`girB` `girF` 橋桁の奥と手前、`towB` `towF` 石の塔、`clfL` `clfR` 両岸、`barge` 舟、`cart` 石を積んだ馬車、`w1` `w2` 開通のあとの馬車と、`r` の付いた左向き、`bg` 湖と空）。馬車は6コマを横に並べた1枚で、`bridgeScene` がコマを選ぶ。`inner/` で `python bridge.py -- - 出力先 girB 64 26` のように描く（最後の数は1mの画素数。`tow*` と `clf*` は `17`、`bg` だけは幅で `bg 64 1800`）。大きさを変えたら `bridgeScene` の `SP` も合わせる。`go_m3b.webp` と `go_m6b.webp` はコインの一覧の絵で、アプリの場面を 840×360 で写したもの。`inner.woff2` は橋と城の見出しの書体（Kaisei Decol Bold、OFL）で、使う字だけを入れてある。文を変えたら作り直す
- `wh_*.webp`（観覧車）、`lt_*.webp`（灯台）、`fo_*.webp`（噴水）は、3つの名所の中の部品。`spots/` で描く。`cd spots` のあと `python lm.py -- 素材の場所 出力先 w_wh 64 1`（最後の2つはサンプル数と倍率）。名前は `w_`（`wh` 輪、`legF` `legB` 脚、`g0` `g1` 灯りのないかごとあるかご、`bg` 夜の町、`top` 頂上からの眺め）、`l_`（`bgn` `bgd` 夜と夜明けの海、`tow` 灯台、`rk1`〜`rk3` 岩、`sha` `shb` 船）、`f_`（`fo` 噴水、`nea` `far` 近くと遠くの広場）。アプリに置くときは先頭を `wh_` `lt_` `fo_` に変えて webp にする。どれも水平に構えたカメラで、y=0 の面の1mが同じ画素数になるので、`wheelScene` `lightScene` `founScene` はメートルで並べる。`go_m1` `go_m5` `go_m7` はコインの一覧の絵で、アプリの場面をそのまま 840×360 で写したもの（`go_m7` は左右を反転）。`spot.woff2` は Kaisei Decol Bold（OFL）から、3つの名所の見出しと札の字だけを抜いたもの。文を変えたら作り直す。
- `sh_room.webp`（お店の部屋）、`sh_ct.webp`（帳場）、`sh_n`・`sh_b`・`sh_h`・`sh_q`・`sh_t`（店主の梟。ふつう、まばたき、よろこぶ、考える、話す）、`si_*.webp`（帳場に置く品）、`tree0`・`tree1`（桜の木。つぼみ、満開）はお店の絵。`python keeper.py -- 素材の場所 出力先 owl_n 96 900` のように、このフォルダで描く（`castle.py` の部品を読む。名前はファイルの先頭と `WHAT` の分岐にある）。`si_rest_f` は券入れの手前の面。`owlb.webp`（青い梟）は `arcade/` の梟の色を変えたもの、`shd`・`shn` は効果を見せる画面の後ろに敷く街の昼と夜の絵。`shop.woff2` はお店の見出しの書体（Shippori Mincho B1、`OFL-ShipporiMinchoB1.txt`）で、品の名前などの使う文字だけを入れてある。品の名前を変えたら作り直す

絵を差し替えたら、`index.html` の `TOWN_VER` と `sw.js` の `TOWN` の番号を同じ数だけ上げます。形や高さを変えたときは、`TOWN_META`（高さ÷幅と、区画の中心の位置）も直します。終わったら `node tools/csp.mjs` を実行します。

## 街の背景

街と1棟の絵の後ろは、空と遠くの山（`skyd`・`skye`・`skyn`）と、まわりの地面の2枚を重ねています。地面は `bg4`〜`bg6`（1か月の街。数字は週の数）、`bgw`（今週の街）、`bg1`（1棟の絵）で、末尾に `L` が付くものは明かりだけの絵です。区画と同じ角度と光で描き、位置は `index.html` の `drawBack` に渡す値で合わせています。

```
blender --background --factory-startup --python celt_bg.py -- 素材の場所 出力先 both 40 bg4,bg5,bg6,bgw,bg1,far
python pack_bg.py 出力先 ../../town
```

v153 からは、できた絵を `python sea_bg.py 元の town 出力先`（`pip install bpy numpy pillow scipy`、1枚約10秒）で海辺に描き替えたもの（名前の最後に `s`）を使う。奥の森と谷川は海に、ふちは石の堤と砂浜に、遠くの山は水平線になる。名前の対応は `index.html` の `artFile`。`s` の付かない絵は元の絵で、v152 までの版のためにも残してある。月の街の3枚は、v155 から名前の最後が `t`（海を、1日と泉のすぐ裏まで近づけたもの。`python sea_bg.py 元の town 出力先 bg4,bg5,bg6`）。`s` の3枚は v153、v154 のために残してある。

`spring.webp` は、噴水を見つけるまで同じ場所に出す、はじまりの泉（`diorama/springlot.py`。明かりは `lotL.webp` を使う）。`spotOf` が、1日の区画のすぐ奥に泉（噴水）を置き、観覧車と時計塔がよける。

`wg4.webp`〜`wg6.webp` は、街を歩く画面（v163 から）だけで使う、幅2000の細かい地面。`bg4t`〜`bg6t` から `walk_bg.py` で作る。街の背景を作り直したら、これも作り直す。明かりは `bg4Lt`〜`bg6Lt` を使う。`mgd.webp` は、街に置く冒険者ギルドの石段（`PYTHONPATH=guild python3 diorama/gdstair.py ../../town/lot.webp 出力.webp`）

### 近くで歩く街（v164 から）

「近くで歩く」を押したときの街は、低い所（見下ろす角度28度）から正面に見た絵 `f_名前.webp`（明かりだけの絵は `f_名前L.webp`）を、`index.html` の `streetView`（WebGL2）が奥行きのある地面の上に立てて並べる。建物と名所の形は `celt.py` などと同じで、向きと表面の模様だけが違う。模様は自分で作り、Poly Haven の素材も写真も使わない。

```
pip install bpy numpy pillow scipy
python street_tex.py 模様の場所
python street.py -- 模様の場所 絵の場所 both 20 10_1,10_2,…,m1,…,m9,tr1,tr2,lot   （1枚約10秒。TH=使う計算装置の数）
python street.py -- 模様の場所 絵の場所 top 24 tg0,tg1,tg2,tg3,tg4,tg5             （区画の地面を真上から）
python street_pack.py 絵の場所 模様の場所 ../../town                             （縮めて保存。街のまわり gw4〜gw6 と、草と波の模様 gdt・sdt、名所の地面 tgm も作る）
PYTHONPATH=guild python street_dio.py ../../town                                （泉とギルドの石段）
```

`f_` の絵が無い建物は、全体の街の絵で代わりに出る。建物の形を足したり変えたりしたら、`f_` の絵も作り直す。v165 で直した `tg4`（水路を道の内側へ）と `f_m3`（橋の岸）は、名前の最後に `w` を付けて保存する（`artFile`）。`w` の付かない絵は v164 のためのもの。海岸線を変えたら `street_pack.py` の `so` と `ea` も合わせる。

名所の場所（`spotOf`）を変えたら、`celt_bg.py` の `layout`（`keep`）と海岸線（`shore`）も合わせて描き直します。`soft.py` は、灯台（`m7`）の海の縁と橋（`m3`）の区画の縁を切り落として、背景の水になじませるものです。`pack.py` のあとに使います（`--python soft.py -- 作業の場所`。その中の `t48` から読み、`town` に書く）。

お店で品の効果を見せる `shd2`・`shn2` は、日曜始まりで5週ある月の街を、アプリで幅1200に描いて写したものです。名所の形を変えたら写し直し、`shopFx` の中の位置も合わせます。

### 家の前の飾り（v166 から）

飾り9種類（`yd1`〜`yd9`）は `yard.py` に描き、`street.py` から読む。1枚は1区画の半分の幅。近くの街用は `f_yd番号.webp`、全体の街用は `yd番号.webp`（`ISO=1` を付けて、街と同じ斜めの向きで描く）。明かりの絵（末尾 `L`）は、石灯り（2）と灯りの飾り紐（8）だけにある。番号は利用者の記録に残るので、変えない。写真や外部の模型は使っていない。

v167 からは、同じ `yard.py` に、仕上げの柱の組（`fi1`〜`fi3`、1区画の幅。光るのは `fi3` だけ）と、建築素材の絵（`mt1`〜`mt3`、`f_mt番号.webp` だけ）もある。描き方と縮め方は飾りと同じ。

v170 からは、名所の工事の絵（`kb1`=杭と縄と土台、`kb2`=低い壁と足場、`kb3`=高い足場と骨組み。2区画四方）も `yard.py` にある。夜の明かりはないので、`kb1L` などは透明なだけの絵。どの名所も同じ絵を使い、何が建つかは完成まで分からない。

```
python street.py -- 模様の場所 絵A both 24 yd1,…,yd9          ISO=1 python street.py -- 模様の場所 絵B both 24 yd1,…,yd9     （それぞれ約1分半）
python street_pack.py 絵A 模様の場所 town yd1,…,yd9            ISO=1 python street_pack.py 絵B 模様の場所 town yd1,…,yd9
```

全体の街用を描き直して大きさが変わったら、絵Bの `yd番号.json` の h と base を `index.html` の `TOWN_META` に書く。`town/go_yd.webp` は、コインの一覧の札に使う、近くの街の画面の写し。
