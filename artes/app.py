# Gera og/app.jpg (prévia do link do app) a partir de og/ao-vivo-v2.jpg. Uso: python3 artes/app.py
import os
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.dirname(__file__)+'/..')+'/'
H=f'''<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{position:relative;width:1200px;height:630px;overflow:hidden;background:#000}}body>*{{position:absolute}}</style>
<img src="file://{R}og/ao-vivo-v2.jpg" style="left:0;top:0"><div style="left:0;top:492px;width:700px;height:122px;background:#000"></div>
<div style="left:44px;top:492px;height:62px;padding:0 20px;background:#F1B30C;color:#111;font:400 38px/62px Anton;letter-spacing:.01em;white-space:nowrap">ASSISTA E OUÇA NO APP</div>
<div style="left:44px;top:564px;color:#fff;font:700 27px/38px Poppins;white-space:nowrap">Paradas, colunas, Livrão e notícias</div>'''
open('/tmp/arte.html','w').write(H)
with sync_playwright() as p:
 b=p.chromium.launch();g=b.new_page(viewport={'width':1200,'height':630});g.goto('file:///tmp/arte.html');g.wait_for_timeout(500);g.screenshot(path=R+'og/app.jpg',type='jpeg',quality=90)
