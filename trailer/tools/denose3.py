"""Efface l'anneau de nez par suivi : on donne sa position sur une image de référence,
il est suivi image par image (corrélation sur un patch nez + anneau) puis repeint.
Usage : python3 tools/denose3.py in.mp4 out.mp4 t_ref x y t0 t1 [rayon]
Coordonnées du plan d'origine. Écrit aussi out.track.txt (positions) pour vérification.
"""
import sys
import subprocess
import cv2
import numpy as np

src, dst = sys.argv[1], sys.argv[2]
tref, X, Y, t0, t1 = float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])
R = int(sys.argv[8]) if len(sys.argv) > 8 else 11
P = 34          # demi-taille du patch suivi
SEARCH = 26     # déplacement max entre deux images

cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS)
frames = []
while True:
    ok, f = cap.read()
    if not ok:
        break
    frames.append(f)
w, h = frames[0].shape[1], frames[0].shape[0]
iref = int(round(tref * fps))
i0, i1 = max(0, int(t0 * fps)), min(len(frames) - 1, int(np.ceil(t1 * fps)))
g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]


def patch(img, x, y):
    return img[y - P:y + P, x - P:x + P]


pos = {iref: (X, Y)}
for direction in (1, -1):
    tpl = patch(g[iref], X, Y).copy()
    x, y = X, Y
    i = iref + direction
    while i0 <= i <= i1:
        xa, ya = max(0, x - P - SEARCH), max(0, y - P - SEARCH)
        area = g[i][ya:y + P + SEARCH, xa:x + P + SEARCH]
        if area.shape[0] > tpl.shape[0] and area.shape[1] > tpl.shape[1]:
            res = cv2.matchTemplate(area, tpl, cv2.TM_CCOEFF_NORMED)
            _, sc, _, loc = cv2.minMaxLoc(res)
            if sc > 0.45:
                x, y = xa + loc[0] + P, ya + loc[1] + P
                # mise à jour douce du modèle (le visage tourne un peu)
                tpl = cv2.addWeighted(tpl, 0.7, patch(g[i], x, y), 0.3, 0).astype(np.uint8) \
                    if patch(g[i], x, y).shape == tpl.shape else tpl
        pos[i] = (x, y)
        i += direction

tmp = dst + '.v.mp4'
wr = cv2.VideoWriter(tmp, cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))
with open(dst + '.track.txt', 'w') as tr:
    for i, f in enumerate(frames):
        if i in pos and i0 <= i <= i1:
            x, y = pos[i]
            m = np.zeros((h, w), np.uint8)
            cv2.circle(m, (x, y), R, 255, -1)
            f = cv2.inpaint(f, m, 5, cv2.INPAINT_TELEA)
            tr.write(f'{i / fps:.2f} {x} {y}\n')
        wr.write(f)
wr.release()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', src, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-crf', '14',
                '-pix_fmt', 'yuv420p', '-c:a', 'copy', dst], check=True)
subprocess.run(['rm', '-f', tmp])
print(dst, 'images suivies', len([i for i in pos if i0 <= i <= i1]))
