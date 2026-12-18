// minimální service worker – jen kvůli možnosti „přidat na plochu“, nic necachuje
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',()=>{});
