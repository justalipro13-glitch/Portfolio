"""Efface un petit élément (plaque, logo, faux texte) en le suivant image par image puis en le repeignant.
usage: efface.py in.mp4 out.mp4 t_ref x y l h t0 t1   (rectangle sur l'image de référence, coordonnées du plan d'origine)"""
import sys, subprocess, cv2, numpy as np
src, dst = sys.argv[1], sys.argv[2]
tref, X, Y, L, H, t0, t1 = map(float, sys.argv[3:10]); X, Y, L, H = int(X), int(Y), int(L), int(H)
cap = cv2.VideoCapture(src); fps = cap.get(5); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(f)
h, w = fr[0].shape[:2]; P = 24
g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in fr]
iref = int(round(tref * fps)); i0 = max(0, int(t0 * fps)); i1 = min(len(fr) - 1, int(np.ceil(t1 * fps)))
pos = {iref: (X, Y)}
def track(rng):
    x, y = X, Y; tpl = g[iref][max(0, y - P):y + H + P, max(0, x - P):x + L + P]
    for i in rng:
        S = 30
        ya, xa = max(0, y - P - S), max(0, x - P - S)
        reg = g[i][ya:y + H + P + S, xa:x + L + P + S]
        if reg.shape[0] < tpl.shape[0] or reg.shape[1] < tpl.shape[1]: pos[i] = (x, y); continue
        r = cv2.matchTemplate(reg, tpl, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
        x, y = xa + ml[0] + (P if X - P >= 0 else X), ya + ml[1] + (P if Y - P >= 0 else Y)
        pos[i] = (x, y); tpl = g[i][max(0, y - P):y + H + P, max(0, x - P):x + L + P]
track(range(iref + 1, i1 + 1)); track(range(iref - 1, i0 - 1, -1))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(fps), '-i', '-',
    '-i', src, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'copy', dst], stdin=subprocess.PIPE)
for i, f in enumerate(fr):
    if i in pos:
        x, y = pos[i]; m = np.zeros((h, w), np.uint8); m[max(0, y):y + H, max(0, x):x + L] = 255
        m = cv2.dilate(m, np.ones((5, 5), np.uint8))
        hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)   # on ne repeint pas la peau (main posée sur la plaque)
        skin = cv2.dilate(((hsv[..., 0] < 22) & (hsv[..., 1] > 105) & (hsv[..., 2] > 110)).astype(np.uint8) * 255, np.ones((7, 7), np.uint8))
        m[skin > 0] = 0
        f = cv2.inpaint(f, m, 7, cv2.INPAINT_TELEA)
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(dst, 'images traitées', len(pos))
