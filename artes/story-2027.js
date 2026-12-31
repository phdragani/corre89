// VISUAL 2027 (18/01/2027). Substitui app/story.js, com a mesma chamada: await storyLivrao(item, ano, '4 de janeiro')
window.storyLivrao=async(x,ano,data)=>{
 const W=1080,H=1920,R='#C01528',Y='#F1B30C',B='#0399C9',K='#1D1D1B',C='#F0F0F0',c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d'),SK=-.19;
 const M='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split(' '),q=data.split(' de '),sem=new Date(ano,M.indexOf(q[1]),parseInt(q[0])).getDay();
 // cor do dia: [fundo, lâmina 1, lâmina 2, logo, etiqueta, texto da etiqueta, número]; fim de semana em vermelho
 const seg=[R,Y,B,0,K,C,Y],[f,l1,l2,le,et,tx,nu]=[seg,seg,[Y,R,B,1,K,C,C],[B,Y,R,0,K,C,Y],[K,R,Y,0,Y,K,Y],[C,R,B,1,K,C,Y],seg][sem];
 const F=(s,p)=>g.font=(p?'600 ':'400 ')+s+'px '+(p?'Poppins':'Anton')+',sans-serif';
 await Promise.all(['400 90px Anton','600 40px Poppins'].map(z=>document.fonts.load(z,'Aç9')));
 const im=s=>new Promise((r,e)=>{const i=new Image();i.onload=()=>r(i);i.onerror=e;i.src=s}),[lg,l9]=await Promise.all([im('../logo-ph.png'),im('../logo89.png')]);
 const pol=(k,...p)=>{g.fillStyle=k;g.beginPath();p.forEach((v,i)=>g[i?'lineTo':'moveTo'](v[0],v[1]));g.closePath();g.fill()},larg=t=>g.measureText(t).width;
 const quebra=(t,w)=>{const L=[];for(const p of t.split('\n')){let l='';for(const s of p.split(' ')){const n=l?l+' '+s:s;if(l&&larg(n)>w){L.push(l);l=s}else l=n}L.push(l)}return L};
 const cabe=(t,w,h,max,min,p,e)=>{for(let s=max;;s-=2){F(s,p);const L=quebra(t,w);if(s<=min||L.length*s*e<=h&&L.every(l=>larg(l)<=w))return{s,L}}};
 const incl=(t,x,y,k)=>{g.save();g.transform(1,0,SK,1,x,y);g.fillStyle=k;g.fillText(t,0,0);g.restore()};
 // letra de cartaz: contorno e sombra pretos, inclinada
 const cartaz=(I)=>{g.lineJoin='round';for(const[t,x,y,s]of I)for(let i=22;i>=0;i-=2){F(s);g.save();g.transform(1,0,SK,1,x+i,y+i);g.strokeStyle=K;g.lineWidth=Math.max(18,s*.17);g.strokeText(t,0,0);g.restore()}for(const[t,x,y,s,k]of I){F(s);incl(t,x,y,k)}};
 const faixa=(t,x,y,s,h,k,kt)=>{F(s);const w=larg(t)+64,d=h*-SK;pol(k,[x+d,y],[x+w+d,y],[x+w,y+h],[x,y+h]);incl(t,x+32+(h-s*.86)/2*-SK,y+h-(h-s*.86)/2,kt);return w+d};
 g.fillStyle=f;g.fillRect(0,0,W,H);pol(l1,[130,120],[W,120],[W,425],[750,258]);pol(l2,[0,519],[W,520],[W,775],[858,655],[395,543]);
 for(let j=0;j<60;j++)for(let i=0;i<108;i++){const a=(j/60)*.09;g.fillStyle=f==K?`rgba(255,255,255,${a})`:`rgba(0,0,0,${a})`;g.fillRect(i*10+(j%2)*5,720+j*10,4,4)}
 let logo=lg;if(le){logo=document.createElement('canvas');logo.width=lg.width;logo.height=lg.height;const o=logo.getContext('2d');o.drawImage(lg,0,0);o.globalCompositeOperation='source-in';o.fillStyle=K;o.fillRect(0,0,lg.width,lg.height)}
 g.drawImage(logo,40,190,600,600*lg.height/lg.width);
 // foto de divulgação (campo f do item, com o crédito em fc); sem foto, não há quadro
 let ft=null;if(x.f)try{ft=await im('../'+x.f)}catch(_){}
 if(ft){const qx=716,qy=212,qw=296,qh=364,qd=42,cam=o=>[[qx+qd-o,qy-o],[qx+qw+qd+o,qy-o],[qx+qw+o,qy+qh+o],[qx-o,qy+qh+o]],w=qw+qd,z=Math.max(w/ft.width,qh/ft.height);
  g.save();g.translate(16,16);pol(K,...cam(8));g.restore();pol(f==K?C:K,...cam(8));pol(f==Y?R:Y,...cam(0));
  g.save();g.beginPath();cam(0).forEach((v,i)=>g[i?'lineTo':'moveTo'](...v));g.clip();g.drawImage(ft,qx+w/2-ft.width*z/2,qy+(qh-ft.height*z)*.2,ft.width*z,ft.height*z);
  g.fillStyle='rgba(29,29,27,.8)';g.fillRect(qx,qy+qh-40,w,40);F(22,1);g.fillStyle=C;g.textAlign='center';g.textBaseline='alphabetic';g.fillText('Foto: '+(x.fc||'Divulgação'),qx+qw/2+2,qy+qh-12);g.restore()}
 g.textAlign='left';g.textBaseline='alphabetic';faixa('LIVRÃO · '+data.toUpperCase(),78,440,56,80,et,tx);
 // número e nome
 const n=ano-x.y,I=[];if(!n)I.push(['HOJE',84,800,250,nu]);else{const v=x.v.toUpperCase(),a=n==1?'ANO':'ANOS';F(112);const vw=larg(v),aw=larg(a);F(270);const nw=larg(n),p=84;
  I.push([v,p,800,112,C],[''+n,p+vw+44,800,270,nu],[a,p+vw+nw+88,800,112,C]);}
 const N=cabe(x.n.toUpperCase(),900,385,190,84,0,1.1),hN=N.L.length*N.s*1.1,y0=858+Math.max(0,(385-hN)/2);N.L.forEach((l,i)=>I.push([l,76+(N.L.length-1-i)*N.s*1.1*-SK,y0+N.s*.93+i*N.s*1.1,N.s,C]));
 pol(K,[0,1318],[W,1284],[W,H],[0,H]);cartaz(I);
 if(n){F(112);const vw=larg(x.v.toUpperCase());F(270);const nw=larg(n);faixa(''+x.y,84+vw+nw+88+30,606,46,62,et,tx)}
 // texto, endereço (a figurinha de link cobre a faixa) e 89
 const t=x.t.replace('. Morreu em','.\nMorreu em'),T=cabe(t,920,205,46,30,1,1.36),h=T.L.length*T.s*1.36;g.textAlign='center';F(T.s,1);g.fillStyle=C;T.L.forEach((l,i)=>g.fillText(l,W/2,1340+(205-h)/2+T.s+i*T.s*1.36));
 g.textAlign='left';F(40);const s1='TODAS AS DATAS DO DIA, COM VÍDEOS';incl(s1,(W-larg(s1))/2,1612,C);F(62);const u='phdragani.com.br/corre89',uw=larg(u)+64+20;faixa(u,(W-uw)/2,1632,62,104,Y,K);
 g.drawImage(l9,(W-150)/2,1776,150,150*l9.height/l9.width);
 return{c,min:[N.s,T.s],fim:0}};
