/* Service worker del sito hub: navigazioni sempre dalla rete,
   risorse statiche dalla cache con aggiornamento in background. */

const CACHE = "maestro-livio-hub-v8";

const SHELL = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./assets/styles.css",
  "./assets/app.js",
  "./assets/favicon.svg",
  "./assets/icons/icon-192.png",
  "./assets/icons/icon-512.png",
  "./assets/icons/apple-touch-icon.png",
  "./assets/apps/sillabe/icon.png",
  "./assets/apps/sillabe/preview.jpg",
  "./assets/apps/semantica/icon.png",
  "./assets/apps/semantica/preview.jpg",
  "./assets/apps/ritmolab/icon.svg",
  "./assets/apps/ritmolab/preview.jpg",
  "./assets/apps/subitizing/icon.png",
  "./assets/apps/subitizing/preview.jpg",
  "./assets/apps/cubilab/icon.png",
  "./assets/apps/cubilab/preview.jpg",
  "./assets/apps/caawriter/icon.png",
  "./assets/apps/caawriter/preview.jpg"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open(CACHE)
      .then((cache) => cache.addAll(SHELL))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(
          keys
            .filter((key) => key.startsWith("maestro-livio-hub-") && key !== CACHE)
            .map((key) => caches.delete(key))
        )
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const request = event.request;

  if (request.method !== "GET") return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  if (request.mode === "navigate") {
    event.respondWith(
      fetch(request)
        .then((response) => {
          const copy = response.clone();
          caches.open(CACHE).then((cache) => cache.put(request, copy));
          return response;
        })
        .catch(() => caches.match("./index.html"))
    );
    return;
  }

  event.respondWith(
    caches.match(request).then((cached) => {
      const network = fetch(request)
        .then((response) => {
          if (response.ok) {
            const copy = response.clone();
            caches.open(CACHE).then((cache) => cache.put(request, copy));
          }
          return response;
        })
        .catch(() => cached);

      return cached || network;
    })
  );
});
