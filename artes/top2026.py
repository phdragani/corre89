# TOP 25 de 2026 (Mediabase Year-To-Date): app/top2026.json, páginas 2026/<parada>/, thumbs, stories e capas. Uso: python3 artes/top2026.py
import re,os,json
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.dirname(__file__)+'/..')+'/';F='file://'+R
exec(open(R+'artes/gerar.py').read().split('with sync_playwright() as p:')[0].replace("os.path.abspath(os.path.dirname(__file__)+'/..')","R[:-1]"))
S='''Architects - Broken Mirror|Evanescence - Who Will You Follow|Five Finger Death Punch - Eye of the Storm|Autumn Kings - Gone, Gone, Gone|The Warning - Kerosene|Breaking Benjamin - Something Wicked|Dayseeker - Crawl Back to My Coffin|Bad Omens - Dying to Love|A Perfect Circle - Starless|Papa Roach - Wake Up Calling|Ice Nine Kills e Mckenna Grace - Twisting the Knife|Sleep Theory - Words Are Worthless|Three Days Grace - Don't Wanna Go Home Tonight|Shinedown - Young Again|Poppy, Amy Lee e Courtney LaPlante - End of You|Motionless in White e Skylar Grey - R.I.P.|Beartooth - Free|Shinedown - Safe and Sound|Nickelback e John 5 - Rattle the Cage|Black Label Society - Name in Blood|The Pretty Reckless - When I Wake Up|Bilmuri e A Day to Remember - Always Let You Down|Letdown. - Do It for the Love|From Ashes to New - Drag Me|Papa Roach e Hanumankind - See U in Hell|Temper City - Self Aware|Tame Impala e Jennie - Dracula|Julia Wolf - In My Room|Dexter and the Moonrocks - Freakin' Out|Sublime - Ensenada|Edgehill - Doubletake|sombr - back to friends|In Color - Headlights|Dominic Fike - Babydoll|Sublime - Until the Sun Explodes|Death Cab for Cutie - Riptides|Joyce Manor - I Used to Go to This Bar|Cage the Elephant - Beaches in Tennessee|Buffalo Traffic Jam - Fool's Gold|Yellowcard e Good Charlotte - Bedroom Posters|Noah Kahan - The Great Divide|almost monday - no more regrets|Turnstile - Look Out for Me|Dirty Heads - One of Those Days|Wet Leg - mangetout|Weezer e Wednesday - We Might as Well Be Strangers|The Paradox - Get the Message|Pierce the Veil - So Far So Fake|Young the Giant - Different Kind of Love|Yungblud - Zombie|Finger Eleven - The Mountain|The Black Keys - You Got to Lose|Nickelback - Bones for the Crows|Three Days Grace - Kill Me Fast|The Glorious Sons - New Plan|Theory of a Deadman - Barricade|The Lazys - Hot Under the Collar|The Lazys - Too Tough to Die|Aerosmith e Yungblud - My Only Angel|The Sheepdogs - Nobody but You|Return to Dust - Bored|The Pretty Reckless - For I Am Death|Big Wreck - Dog with a Gun|Foo Fighters - Asking for a Friend|Headstones e City and Colour - Navigate|sombr - 12 to 12|Boy Golden - Suffer|Metric - Victim of Luck|Arkells e Portugal. The Man - Money|Valley - Vending Machine|Fionn - I Put My Make Up On|Noah Kahan - Doors|The Beaches - Should've Known Better|TALK - Time Machine|Arkells - Next Summer|Valley - Water the Flowers, Pray for a Garden|Bad Child - High Ground|The Beaches - Can I Call You in the Morning?|Role Model - Sally, When the Wine Runs Out|Mumford & Sons e Hozier - Rubber Band Man|The Darcys - Goodtime|Cameron Whitcomb - Kingdom of Fear|Twenty One Pilots - City Walls'''.split('|');assert len(S)==83
SP='https://open.spotify.com/playlist/';YT='https://www.youtube.com/playlist?list=';DZ='https://www.deezer.com/br/playlist/';AM='https://music.amazon.com.br/user-playlists/';TD='https://tidal.com/playlist/';AP='https://music.apple.com/br/playlist/'
P=[('active-eua','Active Rock','Estados Unidos','dos Estados Unidos','Active EUA',range(25),'0iMozME3OrNypKXsOifQzi','PLdF_quFE7lg0','16195648263','67285097-9f8f-432f-9a30-30423380923b','c4798fee-5ef8-4e10-bf0f-fbd4d50e9030','pl.u-4Jomzk2tMDyEVl'),
('alternative-eua','Alternative Rock','Estados Unidos','dos Estados Unidos','Alternative EUA',range(25,50),'5dd9IlYsVXKwH5yEItppAT','PLbPBQrJcb5Qg','16195648323','a1b89dae-4c9a-4e9f-815d-2488c6f6e197','5803fbe6-85c0-4834-badd-18e2766e2b2e','pl.u-zPyLA23IM741WL'),
('active-canada','Active Rock','Canadá','do Canadá','Active Canadá',[50,51,9,20,52,1,53,49,12,18,54,37,55,56,57,58,59,60,61,13,62,34,63,64,29],'22T3RGgUxT46DFrAnlxolv','PLXeh5PZXSzZU','16195648363','ba9dcaef-eb2a-4c85-9346-89280116163d','30ecbd6b-2f05-4f4f-a007-952c5a2f8809','pl.u-qxylAkBTXWJa6M'),
('alternative-canada','Alternative Rock','Canadá','do Canadá','Alternative Canadá',[65,40,66,67,44,35,68,69,70,37,71,25,72,26,73,74,51,75,76,77,78,79,80,81,82],'5AYBlKSG6CJlOTUXfOWZjA','PLBY3iDQFMB3M','16195648403','7dd87997-dbfe-427e-92a7-bdee676613f0','043eb21d-acb4-4bd3-8f6c-011ac6dc472b','pl.u-55D6zBqiYy1KJL')]
J=[]
for i,f,pa,dp,ab,o,*k in P:
 assert len(o)==25==len(set(o))
 J.append(dict(id=i,ab=ab,nome=f'As mais tocadas de 2026: {f} {pa}',l=dict(zip(['sp','yt','dz','am','td','ap'],[a+b for a,b in zip([SP,YT,DZ,AM,TD,AP],k)])),m=[S[x].split(' - ',1) for x in o]))
