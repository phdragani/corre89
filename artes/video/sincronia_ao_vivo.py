#!/usr/bin/env python3
"""Sincroniza um video AO VIVO com o AUDIO OFICIAL (single). So a velocidade do VIDEO muda; o audio nunca.
Regra do PH (01/01/2027): musica sem clipe oficial, so com audio de imagem parada, e com video oficial ao vivo.

Uso:
  1) python3 sincronia_ao_vivo.py medir  OFICIAL.mp4 AOVIVO.mp4 INICIO FIM PASTA
  2) python3 sincronia_ao_vivo.py gerar  AOVIVO.mp4 INICIO FIM PASTA      -> PASTA/warp.mp4 (sem audio)
INICIO/FIM = segundos no audio oficial (INICIO = entrada do refrao no single; FIM = fim da musica, sem o silencio).
'medir' diz APROVADO ou REPROVADO. Reprovado: nao force; fica a versao so com audio.
Precisa: librosa soundfile opencv-python-headless scipy, ffmpeg e o separador de voz (setup_vocal.sh e vocact.py da skill,
na pasta indicada em VOCACT_DIR; rode com TF_USE_LEGACY_KERAS=1).
"""
import sys, os, subprocess, json, warnings
import numpy as np
warnings.filterwarnings('ignore')

def wav(src, dst, sr, ch):
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vn','-ac',str(ch),'-ar',str(sr),dst], check=True)

