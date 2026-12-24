# Grava uma coluna na aba Colunas do app (app/colunas.json + capa) e envia ao GitHub.
# Uso, dentro do clone: python3 app/coluna.py AAAA-MM-DD giovanna|thiago|julio "texto do reel" "https://www.instagram.com/reel/..." capa.jpg   (--teste: só grava)
import json,re,subprocess,sys
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parent.parent;F=R/'app/colunas.json'
Q={'giovanna':('Giovanna Baleeiro','Nutricionista'),'thiago':('Dr. Thiago Cosentine','Ortopedista e médico do esporte'),'julio':('Julio Dotti','Treinador de corrida e triatlo')}
teste='--teste' in sys.argv;a=[x.strip() for x in sys.argv[1:] if x!='--teste']
if len(a)!=5 or not re.fullmatch(r'\d{4}-\d\d-\d\d',a[0]) or a[1] not in Q or not re.match(r'https://www\.instagram\.com/(reel|p)/',a[3]):sys.exit('ERRO: use AAAA-MM-DD giovanna|thiago|julio "texto" "https://www.instagram.com/reel/..." capa.jpg')
# o texto fica no app nos dias seguintes: tira o "Hoje" da abertura das frases e as hashtags
x=re.sub(r'\s*#\w+','',re.sub(r'\s+',' ',a[2])).strip();x=re.sub(r'\bHoje,? (\w)',lambda m:m[1].upper(),x)
im=Image.open(a[4]).convert('RGB');w,h=im.size;c=round(w*4/3)
if h>c:im=im.crop((0,(h-c)//2,w,(h-c)//2+c))
im=im.resize((480,640),Image.LANCZOS);n=a[0].replace('-','')+'.jpg'
def git(*c):return subprocess.run(['git','-C',str(R),'-c','user.name=PH Dragani','-c','user.email=phdragani@users.noreply.github.com',*c],capture_output=True,text=True)
def grava():
    L=json.loads(F.read_text('utf-8')) if F.exists() else []
    if any(i['u']==a[3] for i in L):return False
    (R/'app/colunas').mkdir(exist_ok=True);im.save(R/'app/colunas'/n,quality=84,optimize=True)
    L=[i for i in L if i['d']!=a[0]]+[dict(d=a[0],n=Q[a[1]][0],e=Q[a[1]][1],x=x,u=a[3],c=n)];L.sort(key=lambda i:i['d'],reverse=True)
    F.write_text(json.dumps(L,ensure_ascii=False,indent=1)+'\n','utf-8');return True
if teste:print('gravado' if grava() else 'já estava no app');sys.exit()
for _ in range(3):
    git('fetch','-q','origin','main');git('checkout','-q','-B','main','origin/main')
    if not grava():print('OK: já estava no app');sys.exit()
    git('add','app/colunas.json','app/colunas');git('commit','-qm','App: coluna '+a[0]);p=git('push','origin','HEAD:main')
    if p.returncode==0:print('OK: coluna no app');sys.exit()
sys.exit('ERRO no envio: '+p.stderr[-300:])
