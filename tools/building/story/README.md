# 物語の場面の絵

`town/st_tsugo.webp`（150×178 が横に2枚。立つ、杖をかかげる）は、月の終わりの場面に出る「晦（つごもり）」の絵です。形、色、模様はすべてこのフォルダのスクリプトで作ったオリジナルで、外の素材は使っていません。

```
pip install bpy numpy pillow
python tsugo.py 出力先
```

`../guild/spr.py` の部品を使います。出力先に `st_tsugo.webp` ができるので、`town/` に置きます。月の輪の中心は、絵の左から74、上から52の所です。変えたら `index.html` の `openStory` の `boss` の位置を合わせます。

場面のほかの絵（街、噴水、時計塔、住人、主人公）は、アプリの絵をそのまま使っています。街の絵は、月の街と同じ並べ方（`storyTown`）でその人の記録から描きます。

## 2回目の章（v146 から）

- `python tsugo6.py 出力先`（約35秒）=戦いの晦6枚（待つ2、力をためる、襲う、ひるむ、ひざをつく）。できた `gd_tsugo.webp` を `town/` に置き、表示される位置を `index.html` の `GD_TS` に入れる
- `python font.py KaiseiDecol-Bold.ttf の場所`（`pip install fonttools brotli`）=場面の書体 `town/st_kn2.woff2`。Kaisei Decol（OFL、github.com/google/fonts の ofl/kaiseidecol）から、「物語」と「霧の中の名所」の節、住人の名前に出る字だけを抜き出す。**せりふに新しい字を足したら作り直し**、ファイル名を変える
- 依頼板の7枚目は、蒼月の依頼書の紙（`gd_paper_c.webp`）を CSS で暗くして、板の絵の上に重ねている
- 順番と条件は `index.html` の「物語」の節の先頭と `storyNext`。検査は `node tools/consistency/story.js`
