# Deixa pronta no app a manchete com vídeo de UMA nota criada pela página da pauta (de preferência com o programa no ar) e envia ao GitHub.
# A manchete só aparece quando essa nota estiver no roteiro e a entrada dela tiver ido ao ar: o app casa as duas pela impressão digital do texto.
# Uso, no clone: python3 app/nota.py nota.json   (--teste: só grava)
# nota.json: {"p":["- 1º parágrafo","2º parágrafo"],"t":"TÍTULO","x":"1 ou 2 frases","u":"https://..."}; p = exatamente os parágrafos da nota, com ou sem asteriscos
import hashlib,json,re,subprocess,sys,unicodedata
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
R=Path(__file__).resolve().parent.parent;F=R/'app/feed.json';teste='--teste' in sys.argv;a=[x for x in sys.argv[1:] if x!='--teste']
if len(a)!=1:sys.exit('ERRO: use python3 app/nota.py nota.json')
n=json.loads(Path(a[0]).read_text('utf-8'));k=''.join(c for c in unicodedata.normalize('NFKC',' '.join(n['p'])).lower() if c.isalnum())
if len(k)<25 or not n.get('t') or not n.get('x') or not re.match(r'https://',n.get('u','')):sys.exit('ERRO: confira p, t, x e u')
d=datetime.now(ZoneInfo('America/Sao_Paulo')).strftime('%Y-%m-%d')
nova=dict(d=d,h='23:59',t=n['t'].strip(),x=re.sub(r'\s+',' ',n['x']).strip(),u=n['u'].strip(),e='E1p0',k=hashlib.sha256(k.encode()).hexdigest()[:16])
def git(*c):return subprocess.run(['git','-C',str(R),'-c','user.name=PH Dragani','-c','user.email=phdragani@users.noreply.github.com',*c],capture_output=True,text=True)
def grava():
    v=json.loads(F.read_text('utf-8'));L=[x for x in v if (x['d'],x.get('k'))!=(d,nova['k'])]+[nova]
    F.write_text(json.dumps(L,ensure_ascii=False,indent=1)+'\n','utf-8');return L!=v
if teste:print('gravado' if grava() else 'nada mudou');sys.exit()
for _ in range(3):
    git('fetch','-q','origin','main');git('checkout','-q','-B','main','origin/main')
    if not grava():print('OK: nada mudou');sys.exit()
    git('add','app/feed.json');git('commit','-qm','App: manchete de nota nova');p=git('push','origin','HEAD:main')
    if p.returncode==0:print('OK: manchete pronta no app');sys.exit()
sys.exit('ERRO no envio: '+p.stderr[-300:])
