# Gera o logo com "com PH Dragani", as thumbs (og/) e os stories das paradas (stories/). Uso: python3 artes/gerar.py
import re,os
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.dirname(__file__)+'/..')+'/';F='file://'+R
SVG=dict(re.findall(r"^ (\w\w):\['[^']*','(<svg.*?</svg>)'\]",open(R+'index.html').read(),re.M));assert len(SVG)==6
D=[('active-eua','SEGUNDA','Parada<br>Active Rock','Estados Unidos'),('alternative-eua','TERÇA','Parada<br>Alternative Rock','Estados Unidos'),('active-canada','QUARTA','Parada<br>Active Rock','Canadá'),('alternative-canada','QUINTA','Parada<br>Alternative Rock','Canadá'),('novidades','SEXTA','Novidades que mais<br>se destacaram na semana','Nas rádios de rock dos Estados Unidos'),('index','TODAS AS PARADAS','Playlists<br>das paradas','EUA · Canadá · Novidades')]
FT='<meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@700&display=swap" rel="stylesheet">'
BASE=FT+'''<style>*{box-sizing:border-box;margin:0}body{position:relative;overflow:hidden;background:#C01528;font:700 26px Poppins;color:#fff}.a{position:absolute}.c{border-radius:50%}
.st{inset:0;background:repeating-linear-gradient(135deg,rgba(0,0,0,.05) 0 7px,transparent 7px 17px)}h1{font:400 1px Anton;letter-spacing:.01em;text-shadow:5px 5px 0 #111;white-space:nowrap;text-transform:uppercase}
.lg{filter:drop-shadow(5px 5px 0 #111)}.tag{background:#0399C9;border:4px solid #111;border-radius:99px;letter-spacing:.04em;padding:0 24px;height:54px;line-height:46px}
.bx{background:#F1B30C;border:5px solid #111;box-shadow:6px 6px 0 #111;color:#C01528;font-family:Anton;font-weight:400;letter-spacing:.01em;white-space:nowrap;text-transform:uppercase;padding:0 23px}
.ph{object-fit:cover;border:5px solid #111;padding:12px;background:#F1B30C;box-shadow:7px 7px 0 #111}
.col{display:flex;flex-direction:column;align-items:center}
.b{display:grid;grid-template-columns:repeat(3,292px);grid-auto-rows:98px;gap:14px}.b div{border-radius:18px;border:4px solid #111;box-shadow:5px 5px 0 #111;display:grid;place-items:center}
.sp{background:#1DB954;color:#111}.yt{background:#F00}.dz{background:#A238FF}.am{background:#00A8E1;color:#111}.td{background:#000}.ap{background:#FA243C}
.sp svg{width:182px}.yt svg{width:200px}.dz svg{width:190px}.am svg{width:88px}.td svg{width:196px}.ap svg{width:188px}</style>'''
def og(id,tag,t,s):
 n=id=='novidades';tg=tag if id=='index' else tag+' · TOP 20';fs,lh=(60,70) if n else (82,96);bf,bh=(36,64) if n else (42,76)
 return BASE+f'''<body style="width:1200px;height:630px"><div class="a c" style="background:#F1B30C;width:400px;height:400px;left:890px;top:-122px"></div><div class="a c" style="background:#0399C9;width:340px;height:340px;left:-120px;top:450px"></div><div class="a st"></div>
<div class="a" style="left:70px;top:0;height:630px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center"><img class="lg" src="{F}logo-ph.png" style="width:470px;margin-left:-6px"><div class="tag" style="margin:16px 0 12px">{tg}</div><h1 style="font-size:{fs}px;line-height:{lh}px">{t}</h1><div class="bx" style="margin-top:14px;font-size:{bf}px;height:{bh}px;line-height:{bh-10}px">{s}</div></div>
<img class="a ph" src="{F}ph.jpg" style="left:793px;top:90px;width:334px;height:334px"><img class="a" src="{F}logo89.png" style="left:850px;top:458px;width:220px">'''
def story(id,tag,t,s):
 n=id=='novidades';fs,lh=(88,108) if n else (108,122);bf,bh=(50,86) if n else (62,100)
 return BASE+f'''<body style="width:1080px;height:1920px"><div class="a c" style="background:#F1B30C;width:600px;height:600px;left:640px;top:-140px"></div><div class="a c" style="background:#0399C9;width:520px;height:520px;left:-200px;top:1280px"></div><div class="a st"></div>
<div class="a col" style="left:0;width:1080px;top:195px"><img class="lg" src="{F}logo-ph.png" style="width:660px;margin-left:-60px"><div class="tag" style="margin:18px 0 10px;font-size:36px;height:70px;line-height:62px;padding:0 34px">{tag}</div><h1 style="font-size:{fs}px;line-height:{lh}px;text-align:center">{t}</h1><div class="bx" style="margin-top:14px;font-size:{bf}px;height:{bh}px;line-height:{bh-10}px">{s}</div></div>
<div class="a" style="left:0;width:1080px;top:912px;display:flex;gap:48px;justify-content:center;align-items:center"><img class="ph" src="{F}ph.jpg" style="width:270px;height:270px"><img src="{F}logo89.png" style="width:320px"></div>
<div class="a col" style="left:0;width:1080px;top:1188px"><h1 style="font-size:58px;line-height:76px">Ouça a playlist</h1><div class="b" style="margin-top:10px">{''.join(f'<div class="{k}">{v}</div>' for k,v in SVG.items())}</div>
<div style="margin:18px 0 12px;border:24px solid transparent;border-top:34px solid #fff;border-bottom:0"></div><div style="width:630px;height:130px;border:5px dashed #fffc;border-radius:34px"></div></div>'''
with sync_playwright() as p:
 b=p.chromium.launch()
 def shot(h,w,hh,o,**k):
  open('/tmp/arte.html','w').write(h);g=b.new_page(viewport={'width':w,'height':hh});g.goto('file:///tmp/arte.html');g.wait_for_timeout(700);g.screenshot(path=R+o,**k);g.close()
 L=f'<img src="{F}logo-branco.png" style="position:absolute;left:0;top:0">'
 shot(FT+f'<body style="margin:0;color:#f0f0f0">{L}{L}<div style="position:absolute;left:121px;top:200px;font:400 78px/98px Anton;white-space:nowrap">com PH Dragani</div>',900,300,'logo-ph.png',omit_background=True)
 for d in D:
  shot(og(*d),1200,630,f'og/{d[0]}-v4.jpg',type='jpeg',quality=90)
  if d[0]!='index': shot(story(*d),1080,1920,f'stories/{d[0]}.png')
