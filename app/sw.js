// aviso do Corre 89: a mensagem chega sem texto; às 14h avisa que o programa começou, fora disso confirma que o aviso foi ligado
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('push',e=>{const d=new Date(Date.now()-108e5),m=d.getUTCHours()*60+d.getUTCMinutes(),no=d.getUTCDay()%6>0&&m>=835&&m<1020;
 e.waitUntil(self.registration.showNotification(no?'Corre 89 no ar!':'Aviso ligado',{body:no?'Com PH Dragani, até as 17h, na 89 A Rádio Rock. Toque para assistir.':'Você vai receber um aviso às 14h, de segunda a sexta, quando o Corre 89 começar.',icon:'icone-192.png',tag:'corre89',renotify:true}))});
self.addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil(self.clients.matchAll({type:'window',includeUncontrolled:true}).then(L=>{const c=L.find(x=>x.url.includes('/corre89/app/'));return c?c.focus():self.clients.openWindow('./')}))});
