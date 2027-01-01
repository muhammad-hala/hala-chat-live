/* HALA_GIFTS_12_NEW_V1 */
const CACHE='hala-chat-v26-security-audit5-20270101'; /* AUDIT5 */ /* HALA_BAN_FIX6_V1 */
self.addEventListener('install',e=>{self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>clients.claim()))});
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  const u=new URL(e.request.url);
  const isPage=u.pathname.endsWith('/')||u.pathname.endsWith('index.html'); /* AUDIT4: never cache admin/other navigations as index */
  if(isPage){
    /* Pages: always fresh from network, cached copy only as offline fallback */
    e.respondWith(fetch(e.request,{cache:'no-store'}).then(r=>{
      if(r.ok){ const copy=r.clone(); /* AUDIT5 never cache an error page as the app */
        caches.open(CACHE).then(c=>c.put('index.html',copy)).catch(()=>{}); }
      return r;
    }).catch(()=>caches.match('index.html')));
  }else{
    e.respondWith(fetch(e.request).catch(()=>caches.match(e.request)));
  }
});
/* HALA_PUSH_V1: إشعارات الدفع — بتوصلك والتطبيق/المتصفح مسكر */
self.addEventListener('push',e=>{
  let d={title:'حلا شات',body:'عندك إشعار جديد',url:'./',tag:'hala'};
  try{ if(e.data) d=Object.assign(d,e.data.json()); }catch(err){ try{ d.body=e.data.text(); }catch(e2){} }
  e.waitUntil(self.registration.showNotification(d.title,{
    body:d.body,tag:d.tag,icon:'icon-192.png',badge:'icon-192.png',
    dir:'rtl',lang:'ar',data:{url:d.url||'./'}
  }));
});
self.addEventListener('notificationclick',e=>{
  e.notification.close();
  let url=(e.notification.data&&e.notification.data.url)||'./';
  try{ const u=new URL(url,self.location.origin); url=(u.origin===self.location.origin)?u.href:'./'; }catch(err){ url='./'; } /* AUDIT5 */
  e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(list=>{
    for(const c of list){ if('focus' in c) return c.focus(); }
    if(clients.openWindow) return clients.openWindow(url);
  }));
});

/* HALA_BAN_FIX7_V1 */
