# Vigia: confere o app antes do programa. Se achar problema, termina com erro e o GitHub manda e-mail ao dono. Uso: python3 app/vigia.py
import json,re,sys,time,unicodedata,datetime as D,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from programas import pega,spotify,PARADA,hoje,le
from playwright.sync_api import sync_playwright
B='https://phdragani.com.br/corre89/';ERR=[];AV=[];d=hoje();dd=d.strftime('%d%m')
def prova(nome,f,av=False):
    try: r=f();print('ok   ',nome,r or '')
    except Exception as e: (AV if av else ERR).append(f'{nome}: {str(e)[:300]}');print('AVISO' if av else 'ERRO ',nome,str(e)[:300])
def exige(c,m):
    if not c: raise Exception(m)
def nt(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',re.sub(r'\(.*?\)|\[.*?\]| - .*','',s).lower()))
if d.weekday()>4 and '--ja' not in sys.argv: print('fim de semana');sys.exit()
wd=min(d.weekday(),4)
def livrao():
    o=json.loads(pega(B+f'livrao/dias/{dd}.json'));exige(o['ano']==d.year and o['itens'],'o Livrão guardado é de outro ano');pega(B+f'livrao/{dd}/');return f"{len(o['itens'])} datas"
def parada():
    S=spotify(PARADA[wd][1]);exige(len(S)>=10,f'só {len(S)} músicas no Spotify')
    A=[x for x in le('programas.json',[]) if x['d']<d.isoformat() and D.date.fromisoformat(x['d']).weekday()==wd and (x.get('p',{}).get('z') or x.get('z'))]
    import hashlib
    exige(not A or (A[0].get('p',{}).get('z') or A[0].get('z'))!=hashlib.md5(json.dumps(S).encode()).hexdigest()[:10],'a playlist do Spotify está igual à da semana passada');return f'{PARADA[wd][0]}, {len(S)} músicas'
def deezer():
    t=pega(B);b=[x for x in re.findall(r'\{id:"[^"]+".*?\}',t,re.S) if PARADA[wd][1] in x][0];i=re.search(r'deezer\.com/\w+/playlist/(\d+)',b)[1]
    X=[nt(x['title']) for x in json.loads(pega(f'https://api.deezer.com/playlist/{i}/tracks?limit=50'))['data']];S=[nt(t) for t,a in spotify(PARADA[wd][1])];f=[s for s in S if s not in X]
    exige(len(f)<=len(S)*.25,f'{len(f)} de {len(S)} músicas do Spotify não estão no Deezer; as cópias podem estar atrasadas');return f'{len(S)-len(f)} de {len(S)} iguais'
def roteiro(): exige(json.loads(pega('https://corre89-roteiro.phdragani.workers.dev/?d='+d.isoformat())).get('ok')==1,'o leitor não achou o roteiro de hoje')
def musica(): exige('ok' in json.loads(pega('https://corre89-agora.phdragani.workers.dev/')),'resposta estranha')
def abre(b,u,f):
    for i in range(3):
        c=b.new_context(viewport={'width':412,'height':860},locale='pt-BR',timezone_id='America/Sao_Paulo');g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)))
        try: g.goto(u,timeout=45000);g.wait_for_timeout(4000);r=f(g);exige(not e,'erro na página: '+' / '.join(e[:2]));return r
        except Exception as x:
            if i==2: raise
            print('  de novo:',str(x)[:120]);time.sleep(20)
        finally: c.close()
def toca(g):
    for i in range(15):
        if g.evaluate("(async()=>{const p=typeof dmp!='undefined'?dmp:P;if(!p)return false;const s=await p.getState();return s.playerIsPlaying&&s.videoTime>0})()"): return
        g.wait_for_timeout(3000)
    raise Exception('a transmissão não começou em 45 segundos')
def abas(g):
    g.click('nav [data-v=paradas]');g.wait_for_timeout(2500);exige(g.locator('#paradas a:visible').count()>=5,'aba Paradas sem os links')
    g.click('nav [data-v=colunas]');g.wait_for_timeout(2000);exige(g.locator('#colunas [data-r]').count()>=1,'aba Colunas vazia')
    if d.weekday()<5: g.click('nav [data-v=livrao]');g.wait_for_timeout(2500);exige(g.locator('#livrao .kw').count()>=1,'aba Livrão vazia')
    g.click('nav [data-v=programas]');g.wait_for_timeout(2000);exige(g.locator('#pgs details').count()>=1,'aba Programas vazia')
if d.weekday()<5: prova('Livrão de hoje',livrao);prova('Roteiro de hoje',roteiro)
prova('Parada de hoje',parada);prova('Cópia da Parada no Deezer',deezer);prova('Música no ar',musica)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required'])
    prova('App abre e as abas funcionam',lambda:abre(b,B+'app/',abas));prova('Transmissão no app',lambda:abre(b,B+'app/',toca));prova('Página da TV',lambda:abre(b,B+'tv/',lambda g:exige(g.locator('#d button:visible').count()>=1,'sem os botões')));b.close()
if '--teste' in sys.argv: ERR.append('Teste do vigia: está tudo bem, este e-mail é só para conferir se o aviso chega')
R='## '+('Problemas encontrados\n'+'\n'.join('- '+x for x in ERR) if ERR else 'Tudo certo')+'\n'
if os.environ.get('GITHUB_STEP_SUMMARY'): open(os.environ['GITHUB_STEP_SUMMARY'],'a').write(R)
for x in ERR: print('::error::'+x)
sys.exit(bool(ERR))
