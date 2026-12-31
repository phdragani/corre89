// Imagem 1080x1920 de uma efeméride do Livrão, pronta para o story. Uso: await storyLivrao(item, ano, '4 de janeiro')
window.storyLivrao=async(x,ano,data)=>{
 const W=1080,H=1920,K='#111',c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');
 const F=(s,p)=>g.font=(p=='P'?'700 ':p=='p'?'600 ':'400 ')+s+'px '+(p?'Poppins':'Anton')+',sans-serif';
 await Promise.all(['400 90px Anton','700 40px Poppins','600 40px Poppins'].map(f=>document.fonts.load(f,'Aç9')));
 const im=s=>new Promise((r,e)=>{const i=new Image();i.onload=()=>r(i);i.onerror=e;i.src=s});
 const[lg,l9]=await Promise.all([im('../logo-ph.png'),im('../logo89.png')]);
 const quebra=(t,w)=>{const L=[];for(const p of t.split('\n')){let l='';for(const s of p.split(' ')){const n=l?l+' '+s:s;if(l&&g.measureText(n).width>w){L.push(l);l=s}else l=n}L.push(l)}return L};
 const cabe=(t,w,h,max,min,p,e)=>{for(let s=max;;s-=2){F(s,p);const L=quebra(t,w);if(s<=min||L.length*s*e<=h&&L.every(l=>g.measureText(l).width<=w))return{s,L,h:L.length*s*e}}};
 const cx=(x,y,w,h,f,b=8,s=14)=>{g.fillStyle=K;g.fillRect(x+s,y+s,w,h);g.fillRect(x,y,w,h);g.fillStyle=f;g.fillRect(x+b,y+b,w-2*b,h-2*b)};
 const bola=(x,y,r,f)=>{g.fillStyle=f;g.beginPath();g.arc(x,y,r,0,7);g.fill()};
 g.fillStyle='#C01528';g.fillRect(0,0,W,H);bola(1010,20,230,'#F1B30C');bola(40,1800,330,'#0399C9');
 g.strokeStyle='rgba(0,0,0,.06)';g.lineWidth=10;for(let i=-H;i<W;i+=26){g.beginPath();g.moveTo(i,H);g.lineTo(i+H,0);g.stroke()}
 // cabeçalho
 g.textBaseline='alphabetic';g.textAlign='left';F(92);const lw=g.measureText('LIVRÃO DO').width,L=420,hx=(W-lw-26-L)/2;
 g.fillStyle=K;g.fillText('LIVRÃO DO',hx+6,366);g.fillStyle='#fff';g.fillText('LIVRÃO DO',hx,360);
 g.drawImage(lg,hx+lw+26,264,L,L*lg.height/lg.width);
 F(44,'P');const dw=g.measureText(data).width+72;g.beginPath();g.roundRect((W-dw)/2,436,dw,78,39);g.fillStyle='#0399C9';g.fill();g.lineWidth=7;g.strokeStyle=K;g.stroke();g.fillStyle='#fff';g.textAlign='center';g.fillText(data,W/2,491);
 // idade + cartão
 const n=ano-x.y,X=80,B=W-160,nome=x.n.toUpperCase(),t=x.t.replace('. Morreu em','.\nMorreu em');
 const N=cabe(nome,B-100,340,130,54,'',1.16),T=cabe(t,B-100,300,46,32,'p',1.38),ah=300,ch=N.h+T.h+118,y0=Math.max(560,560+(930-ah-ch)/2);
 cx(X,y0,B,ah+ch-8,'#fff');g.fillStyle='#F1B30C';g.fillRect(X+8,y0+8,B-16,ah-8);g.fillStyle=K;g.fillRect(X,y0+ah,B,8);
 g.fillStyle='#C01528';if(!n){F(220);g.fillText('HOJE',W/2,y0+242)}else{
  const v=x.v.toUpperCase(),a=n==1?'ANO':'ANOS';F(250);const nw=g.measureText(n).width;F(96);const vw=g.measureText(v).width,aw=g.measureText(a).width,q=30;let p=(W-nw-vw-aw-2*q)/2;g.textAlign='left';
  g.fillStyle=K;g.fillText(v,p,y0+236);F(250);g.fillStyle='#C01528';g.fillText(n,p+vw+q,y0+256);F(96);g.fillStyle=K;g.fillText(a,p+vw+nw+2*q,y0+236);F(40,'P');g.fillText('('+x.y+')',p+vw+nw+2*q,y0+118)}
 g.textAlign='center';g.fillStyle=K;let y=y0+ah+44;F(N.s);N.L.forEach(l=>{y+=N.s*1.16;g.fillText(l,W/2,y-N.s*.12)});y+=22;F(T.s,'p');T.L.forEach(l=>{y+=T.s*1.38;g.fillText(l,W/2,y-T.s*.2)});
 // rodapé
 g.fillStyle='#fff';F(36,'P');g.fillText('Todas as datas de '+data+', com vídeos:',W/2,1572);
 F(56,'P');const u='phdragani.com.br/corre89',uw=g.measureText(u).width+70;cx((W-uw)/2,1598,uw,100,'#F1B30C',7,9);g.fillStyle=K;g.fillText(u,W/2,1667);
 g.drawImage(l9,W-250,1750,170,170*l9.height/l9.width);
 return{c,min:[N.s,T.s],fim:y0+ah+ch}};
