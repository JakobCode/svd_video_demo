const C = 'factors-0ca4bbd89a', F = ['./', 'index.html', 'manifest.webmanifest', 'icon.png'];
addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(F)).then(() => skipWaiting())));
addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith('factors-') && x != C).map(x => caches.delete(x)))).then(() => clients.claim())));
addEventListener('fetch', e => { if (e.request.method == 'GET') e.respondWith(caches.match(e.request, {ignoreSearch: true}).then(r => r || fetch(e.request))) });
