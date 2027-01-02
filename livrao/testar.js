// Testa se os vídeos do YouTube tocam DENTRO do Livrão (o oembed dá 200 mesmo em vídeo bloqueado).
// Uso no Chrome, com a aba em https://phdragani.com.br/corre89/livrao/DDMM/ :
//   1) await import('../testar.js'); testarDias(['0201','0301'])   ou   testarIds(['id1','id2'])   (não espere: roda em segundo plano)
//   2) a cada 30 s: resultadoTeste()   -> termina quando aparecer "fim sim"; lista só os que falharam.
// "ERRO 150"/"ERRO 101" = dono proibiu tocar em outros sites; "ERRO 100" = saiu do ar; "sem resposta" = teste de novo.
window.T={};window.L=[];window.fimTeste='nao';
window.testarIds=async(ids,par=8,ms=15000)=>{
  fimTeste='nao';ids=[...new Set(ids)];
  const box=document.createElement('div');box.style.cssText='position:fixed;inset:0;z-index:9;background:#000;display:grid;grid-template-columns:repeat(4,1fr);gap:4px';document.body.appendChild(box);
  let k=0;
  const um=id=>new Promise(res=>{
    const f=document.createElement('iframe');f.style.cssText='width:100%;height:220px;border:0';f.allow='autoplay';f.referrerPolicy='strict-origin-when-cross-origin';
    f.src='https://www.youtube-nocookie.com/embed/'+id+'?enablejsapi=1&autoplay=1&mute=1&origin='+encodeURIComponent(location.origin);
    let fim=false;const end=r=>{if(fim)return;fim=true;T[id]=r;removeEventListener('message',h);clearInterval(iv);f.remove();res()};
    const h=e=>{if(e.source!==f.contentWindow)return;let d;try{d=JSON.parse(e.data)}catch(_){return}
      if(d.event=='onError')end('ERRO '+d.info);const st=d.event=='onStateChange'?d.info:d.info&&d.info.playerState;if(st===1)end('ok')};
    addEventListener('message',h);
    const iv=setInterval(()=>{try{f.contentWindow.postMessage(JSON.stringify({event:'listening',id,channel:'widget'}),'*');for(const ev of['onError','onStateChange'])f.contentWindow.postMessage(JSON.stringify({event:'command',func:'addEventListener',args:[ev],id,channel:'widget'}),'*')}catch(_){}},400);
    setTimeout(()=>end('sem resposta'),ms);box.appendChild(f)});
  await Promise.all([...Array(par)].map(async()=>{while(k<ids.length)await um(ids[k++])}));box.remove();fimTeste='sim'};
window.testarDias=async dias=>{L=[];for(const d of dias){const j=await(await fetch('../dias/'+d+'.json',{cache:'reload'})).json();for(const x of j.itens)if(x.p=='yt')L.push([d,x.n,x.i])}await testarIds(L.map(x=>x[2]))};
window.resultadoTeste=()=>['testados '+Object.keys(T).length,'fim '+fimTeste,...Object.keys(T).filter(i=>T[i]!='ok').map(i=>i+' / '+T[i]+' / '+L.filter(x=>x[2]==i).map(x=>x[0]+' '+x[1]).join(', '))];
