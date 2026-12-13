"""Efface l'anneau de nez (doré ou clair) d'un plan, image par image.

Détection : petites structures claires et fines (top-hat) de teinte dorée/blanche dans une zone autour du nez,
puis « inpainting » (on repeint la peau autour).
Usage : python3 tools/denose2.py in.mp4 out.mp4 x0 y0 x1 y1 [t0 t1]
Les coordonnées sont celles du plan d'origine (avant retournement / recadrage).
"""
import sys
import subprocess
import cv2
import numpy as np

src, dst = sys.argv[1], sys.argv[2]
X0, Y0, X1, Y1 = map(int, sys.argv[3:7])
t0 = float(sys.argv[7]) if len(sys.argv) > 7 else 0
t1 = float(sys.argv[8]) if len(sys.argv) > 8 else 1e9
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS)
w, h = int(cap.get(3)), int(cap.get(4))
tmp = dst + '.v.mp4'
wr = cv2.VideoWriter(tmp, cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))
i = hit = 0
while True:
    ok, f = cap.read()
    if not ok:
        break
    t = i / fps
    if t0 <= t <= t1:
        roi = f[Y0:Y1, X0:X1]
        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
        H, S, V = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2]
        th = cv2.morphologyEx(V, cv2.MORPH_TOPHAT, K)
        gold = (H >= 14) & (H <= 40) & (S >= 50) & (V >= 150)
        white = (S < 60) & (V >= 190)
        m = (((gold | white) & (th > 22))).astype(np.uint8)
        n, lab, st, cen = cv2.connectedComponentsWithStats(m)
        keep = np.zeros_like(m)
        for k in range(1, n):
            if st[k, cv2.CC_STAT_AREA] >= 4:
                keep[lab == k] = 255
        if keep.any():
            keep = cv2.dilate(keep, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
            mask = np.zeros((h, w), np.uint8)
            mask[Y0:Y1, X0:X1] = keep
            f = cv2.inpaint(f, mask, 6, cv2.INPAINT_TELEA)
            hit += 1
    wr.write(f)
    i += 1
wr.release()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', src, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-crf', '14',
                '-pix_fmt', 'yuv420p', '-c:a', 'copy', dst], check=True)
subprocess.run(['rm', '-f', tmp])
print(dst, 'images corrigées', hit, '/', i)
