# Grava TODAS as manchetes de hoje no app de uma vez (app/feed.json) e envia ao GitHub. Cada uma só aparece no app na sua hora.
# Rodar de novo no mesmo dia troca as manchetes do dia pelas novas. Uso, no clone: python3 app/manchetes.py lista.json roteiro.txt   (--teste: só grava)
# lista.json: [{"e":"E1p1","t":"TÍTULO","x":"1 ou 2 frases","u":"https://link"}, ...]; e = entrada e nota, como em: python3 app/roteiro.py roteiro.txt
import json,re,subprocess,sys
from datetime import datetime,timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
R=Path(__file__).resolve().parent.parent;F=R/'app/feed.json';sys.path.insert(0,str(R/'app'))
from roteiro import ler
teste='--teste' in sys.argv;a=[x for x in sys.argv[1:] if x!='--teste']
if len(a)!=2:sys.exit('ERRO: use python3 app/manchetes.py lista.json roteiro.txt')
N=json.loads(Path(a[0]).read_text('utf-8'));NO={n['e']:n for n in ler(a[1])};hoje=datetime.now(ZoneInfo('America/Sao_Paulo'));d=hoje.strftime('%Y-%m-%d');corte=(hoje-timedelta(days=14)).strftime('%Y-%m-%d')
if not N:sys.exit('ERRO: lista vazia')
if len({i.get('e') for i in N})!=len(N):sys.exit('ERRO: nota repetida na lista')
for i in N:
    if i.get('e') not in NO or not i.get('t') or not i.get('x') or not re.match(r'https://',i.get('u','')):sys.exit('ERRO no item (notas do roteiro: '+', '.join(NO)+'): '+json.dumps(i,ensure_ascii=False))
novas=[dict(d=d,h=NO[i['e']]['h'],t=i['t'].strip(),x=re.sub(r'\s+',' ',i['x']).strip(),u=i['u'].strip(),e=i['e'],k=NO[i['e']]['k']) for i in N]
# notas do roteiro que ficaram sem manchete (sem link válido): o app não mostra
usadas={i['e'] for i in N};novas+=[dict(d=d,h=n['h'],e=e,k=n['k'],fora=1) for e,n in NO.items() if e not in usadas]
def git(*c):return subprocess.run(['git','-C',str(R),'-c','user.name=PH Dragani','-c','user.email=phdragani@users.noreply.github.com',*c],capture_output=True,text=True)
def grava():
    v=json.loads(F.read_text('utf-8'));L=[x for x in v if corte<=x['d']!=d]+novas
    F.write_text(json.dumps(L,ensure_ascii=False,indent=1)+'\n','utf-8');return L!=v
if teste:print('gravado' if grava() else 'nada mudou');sys.exit()
for _ in range(3):
    git('fetch','-q','origin','main');git('checkout','-q','-B','main','origin/main')
    if not grava():print('OK: nada mudou');sys.exit()
    git('add','app/feed.json');git('commit','-qm','App: manchetes de '+d);p=git('push','origin','HEAD:main')
    if p.returncode==0:print(f'OK: {len(N)} manchetes no app');sys.exit()
sys.exit('ERRO no envio: '+p.stderr[-300:])
