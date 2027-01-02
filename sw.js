/* Knowlet — Service Worker (オフライン対応) */
const CACHE = "dq-cache-v159"; /* 更新時は index.html の APP_VERSION と同じ番号にする */
const ARC = "kn-arcade-2"; /* 遊技場の絵と音。版が上がっても消さない。差し替えたら index.html の ARC_VER と同じ番号にする */
const TOWN = "kn-town-2"; /* 街の建物の絵。同じく消さない。差し替えたら index.html の TOWN_VER と同じ番号にする */
const SOUND = "kn-sound-1"; /* BGMと操作音。同じく消さない。差し替えたら index.html の SOUND_VER と同じ番号にする */
const ASSETS = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./icon-180.png",
  "./icon-192.png",
  "./icon-512.png"
];

self.addEventListener("install", (e) => {
  e.waitUntil(
    caches.open(CACHE)
      .then((c) => c.addAll(ASSETS.map((u) => new Request(u, { cache: "reload" }))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE && k !== ARC && k !== TOWN && k !== SOUND).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);

  // クラウド同期(GitHub API / Gist raw)はキャッシュせず常にネットワークへ
  if (url.hostname === "api.github.com" || url.hostname === "gist.githubusercontent.com") return;

  // sw.js 自体（版数チェックに使う）はキャッシュしない
  if (url.origin === location.origin && url.pathname.endsWith("/sw.js")) return;

  // アプリ本体は、保存済みの版をすぐ開く（通信を待つ間の白い画面をなくす）。最新版は裏で取得し、次に開いたときに使う。
  // 新しい版があることは、画面上のお知らせ（checkUpdate）で伝える
  const root = new URL("./", self.location).pathname;
  if (req.mode === "navigate" && url.origin === location.origin && (url.pathname === root || url.pathname === root + "index.html")) {
    const store = caches.open(CACHE);
    const net = () => fetch("./index.html", { cache: "no-cache" }).then((resp) => {
      if (!resp.ok || resp.redirected) return resp;
      const copy = resp.clone();
      return store.then((c) => c.put("./index.html", copy)).catch(() => {}).then(() => resp);
    });
    const hit = store.then((c) => c.match("./index.html")).catch(() => undefined);
    e.waitUntil(hit.then((r) => r && net()).catch(() => {}));
    e.respondWith(hit.then((r) => r || net()));
    return;
  }

  // そのほかのHTMLドキュメントはネットワーク優先。GitHub Pages の約10分のキャッシュを使わず毎回最新を確認する。
  // ただし電波が弱く 3.5 秒たっても届かないときは、保存済みの版をすぐ表示する（最新版は裏で取得して次回に反映）。
  // 404/500 などのときも保存済みの版を表示する（更新作業中の一瞬のエラー対策）
  if (req.mode === "navigate" || req.destination === "document") {
    const fromCache = () => caches.match(req).then((r) => r || caches.match("./index.html"));
    const net = fetch(req, { cache: "no-cache" }).then((resp) => {
      if (resp && resp.ok) {
        const copy = resp.clone();
        return caches.open(CACHE).then((c) => c.put(req, copy)).catch(() => {}).then(() => resp);
      }
      return resp;
    });
    e.waitUntil(net.catch(() => {}));
    e.respondWith(new Promise((resolve) => {
      let done = false;
      const finish = (r) => { if (!done && r) { done = true; resolve(r); } };
      const timer = setTimeout(() => { fromCache().then(finish); }, 3500);
      net.then((resp) => {
        if (resp && (resp.ok || resp.type === "opaqueredirect")) { clearTimeout(timer); finish(resp); return; }
        fromCache().then((r) => { clearTimeout(timer); finish(r || resp); });
      }).catch(() => {
        fromCache().then((r) => { clearTimeout(timer); finish(r || Response.error()); });
      });
    }));
    return;
  }

  // 遊技場の絵と音、街の建物の絵、BGMと操作音。使ったときに保存し、次からは保存済みを使う
  const kept = url.origin !== location.origin ? "" : url.pathname.includes("/arcade/") ? ARC : url.pathname.includes("/town/") ? TOWN : url.pathname.includes("/sound/") ? SOUND : "";
  if (kept) {
    e.respondWith(caches.open(kept).then((c) => c.match(req).then((hit) => hit || fetch(req).then((resp) => {
      if (resp && resp.ok) c.put(req, resp.clone()).catch(() => {});
      return resp;
    }))));
    return;
  }

  // cache-first（オフライン優先）。取得できた同一オリジンGETは追加キャッシュ
  e.respondWith(
    caches.match(req).then((cached) =>
      cached ||
      fetch(req).then((resp) => {
        if (resp && resp.ok && url.origin === location.origin) {
          const copy = resp.clone();
          caches.open(CACHE).then((c) => c.put(req, copy));
        }
        return resp;
      }).catch(() => caches.match("./index.html"))
    )
  );
});
