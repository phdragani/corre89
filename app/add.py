# Grava uma manchete no app (app/feed.json) e envia ao GitHub.
# Uso, dentro do clone: python3 app/add.py "HH:MM" "TÍTULO" "texto" "https://link"   (--teste: só grava, sem enviar)
import json,re,subprocess,sys
from datetime import datetime,timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
R=Path(__file__).resolve().parent.parent;F=R/'app/feed.json'
teste='--teste' in sys.argv;a=[x.strip() for x in sys.argv[1:] if x!='--teste']
if len(a)!=4 or not re.fullmatch(r'\d\d:\d\d',a[0]) or not a[1] or not a[3].startswith('https://'):sys.exit('ERRO: use "HH:MM" "TÍTULO" "texto" "https://link"')
hoje=datetime.now(ZoneInfo('America/Sao_Paulo'));d=hoje.strftime('%Y-%m-%d');corte=(hoje-timedelta(days=14)).strftime('%Y-%m-%d')
def git(*c):return subprocess.run(['git','-C',str(R),'-c','user.name=PH Dragani','-c','user.email=phdragani@users.noreply.github.com',*c],capture_output=True,text=True)
def grava():
    L=[x for x in json.loads(F.read_text('utf-8')) if x['d']>=corte]
    if any(x['d']==d and x['u']==a[3] for x in L):return False
    L.append(dict(d=d,h=a[0],t=a[1],x=re.sub(r'\s+',' ',a[2]),u=a[3]))
    F.write_text(json.dumps(L,ensure_ascii=False,indent=1)+'\n','utf-8');return True
if teste:print('gravado' if grava() else 'já estava no app');sys.exit()
for _ in range(3):
    git('fetch','-q','origin','main');git('checkout','-q','-B','main','origin/main')
    if not grava():print('OK: já estava no app');sys.exit()
    git('add','app/feed.json');git('commit','-qm','App: manchete '+a[0]);p=git('push','origin','HEAD:main')
    if p.returncode==0:print('OK: manchete no app');sys.exit()
sys.exit('ERRO no envio: '+p.stderr[-300:])
