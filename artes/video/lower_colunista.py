# Lower third dos colunistas, identidade 2027 do Corre 89 (a partir de 18/01/2027)
# Mesmo desenho do lower third das paradas: nome em Anton na faixa vermelha, especialidade em Poppins na azul, lâmina amarela.
# Uso: python3 lower_colunista.py giovanna|thiago|julio 169|916 FPS pasta_saida   -> lt_0000.png ... (RGBA, tela cheia)
# Depois: ffmpeg -i video -framerate FPS -i pasta/lt_%04d.png -filter_complex "[0][1]overlay=eof_action=pass" ...
import sys, os, glob, subprocess
from fractions import Fraction
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

QUEM = {
    'giovanna': ('DRA. GIOVANNA BALEEIRO', 'Nutricionista esportiva e estética'),
    'thiago': ('DR. THIAGO COSENTINE', 'Ortopedista pós-graduado em medicina do esporte'),
    'julio': ('PROF. JULIO DOTTI', 'Treinador de corrida e triatlo'),
}
# Y: topo da faixa vermelha, meio, fim da azul | X: início do texto | tn/ta: tamanho do nome e da especialidade
FMT = {
    '169': dict(W=1920, H=1080, Y=(884, 978, 1044), X=96, tn=76, ta=36),
    '916': dict(W=1080, H=1920, Y=(1240, 1334, 1400), X=56, tn=76, ta=34),
}
INI, FIM = 1.0, 6.0          # entra em 1 s e termina de sair em 6 s
K = .2                       # inclinação do logo
RED, YEL, BLU, BLK, WHT = [tuple(int(h[i:i+2], 16) for i in (4, 2, 0)) for h in ('c1172b', 'f3b40d', '049ac9', '1e1e1c', 'f0f0f0')]

def fonte(nome):
    for d in (os.path.dirname(os.path.abspath(__file__)), '/usr/share/fonts/truetype'):
        a = glob.glob(f'{d}/**/{nome}', recursive=True)
        if a: return a[0]
    sys.exit('fonte não encontrada: ' + nome)

cl = lambda x: max(0., min(1., x))
eo = lambda x, p=4: 1 - (1 - cl(x)) ** p
mix = lambda a, b, t: tuple(int(round(p * (1 - t) + q * t)) for p, q in zip(a, b))

def cor(a, c):               # máscara -> BGRA premultiplicado
    return np.dstack([cv2.multiply(np.full(a.shape + (3,), c, np.uint8), cv2.merge([a] * 3), scale=1 / 255), a])

def texto(s, f, size, c, skew=0):
    f = ImageFont.truetype(f, size); b = f.getbbox(s); w, h = b[2] - b[0] + 12, b[3] - b[1] + 12
    im = Image.new('L', (w, h)); ImageDraw.Draw(im).text((6 - b[0], 6 - b[1]), s, fill=255, font=f); a = np.array(im)
    if skew: a = cv2.warpAffine(a, np.float32([[1, -skew, skew * h], [0, 1, 0]]), (int(w + skew * h) + 2, h), flags=cv2.INTER_CUBIC)
    return cor(a, c)

def reticula(h, w, cell=9, ang=37):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); c, s = np.cos(np.radians(ang)), np.sin(np.radians(ang)); k = 2 * np.pi / cell
    f = (np.cos((x * c + y * s) * k) + np.cos((-x * s + y * c) * k)) / 4 + .5
    r = np.sort(f.ravel()[::7]); g = np.interp(f, r[::50], np.linspace(0, 1, len(r[::50]))) * 255
    return cv2.bitwise_not(cv2.convertScaleAbs(np.clip((205 - g) * 4 + 128, 0, 255)))