json.dump(J,open(R+'app/top2026.json','w'),ensure_ascii=False,separators=(',',':'))
T=open(R+'active-eua/index.html').read()
for (i,f,pa,dp,*_),j in zip(P,J):
 h=T.replace('Corre 89 – Parada Active Rock Estados Unidos',f'Corre 89 – {j["nome"]}').replace('TOP 20 da parada Active Rock dos Estados Unidos.',f'As 25 músicas mais tocadas de 2026 nas rádios {f} {dp}.')
 h=h.replace('corre89/active-eua/"',f'corre89/2026/{i}/"').replace('og/active-eua-v4.jpg',f'og/2026-{i}.jpg').replace('<span class="tag">Segunda</span>','<span class="tag">TOP 25</span>').replace('<h1>Parada Active Rock Estados Unidos</h1>',f'<h1>As mais tocadas<br>de 2026</h1><p>{f} {pa}</p>')
 h=h.replace('src="../logo-ph','src="../../logo-ph').replace('src="ph.jpg','src="../../ph.jpg').replace('src="logo89','src="../../logo89')
 a=h.index('const ONLY=');z=h.index('const I={');h=h[:a]+f'const ONLY="2026-{i}";\nconst P=[{json.dumps(dict(id="2026-"+i,nome=j["nome"],**j["l"]),ensure_ascii=False)}];\n'+h[z:]
 h=re.sub(r'// Apple Music: a playlist.*?\n.*?\n','',h)
 assert 'links.json' not in h and 'Parada Active' not in h
 os.makedirs(R+f'2026/{i}',exist_ok=True);open(R+f'2026/{i}/index.html','w').write(h)
def capa(f,pa):
 return BASE+f'''<body style="width:1000px;height:1000px"><div class="a c" style="background:#F1B30C;width:620px;height:620px;left:560px;top:-190px"></div><div class="a c" style="background:#0399C9;width:460px;height:460px;left:-170px;top:690px"></div><div class="a st"></div>
<div class="a" style="left:60px;top:46px;display:flex;flex-direction:column;align-items:flex-start"><img class="lg" src="{F}logo-ph.png" style="width:560px;margin-left:-8px"><div class="tag" style="margin:14px 0 6px;font-size:40px;height:76px;line-height:68px;padding:0 34px">TOP 25</div><h1 style="font-size:128px;line-height:146px">As mais<br>tocadas<br>de 2026</h1></div>
<img class="a ph" src="{F}ph.jpg" style="left:548px;top:366px;width:380px;height:380px"><div class="a" style="left:60px;right:60px;top:822px;display:flex;justify-content:center"><div class="bx" style="font-size:58px;height:104px;line-height:94px">{f} · {pa}</div></div>'''
os.makedirs(R+'stories/capas',exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch()
 def shot(h,w,hh,o,**k):
  open('/tmp/arte.html','w').write(h);g=b.new_page(viewport={'width':w,'height':hh});g.goto('file:///tmp/arte.html');g.wait_for_timeout(900)
  m=g.evaluate("Math.max(...[...document.querySelectorAll('h1,.bx,.tag')].map(e=>e.getBoundingClientRect().right))");assert m<w-20,(o,m)
  g.screenshot(path=o,**k);g.close()
 for i,f,pa,*_ in P:
  shot(og('index','TOP 25','As mais tocadas<br>de 2026',f'{f} · {pa}').replace('font-size:42px;height:76px','font-size:38px;height:72px'),1200,630,R+f'og/2026-{i}.jpg',type='jpeg',quality=90)
  shot(story('x','TOP 25','As mais tocadas<br>de 2026',f'{f} · {pa}').replace('font-size:62px;height:100px','font-size:56px;height:100px'),1080,1920,R+f'stories/2026-{i}.png')
  shot(og('index','TOP 25','As mais tocadas<br>de 2026',f'{f} · {pa}').replace('font-size:42px;height:76px','font-size:38px;height:72px').replace('height:630px','height:675px').replace('top:90px','top:108px').replace('top:458px','top:482px'),1200,675,R+f'stories/capas/2026-{i}-yt.jpg',type='jpeg',quality=93)
  shot(capa(f,pa),1000,1000,f'{R}stories/capas/2026-{i}.jpg',type='jpeg',quality=93)
