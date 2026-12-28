# 宝石とステンドグラスの画像

`index.html` の `GEMS` に入っている画像の作り方です。形も照明もスクリプトで組み立てていて、外部の素材は使っていません。

Python 3.13 と `pip install bpy pillow numpy`（bpy は Blender 本体、GPL-3.0）が必要です。

```
python render.py big 420 384 0.338       # 塔の宝石（5段階 x 3種類のカット）
python post.py big out                   # L*.webp と S*.webp
PICK=6:31,5:22,5:25 python glass.py glass 64   # ステンドグラスの質感
python glass_post.py glass out           # W*.webp
```

できた WebP を base64 にして `GEMS` を差し替えたら、`node tools/csp.mjs` を実行します。