def gera(quem, fmt, fps, saida):
    P = FMT[fmt]; W, H, X = P['W'], P['H'], P['X']; Y0, Y1, Y2 = P['Y']; nome, esp = QUEM[quem]
    os.makedirs(saida, exist_ok=True)
    T = texto(nome, fonte('Anton-Regular.ttf'), P['tn'], WHT, K)
    ta = P['ta']
    A = texto(esp, fonte('Poppins-Bold.ttf'), ta, WHT)
    while X + A.shape[1] + 90 > W: ta -= 1; A = texto(esp, fonte('Poppins-Bold.ttf'), ta, WHT)   # só encolhe se não couber
    wr = X + T.shape[1] + 70; wb = X + A.shape[1] + 50
    if max(wr, wb) + 40 > W: sys.exit(f'texto não cabe: {max(wr, wb)} px')
    dot = cor(reticula(Y1 - Y0, W), mix(RED, BLK, .3))

    def over(d, s, x, y, x1=None):
        h, w = s.shape[:2]; x, y = int(round(x)), int(y); a, b = max(0, x), min(W, x + w)
        if a >= b: return
        s = s[:, a - x:b - x]
        if x1 is not None:
            m = np.zeros(s.shape[:2], np.uint8)
            cv2.fillPoly(m, [np.round(np.array([(-9999, 0), (x1(y) - a, 0), (x1(y + h) - a, h), (-9999, h)]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
            s = cv2.multiply(s, cv2.merge([m] * 4), scale=1 / 255)
        r = d[y:y + h, a:b]; r[:] = cv2.add(cv2.multiply(r, cv2.merge([cv2.bitwise_not(s[:, :, 3])] * 4), scale=1 / 255), s)

    def ap(d, p, c):
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.array(p) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        y0, y1 = int(min(q[1] for q in p)) - 2, int(max(q[1] for q in p)) + 3; over(d, cor(m[y0:y1], c), 0, y0)

    def curva(t, a, b):
        return eo((t - a) / .38) * (1 if t < b else (1 - cl((t - b) / .36)) ** 2.2)

    n = int(np.ceil(FIM * fps)) + 1
    for i in range(n):
        t = i / fps; d = np.zeros((H, W, 4), np.uint8)
        r, b = curva(t, INI, FIM - .4), curva(t, INI + .22, FIM - .6)
        tt, aa = eo((t - INI - .18) / .42), eo((t - INI - .42) / .42)
        if t >= INI and r > .004:
            xr = lambda y: -60 + (wr + 60) * r - K * (y - Y0)
            xb = lambda y: -60 + (wb + 60) * b - K * (y - Y1)
            ap(d, [(0, Y0 + 12), (xr(Y0) + 12, Y0 + 12), (xr(Y1) + 12, Y1 + 12), (0, Y1 + 12)], BLK)
            L = min(640, wr * .8) * r + 1; x = wr * r - L * .88; y = Y0 - 26
            ap(d, [(x, y), (x + L + K * 17, y), (x + L, y + 17), (x + L * .62, y + 17 * .42)], YEL)
            if b > .004:
                ap(d, [(0, Y1), (xb(Y1) + 10, Y1), (xb(Y2) + 10, Y2 + 10), (0, Y2 + 10)], BLK)
                ap(d, [(0, Y1), (xb(Y1), Y1), (xb(Y2), Y2), (0, Y2)], BLU)
            ap(d, [(0, Y0), (xr(Y0), Y0), (xr(Y1), Y1), (0, Y1)], RED); over(d, dot, 0, Y0, xr)
            if tt > 0: over(d, T, X - (1 - tt) * (T.shape[1] + X + 60), (Y0 + Y1) // 2 - T.shape[0] // 2, xr)
            if aa > 0 and b > .004: over(d, A, X - (1 - aa) * (A.shape[1] + X + 60), (Y1 + Y2) // 2 - A.shape[0] // 2, xb)
        a = d[:, :, 3:].astype(np.float32); u = np.where(a > 0, d[:, :, :3] * 255. / np.maximum(a, 1), 0).clip(0, 255).astype(np.uint8)
        cv2.imwrite(f'{saida}/lt_{i:04d}.png', np.dstack([u, d[:, :, 3]]), [cv2.IMWRITE_PNG_COMPRESSION, 1])
    print(quem, fmt, n, 'quadros; largura', wr, wb, 'especialidade', ta)

if __name__ == '__main__':
    gera(sys.argv[1], sys.argv[2], float(Fraction(sys.argv[3])), sys.argv[4])
