/* Sovereign service worker — cache-first shell */
var CACHE='sovereign-v5';
var SHELL=['./','./index.html','./ide.html','./manifest.json','./icon-192.png','./icon-512.png'];

self.addEventListener('install',function(e){
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(SHELL).catch(function(){})}));
});

self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.filter(function(k){return k!==CACHE}).map(function(k){return caches.delete(k)}));
  }).then(function(){return self.clients.claim()}));
});

self.addEventListener('fetch',function(e){
  var r=e.request;
  if(r.method!=='GET')return;
  if(new URL(r.url).origin!==location.origin)return;
  if(r.mode==='navigate'){
    e.respondWith(fetch(r).catch(function(){return caches.match('./index.html')}));
    return;
  }
  e.respondWith(caches.match(r).then(function(hit){
    return hit||fetch(r).then(function(res){
      var copy=res.clone();
      caches.open(CACHE).then(function(c){c.put(r,copy)});
      return res;
    });
  }));
});
