# Gera as páginas do Livrão. Uso: python3 livrao/gerar.py 2412 2512 ...  (lê livrao/dias/DDMM.json)
import json,html,sys,os
from urllib.parse import quote
try: from playwright.sync_api import sync_playwright
except ImportError: sync_playwright=None
RR=os.path.abspath(os.path.dirname(__file__)+'/..')+'/'
B='https://phdragani.com.br/corre89/'
MES='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
def gerar(slug):
 d=json.load(open(RR+f'livrao/dias/{slug}.json'));dd,mm=int(slug[:2]),int(slug[2:]);d['data']=f"{dd}{'º' if dd==1 else ''} de {MES[mm-1]}"
 e=html.escape;url=f"{B}livrao/{d['slug']}/"
 def emb(t,i,n):
     if not t: return ''
     if t=='sp': return f'<iframe class="sp" title="{e(n)} no Spotify" src="https://open.spotify.com/embed/{i}?theme=0" height="152" loading="lazy" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"></iframe>'
     return f'<iframe class="yt" title="Vídeo: {e(n)}" src="https://www.youtube-nocookie.com/embed/{i}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'
 def foto(x): return f'<img src="../../{x["f"]}" alt="Foto de {e(x["n"])}" style="display:block;width:100%;aspect-ratio:16/9;object-fit:contain;background:var(--red);border-top:4px solid var(--k)">'
 def card(x):
     n=d['ano']-x['y'];idade=f'<small>{x["v"]}</small><b>{n}</b><small>{"ano" if n==1 else "anos"}</small><small class="an">({x["y"]})</small>' if n else '<small class="hj">hoje</small>'
     return f'<article><div class="top"><div class="i" data-y="{x["y"]}" data-v="{x["v"]}">{idade}</div><div class="t"><h2>{e(x["n"])}</h2><p>{e(x["t"]).replace(". Morreu em",".<br>Morreu em")}</p></div></div>{foto(x) if x.get("f") else emb(x["p"],x["i"],x["n"])}</article>'
 cards='<div class="g">'+''.join(map(card,d['itens']))+'</div>'
 desc=', '.join(x.strip('“”') for x in d['og'][:4])+' e todas as datas de '+d['data']+'.'
 FORM='https://docs.google.com/forms/d/e/1FAIpQLSfFX3W3wGdXlnVm0vO_sPu-Ha8Bsf-5O9Tplwv3dhQEFzl0Tg/viewform?usp=pp_url&amp;entry.1425951259='+quote(d['data'])
 P=f'''<!DOCTYPE html>
 <html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
 <title>Livrão do Corre 89 – {d["data"]}</title><meta name="description" content="{e(desc)}">
 <meta property="og:type" content="website"><meta property="og:site_name" content="Corre 89"><meta property="og:title" content="Livrão do Corre 89 – {d["data"]}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{url}og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
 <link rel="icon" href="{B}og/icon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
 <style>
 :root{{--red:#C01528;--yel:#F1B30C;--blue:#0399C9;--k:#111}}*{{box-sizing:border-box;min-width:0}}
 body{{margin:0;background:var(--red);color:#fff;font:16px/1.5 Poppins,system-ui,sans-serif;overflow-x:clip}}h1,h2{{font:400 1em/1.1 Anton,Impact,sans-serif;margin:0;text-transform:uppercase}}p{{margin:0}}a{{color:inherit}}
 :focus-visible{{outline:3px solid var(--yel);outline-offset:3px}}
 header{{position:relative;overflow:hidden;padding:26px 16px 24px}}header::before{{content:"";position:absolute;right:-90px;top:-110px;width:270px;height:270px;border-radius:50%;background:var(--yel)}}
 .w{{max-width:1040px;margin:0 auto;position:relative}}header h1{{display:flex;flex-wrap:wrap;align-items:flex-start;gap:8px 12px;font-size:34px;text-shadow:3px 3px 0 var(--k)}}header img{{width:200px;height:auto;filter:drop-shadow(2px 2px 0 #111)}}
 .d{{display:inline-block;margin-top:14px;background:var(--blue);border:3px solid var(--k);border-radius:99px;padding:4px 18px;font-weight:700;font-size:18px}}
 main{{padding:22px 16px 36px}}.s{{font-size:38px;text-shadow:3px 3px 0 var(--k);margin:26px 0 16px}}main .s:first-child{{margin-top:6px}}article{{break-inside:avoid;margin:0 6px 24px 0}}@media(min-width:820px){{.g{{columns:2;column-gap:22px}}header h1{{font-size:52px}}header img{{width:280px}}}}
 article{{background:#fff;color:var(--k);border:4px solid var(--k);box-shadow:6px 6px 0 var(--k)}}.top{{display:flex;min-height:88px}}iframe{{border-top:4px solid var(--k)!important}}
 .i{{flex:none;width:86px;background:var(--yel);border-right:4px solid var(--k);text-align:center;padding:8px 0;display:flex;flex-direction:column;justify-content:center}}.i b{{font:400 46px/1.05 Anton,Impact,sans-serif;color:var(--red)}}.i .hj{{font-size:22px!important;color:var(--red)}}.i small{{font-weight:700;font-size:13px;line-height:1.1}}.i .an{{margin-top:4px}}
 .t{{padding:12px 14px;align-self:center}}h2{{font-size:27px;overflow-wrap:break-word}}.t p{{margin-top:4px;font-size:15px}}
 iframe{{display:block;width:100%;border:0;box-sizing:content-box;background:#222}}.sp{{height:152px}}.yt{{aspect-ratio:16/9;height:auto}}
 .a{{display:grid;gap:12px;margin-top:30px;max-width:520px;margin-inline:auto}}.a button,.a a{{font:700 17px Poppins,sans-serif;min-height:54px;border:4px solid var(--k);box-shadow:5px 5px 0 var(--k);background:var(--yel);color:var(--k);text-align:center;text-decoration:none;display:grid;place-items:center;cursor:pointer;border-radius:0}}.a a{{background:#fff;padding:8px 12px}}.a .f{{background:var(--yel)}}
 footer{{background:var(--k);padding:26px 16px;text-align:center;font-size:15px}}footer img{{width:110px;margin:12px auto 0;display:block}}
 </style></head><body>
 <header><div class="w"><h1>Livrão do <img src="../../logo-ph.png" alt="Corre 89 com PH Dragani" width="900" height="300"></h1><span class="d">{d["data"]}</span></div></header>
 <main><div class="w">{cards}<div class="a"><a class="f" href="{FORM}" target="_blank" rel="noopener">Faltou alguma informação? Conta pra gente!</a><a href="../../ao-vivo/">Ouvir o Corre 89 ao vivo</a></div></div></main>
 <footer>De segunda a sexta, das 14h às 17h, na<img src="../../logo89.png" alt="89 A Rádio Rock"></footer>
 <script>(()=>{{const h=new Date(),a=Math.max({d['ano']},h.getFullYear()-(h<new Date(h.getFullYear(),{mm-1},{dd})?1:0));document.querySelectorAll('.i').forEach(c=>{{const n=a-c.dataset.y;if(n>0)c.innerHTML='<small>'+c.dataset.v+'</small><b>'+n+'</b><small>'+(n==1?'ano':'anos')+'</small><small class="an">('+c.dataset.y+')</small>'}})}})()</script>
 <script>(function(){{try{{if(navigator.webdriver)return;var u='https://corre89.goatcounter.com/count?p='+encodeURIComponent(location.pathname)+'&t='+encodeURIComponent(document.title)+'&r='+encodeURIComponent(document.referrer||'')+'&s='+encodeURIComponent(screen.width+','+screen.height+','+(window.devicePixelRatio||1))+'&rnd='+Math.random().toString(36).slice(2);if(!(navigator.sendBeacon&&navigator.sendBeacon(u)))new Image().src=u}}catch(_){{}}}})();</script></body></html>'''
 O=RR+f'livrao/{d["slug"]}/';os.makedirs(O,exist_ok=True);open(O+'index.html','w').write(P)
 R='file://'+RR
 nm=''.join(f'<li>{e(x)}</li>' for x in d['og'])
 G=f'''<meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@700&display=swap" rel="stylesheet"><style>*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1200px;height:630px;position:relative;overflow:hidden;background:#C01528;color:#fff;font:700 25px Poppins}}.x{{position:absolute}}ul{{list-style:none}}li{{font:400 47px/1.32 Anton;text-transform:uppercase;text-shadow:4px 4px 0 #111;white-space:nowrap}}</style>
 <div class=x style="background:#F1B30C;width:400px;height:400px;border-radius:50%;left:890px;top:-122px"></div><div class=x style="background:#0399C9;width:340px;height:340px;border-radius:50%;left:-120px;top:450px"></div><div class=x style="inset:0;background:repeating-linear-gradient(135deg,rgba(0,0,0,.05) 0 7px,transparent 7px 17px)"></div>
 <div class=x style="left:70px;top:62px;font:400 72px/90px Anton;text-shadow:5px 5px 0 #111">LIVRÃO DO</div><img class=x src="{R}logo-ph.png" style="left:372px;top:60px;width:430px;filter:drop-shadow(5px 5px 0 #111)">
 <div class=x style="left:70px;top:172px;padding:0 24px;height:54px;line-height:46px;background:#0399C9;border:4px solid #111;border-radius:99px;font-size:26px">{d["data"]}</div><ul class=x style="left:70px;top:246px">{nm}</ul>
 <img class=x src="{R}ph.jpg" style="left:823px;top:187px;width:300px;height:300px;object-fit:cover;border:5px solid #111;padding:11px;background:#F1B30C;box-shadow:7px 7px 0 #111"><img class=x src="{R}logo89.png" style="left:1010px;top:526px;width:113px">'''
 open('/tmp/og.html','w').write(G)
 if not sync_playwright: print('AVISO: sem playwright, og.jpg nao foi refeito');return
 with sync_playwright() as p:
     b=p.chromium.launch();g=b.new_page(viewport={'width':1200,'height':630});g.goto('file:///tmp/og.html');g.wait_for_timeout(900);g.screenshot(path=O+'og.jpg',type='jpeg',quality=88)
     for w in(360,1100):
         g=b.new_page(viewport={'width':w,'height':800});g.goto('file://'+O+'index.html');g.wait_for_timeout(900);assert g.evaluate('document.documentElement.scrollWidth')<=w;g.screenshot(path=f'/tmp/l{slug}-{w}.png')
for s in sys.argv[1:]: gerar(s);print('ok',s)