def medir(ofi, viv, S0, S1, P):
    import librosa, soundfile as sf
    from scipy import sparse as S
    from scipy.sparse.linalg import spsolve
    os.makedirs(P, exist_ok=True); src = {'off':ofi,'live':viv}; SR = 22050
    Y = {}
    for n in src:
        wav(src[n], f'{P}/{n}.wav', SR, 1); wav(src[n], f'{P}/{n}44.wav', 44100, 2)
        Y[n] = librosa.load(f'{P}/{n}.wav', sr=SR)[0]
    # 1. alinhamento grosso (DTW)
    hop = 512; F = {}
    for n in Y:
        c = librosa.feature.chroma_cqt(y=Y[n], sr=SR, hop_length=hop)
        m = librosa.onset.onset_strength_multi(y=Y[n], sr=SR, hop_length=hop, channels=[0,16,40,80,128])
        m = m/(np.percentile(m,98,axis=1,keepdims=True)+1e-6); k = min(c.shape[1], m.shape[1])
        F[n] = np.nan_to_num(np.vstack([c[:,:k], 1.2*np.clip(m[:,:k],0,1.5)]))+1e-3
    _, wp = librosa.sequence.dtw(F['off'], F['live'], metric='cosine', subseq=True, step_sizes_sigma=np.array([[1,1],[1,2],[2,1]]))
    wp = wp[::-1]*hop/SR
    from scipy.signal import medfilt
    # 2. curva fina pela batida (Viterbi)
    hop = 128; fps = SR/hop; E = {}
    for n in Y:
        M = librosa.power_to_db(librosa.feature.melspectrogram(y=Y[n], sr=SR, hop_length=hop, n_fft=1024, n_mels=48))
        E[n] = np.pad(np.maximum(0, M[:,4:]-M[:,:-4]), ((0,0),(4,0)))
    T = np.arange(max(3,S0-6), S1+.1, .5)
    pr = medfilt(np.interp(T, wp[:,0], wp[:,1])-T, 31); pr = np.round(pr*fps)/fps
    base = float(np.median(pr)); span = max(3.0, float(np.abs(pr-base).max())+1); off = np.arange(-span, span, 1/fps)+base
    W = int(5*fps); win = np.hanning(W); O, L = E['off'], E['live']; C = np.zeros((len(T),len(off)))
    def cut(X, a, n):
        b = np.zeros((X.shape[0], n)); i0, i1 = max(a,0), min(a+n, X.shape[1])
        if i1 > i0: b[:, i0-a:i1-a] = X[:, i0:i1]
        return b
    for i, s in enumerate(T):
        o0 = int(round(s*fps))-W//2; a = cut(O,o0,W); a = (a-a.mean(1,keepdims=True))*win; a /= np.linalg.norm(a)+1e-9
        g = cut(L, o0+int(round(off[0]*fps)), W+len(off))
        for j in range(len(off)):
            b = g[:,j:j+W]; b = (b-b.mean(1,keepdims=True))*win; C[i,j] = (a*b).sum()/(np.linalg.norm(b)+1e-9)
    K = int(.06*fps); V = C[0].copy(); back = []
    for i in range(1,len(T)):
        best = np.full(len(off),-9e9); arg = np.zeros(len(off),int)
        for k in range(-K,K+1):
            v = np.roll(V,k)-.004*abs(k)
            if k>0: v[:k] = -9e9
            if k<0: v[k:] = -9e9
            m = v>best; best[m] = v[m]; arg[m] = (np.arange(len(off))-k)[m]
        back.append(arg); V = best+C[i]
    j = int(V.argmax()); path = [j]
    for a in back[::-1]: j = a[j]; path.append(j)
    path = path[::-1]; d = off[path]; c = np.array([C[i,p] for i,p in enumerate(path)])
    # 3. ajuste pela voz isolada
    sys.path.insert(0, os.environ.get('VOCACT_DIR','corre89_paradas_assets/scripts')); import vocact
    VO = {}
    for n in src:
        w, _ = sf.read(f'{P}/{n}44.wav'); out = []
        for s in range(0, len(w), 60*44100):
            seg = w[s:s+60*44100]; v, _a = vocact.vocal_env(seg); v = np.abs(v).reshape(-1,v.shape[2],v.shape[3]).sum(2)
            out.append(v[:int(round(len(seg)/1024))])
        VO[n] = np.concatenate(out)
    mel = librosa.filters.mel(sr=44100, n_fft=4096, n_mels=64, fmin=100, fmax=8000)[:,:VO['off'].shape[1]]; H = 100.; M = {}
    for n in VO:
        m = VO[n]@mel.T; m = np.log1p(3*m/np.percentile(m,95)); t = np.arange(len(m))*1024/44100; g = np.arange(0,t[-1],1/H)
        M[n] = np.stack([np.interp(g,t,m[:,k]) for k in range(64)],1)
    act = M['off'].sum(1); th = np.percentile(act,45); rr = np.arange(-.6,.601,.02); R = []
    at = lambda X, t: X[(t*H).astype(int).clip(0,len(X)-1)]
    def voz(curva):
        res = []; s = S0+.5
        while s < S1-1:
            g = np.arange(s-1,s+1,1/H)
            if (at(act,g)>th).mean() > .45:
                a = at(M['off'],g); a = a-a.mean(0); a /= np.linalg.norm(a)+1e-9; q = []
                for r in rr:
                    b = at(M['live'], g+curva(g)+r); b = b-b.mean(0); q.append((a*b).sum()/(np.linalg.norm(b)+1e-9))
                i = int(np.argmax(q)); res.append((s, rr[i], q[i], q[30]))
            s += 1
        return res
    R = voz(lambda g: np.interp(g,T,d)); Vz = [x for x in R if x[2]>.5 and abs(x[1])<=.4]
    # 4. curva final suave; pontos isolados fora da curva perdem peso
    h = .1; g = np.arange(T[0], S1+1.1, h); n = len(g); pts = []
    for t,o,q in zip(T,d,c):
        near = any(abs(t-x[0])<1 for x in Vz); pts.append((t,o,(.4 if near else 1)*q*3 if q>.12 else 0))
    for s,r,a,b in Vz: pts.append((s, np.interp(s,T,d)+(r if a-b>.03 else 0), 3*a))
    pts = np.array(pts); D = S.diags([1.,-2.,1.],[0,1,2],shape=(n-2,n))/h**2; rob = np.ones(len(pts)); lam = .12
    ix = np.round((pts[:,0]-g[0])/h).astype(int).clip(0,n-1)
    for _ in range(12):
        w = np.zeros(n); y = np.zeros(n); k = pts[:,2]*rob; np.add.at(w,ix,k); np.add.at(y,ix,k*pts[:,1])
        f = spsolve(S.csc_matrix(S.diags(w+1e-6)+lam*h*D.T@D), y+1e-6*base); rob = 1/(1+(np.abs(pts[:,1]-f[ix])/.06)**2)
    np.save(f'{P}/g.npy',g); np.save(f'{P}/f.npy',f)
    # 5. prova: mede de novo a voz com a curva final
    fim = [x for x in voz(lambda q: np.interp(q,g,f)) if x[2]>.5]; er = np.abs([x[1] for x in fim]) if fim else np.array([9.])
    sp = 1+np.gradient(f,g); m = (g>=S0)&(g<=S1); tot = max(1,len(R))
    forte = []; b = m&((sp<.9)|(sp>1.1)); i = np.where(b)[0]
    if len(i):
        for z in np.split(i, np.where(np.diff(i)>20)[0]+1): forte.append([round(float(g[z[0]]-S0),1), round(float(g[z[-1]]-S0),1)])
    rel = dict(voz_erro_mediano=round(float(np.median(er)),3), voz_erro_p95=round(float(np.percentile(er,95)),3), frases_com_voz=len(R), frases_confirmadas=len(fim),
               batida_media=round(float(c.mean()),3), vel_min=round(float(sp[m].min()),3), vel_max=round(float(sp[m].max()),3), conferir_trechos_s=forte,
               inicio_no_ao_vivo=round(S0+float(np.interp(S0,g,f)),2), fim_no_ao_vivo=round(S1+float(np.interp(S1,g,f)),2))
    ok = rel['voz_erro_mediano']<=.04 and rel['voz_erro_p95']<=.12 and len(fim)>=.5*tot and rel['vel_min']>=.75 and rel['vel_max']<=1.35 and rel['batida_media']>=.1
    rel['resultado'] = 'APROVADO' if ok else 'REPROVADO'
    json.dump(rel, open(f'{P}/medida.json','w'), indent=1); print(json.dumps(rel, indent=1, ensure_ascii=False))

