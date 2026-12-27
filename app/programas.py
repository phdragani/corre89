# Guarda o programa do dia na timeline (app/programas.json). Uso: python3 -I app/programas.py [AAAA-MM-DD ...]  (sem data = hoje). Só biblioteca padrão; roda no GitHub Actions.
import json,os,re,sys,datetime as D,urllib.request as U,hashlib,time
P=os.path.abspath(os.path.dirname(__file__))+'/'
PARADA=[('Active Rock Estados Unidos','55hmMeflUwZWUqM4mZdcbF'),('Alternative Rock Estados Unidos','0prFuWHJwQdPCEmkNNwiht'),('Active Rock Canadá','2YlTfYRC3DZthkIvNCjOyg'),('Alternative Rock Canadá','7EVFyuEewhAZDCOmqSXdFG'),('Novidades da semana','4T923b22zNNHNGvMxz8kU1')]
def pega(u,n=3):
    for i in range(n):
        try: return U.urlopen(U.Request(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36','Accept-Language':'pt-BR'}),timeout=25).read().decode('utf8')
        except Exception as e: err=e; time.sleep(3*(i+1))
    raise err
def spotify(i):
    m=re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>',pega('https://open.spotify.com/embed/playlist/'+i),re.S)
    return [(t['title'],t['subtitle'].replace('\xa0',' ')) for t in json.loads(m[1])['props']['pageProps']['state']['data']['entity']['trackList']]
def le(f,z):
    try: return json.load(open(P+f,encoding='utf8'))
    except FileNotFoundError: return z
def hoje(): return (D.datetime.now(D.timezone.utc)-D.timedelta(hours=3)).date()
def dia(d):
    s=d.isoformat();r=json.loads(pega('https://corre89-roteiro.phdragani.workers.dev/?d='+s));F=[x for x in le('feed.json',[]) if x['d']==s];N=[]
    if r.get('ok'):
        try: PV=[x for x in json.loads(pega('https://corre89-pauta.phdragani.workers.dev/manchetes.json')) if x.get('k') and x.get('t')] # vídeos de notas criadas no ar, no app da Pauta
        except Exception: PV=[]
        for n in r['n']:
            m=next((x for x in F if x.get('k') and x['k']==n['k']),None)
            if not m or m.get('fora'): m=next((x for x in PV if x['k']==n['k']),m)
            if m:
                if not m.get('fora'): N.append({'h':n['h'],'t':m['t'],'x':m['x'],'u':m.get('u') or ''})
            elif n.get('t'): N.append({'h':n['h'],'t':n['t'],'x':n['x'],'u':n.get('u') or ''})
        N+=[{'h':x['h'],'t':x['t'],'x':x['x'],'u':x.get('u') or ''} for x in F if not x.get('fora') and (not x.get('k') or str(x.get('e',''))[:2] not in r['v'])]
    else: N=[{'h':x['h'],'t':x['t'],'x':x['x'],'u':x.get('u') or ''} for x in F if not x.get('fora')]
    try: PT=[x for x in json.loads(pega('https://corre89-pauta.phdragani.workers.dev/postadas.json')) if x.get('d')==s and x.get('t') and not x.get('teste')] # postadas pelo botão Postar do roteiro
    except Exception: PT=[]
    N+=[{'h':x['h'],'t':x['t'],'x':x.get('x') or '','u':x.get('u') or ''} for x in PT if x['t'] not in [n['t'] for n in N]]
    o={'d':s,'n':sorted(N,key=lambda x:x['h'])}
    C=[{**{k:x[k] for k in('n','x','u','c')},'h':'15:13'} for x in le('colunas.json',[]) if x['d']==s]
    if s in le('reprises.json',{}):
        C+=[{**{k:x[k] for k in('n','x','u','c')},'h':x.get('h') or h} for x,h in zip(le('reprises.json',{}).get(s,[]),['14:13','14:40','15:13','16:13','16:40'])]
    o['c']=C
    if d==hoje():
        T=spotify(PARADA[d.weekday()][1]);o['p']={'n':PARADA[d.weekday()][0],'t':[a+' – '+t for t,a in T[:3]],'z':hashlib.md5(json.dumps(T).encode()).hexdigest()[:10]}
    l=le('../livrao/dias/%s.json'%d.strftime('%d%m'),{})
    if l.get('ano')==d.year: o['l']=d.strftime('%d%m')
    return o
if __name__=='__main__':
    A=le('programas.json',[]);DD=[D.date.fromisoformat(x) for x in sys.argv[1:]] or [hoje()]
    for d in DD:
        if d.weekday()>4: continue
        o=dia(d);v=next((x for x in A if x['d']==o['d']),{})
        if 'p' not in o and 'p' in v: o['p']=v['p']
        if any(x['h']=='14:40' for x in o['c']) and 'p' in o: # coluna na entrada 2: a parada não foi ao ar; fica só o z, que o vigia compara
            z=o.pop('p').get('z') or v.get('z')
            if z: o['z']=z
        elif 'p' not in o and 'z' in v: o['z']=v['z']
        if not(o['n'] or o['c'] or 'l' in o or 'p' in o): print('nada em',d); continue
        A=[x for x in A if x['d']!=o['d']]+[o];print(d,len(o['n']),'notas',len(o['c']),'colunas',o.get('p'))
    A.sort(key=lambda x:x['d'],reverse=True)
    json.dump(A[:130],open(P+'programas.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
