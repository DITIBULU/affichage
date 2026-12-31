/* Copie de secours de l'affichage dans la télé.
   Internet d'abord ; si le wifi est coupé (ou trop lent), on sert la dernière copie connue.
   Les vérifications de mise à jour de la page (fetch) ne passent jamais par la copie. */
const CACHE = "affichage-secours-1";
const BASE = ["index.html", "config.js", "horaires-officiels.js", "hadis-du-jour.js", "logo.jpg"];
const DELAI = 12000;   // au-delà, on utilise la copie si elle existe
const POLICES = ["https://fonts.googleapis.com", "https://fonts.gstatic.com"];

self.addEventListener("install", (e) => {
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(BASE.map((f) => new Request(f, {cache: "reload"})))));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys()
    .then((ks) => Promise.all(ks.filter((k) => k.startsWith("affichage-secours-") && k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});

/* Même fichier quelle que soit la fin d'adresse (?v=…) */
function cle(url) {
  const u = new URL(url);
  if (u.origin !== self.location.origin) return url;
  return u.origin + (u.pathname.endsWith("/") ? u.pathname + "index.html" : u.pathname);
}

async function copie(req) {
  const c = await caches.open(CACHE), r = await c.match(cle(req.url));
  if (!r || req.mode !== "navigate") return r;
  /* prévient la page qu'elle vient de la copie : elle se rechargera au retour d'internet */
  const html = (await r.text()).replace("<head>", "<head><script>window.COPIE_SECOURS=true</" + "script>");
  return new Response(html, {headers: {"Content-Type": "text/html; charset=utf-8"}});
}

self.addEventListener("fetch", (e) => {
  const req = e.request, origine = new URL(req.url).origin;
  if (req.method !== "GET" || (origine !== self.location.origin && !POLICES.includes(origine))) return;
  if (req.mode !== "navigate" && !req.destination) return;   // fetch() de la page : internet seulement

  const reseau = fetch(req).then(async (r) => {
    if (r.ok || r.type === "opaque") {
      const c = await caches.open(CACHE);
      await c.put(cle(req.url), r.clone()).catch(() => {});
      return r;
    }
    return (await copie(req)) || r;
  });
  const lent = new Promise((ok) => setTimeout(ok, DELAI)).then(() => copie(req)).then((r) => r || reseau);
  e.respondWith(Promise.race([reseau, lent]).catch(async (err) => {
    const r = await copie(req);
    if (r) return r;
    throw err;
  }));
});
