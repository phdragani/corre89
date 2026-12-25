# Lê o roteiro exportado em texto (text/plain) e devolve as notas das Entradas 1, 3, 5 e 6, com a "impressão digital" de cada uma.
# A mesma conta é feita pelo programinha do Google (app/roteiro.gs); se mudar aqui, mude lá. Uso: python3 app/roteiro.py roteiro.txt
import hashlib,json,re,sys,unicodedata
from pathlib import Path
HORA={'E1':'14:13','E3':'15:13','E5':'16:13','E6':'16:40'};MARCA=r'^[-–—*•]\s'
def ler(arq):
    e='';B={}
    for l in Path(arq).read_text('utf-8-sig').splitlines():
        s=l.strip();m=re.match(r'ENTRADA\s*0?(\d)\b',s,re.I)
        if m:
            e='E'+m[1]
            if e in HORA:B.setdefault(e,[])
            continue
        if re.match(r'(BREAK\b|TESTEMUNHAL|ENCERRAMENTO)',s,re.I):e='';continue
        if e in B:B[e].append(s)
    N=[]
    for e,T in B.items():
        if any(re.match(r'\[?\s*coluna\b',s,re.I) for s in T):continue
        tr=any(re.match(MARCA,s) for s in T);G=[];novo=True
        for s in T:
            if not s:
                if not tr:novo=True
                continue
            if (re.match(MARCA,s) or not G) if tr else novo:G.append([])
            novo=False;G[-1].append(s)
        for i,g in enumerate(G):
            s=re.sub(r'\s+',' ',re.sub(r'^\s*[-–—*•]\s*','',' '.join(g))).strip()
            k=''.join(c for c in unicodedata.normalize('NFKC',s).lower() if c.isalnum())
            if len(k)<25 or s[0]=='[':continue
            N.append(dict(e=f'{e}p{i+1}',h=HORA[e],k=hashlib.sha256(k.encode()).hexdigest()[:16],nota=s))
    return N
if __name__=='__main__':print(json.dumps(ler(sys.argv[1]),ensure_ascii=False,indent=1))
