# BGMと操作音

`sound/` の mp3 は、このアプリのために作ったもの。曲は新しく作曲し、既成の曲や伝統曲の旋律は使っていない。

- `eng.py`=楽器の音を鳴らして重ねる部品、`songs.py`=6曲、`battle.py`=戦いの曲の部品と3曲（使うのは `saidan`）、`hall.py`=冒険者ギルドの広間の曲（`guild`）、`places.py`=名所とお店の8曲（`bgm_fountain` など）、`sfx.py`=操作音（アプリで使うのは「竪琴」の `harp`）
- `/tmp/w` に置いて `python songs.py machi` のように動かす。numpy、scipy、soundfile、ffmpeg と、下の素材を展開したフォルダ（`eng.py` と `sfx.py` の先頭のパス）が要る
- 曲は前後に0.3秒の余白をつけ、0.3秒から1周分を繰り返す。1周の長さは `index.html` の `BGMS`（ギルドの2曲は `GD_BGM`、名所とお店の8曲は `PLACE_BGM`）の `len`。今ある曲名を変えずに新しいファイルを足すだけなら、番号は上げなくてよい

## 素材と利用条件（すべて CC0 1.0。再配布と商用利用ができ、出典の表示は義務ではない）

| 素材 | 使った所 | 入手元 | 条件を確かめた所 |
|---|---|---|---|
| VSCO 2 Community Edition（Versilian Studios） | 曲、操作音 | npm `tiny-orchestra` 0.2.0 の `samples/` | github.com/sgossner/VSCO-2-CE、同梱の CREDITS.md |
| VCSL（Versilian Studios） | 「石橋の町」と名所の曲（橋など）のツィター | npm `@kition/resource-instruments-zither` 1.0.0 | github.com/sgossner/VCSL、同梱の LICENSE.txt |

`sfx.py` にある「木と本」「硝子」は見本だけで使った案で、Kenney（kenney.nl、CC0）の効果音を使う。アプリには入れていない。

`sound/` のファイルを差し替えたら、`index.html` の `SOUND_VER` と `sw.js` の `SOUND` の番号を同じ数だけ上げる。