def gerar(viv, S0, S1, P):
    import cv2
    q = subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',viv],capture_output=True,text=True).stdout.strip().split(',')
    w, h, fr = int(q[0]), int(q[1]), q[2]; a, b = fr.split('/'); FPS = int(a)/int(b)
    g = np.load(f'{P}/g.npy'); f = np.load(f'{P}/f.npy'); N = int(round((S1-S0)*FPS)); t = S0+np.arange(N)/FPS
    off = (t+np.interp(t,g,f))*FPS-np.arange(N); x = np.clip((off-np.floor(off)-.5)/.16+.5,0,1)
    pos = np.maximum(0, np.maximum.accumulate(np.arange(N)+np.floor(off)+x*x*(3-2*x))); i0 = max(0,int(pos[0])-1)
    rd = subprocess.Popen(['ffmpeg','-v','quiet','-i',viv,'-an','-vf',f'trim=start_frame={i0},setpts=PTS-STARTPTS,scale=in_color_matrix=bt709:in_range=tv,format=bgr24','-fps_mode','passthrough','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=10**8)
    out = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',fr,'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','8','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',f'{P}/warp.mp4'],stdin=subprocess.PIPE)
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); X, Y = np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    buf = {}; cur = i0; sz = w*h*3
    def get(i):
        nonlocal cur
        while cur <= i:
            z = rd.stdout.read(sz); buf[cur] = np.frombuffer(z,np.uint8).reshape(h,w,3) if len(z)==sz else buf[max(buf)]; cur += 1
        for z in [z for z in buf if z < i-3]: del buf[z]
        return buf[i]
    for p in pos:
        i = int(p); k = np.float32(p-i); A = get(i)
        if k > .02:
            B = get(i+1); s = lambda z: cv2.resize(cv2.cvtColor(z,cv2.COLOR_BGR2GRAY),(w//2,h//2)); F = lambda u,v: cv2.resize(dis.calc(u,v,None),(w,h))*2
            ga, gb = s(A), s(B); fa, fb = F(ga,gb), F(gb,ga); j = np.float32(1-k)
            wa = cv2.remap(A,X-k*fa[...,0],Y-k*fa[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            wb = cv2.remap(B,X-j*fb[...,0],Y-j*fb[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            A = cv2.addWeighted(wa,float(j),wb,float(k),0)
        out.stdin.write(A.tobytes())
    out.stdin.close(); out.wait(); rd.kill(); print('ok', f'{P}/warp.mp4', N, 'quadros a', fr)

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a)==6 and a[0]=='medir': medir(a[1],a[2],float(a[3]),float(a[4]),a[5])
    elif len(a)==5 and a[0]=='gerar': gerar(a[1],float(a[2]),float(a[3]),a[4])
    else: print(__doc__)
