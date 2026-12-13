"""Efface la petite boucle de nez d'un plan (détection du point clair dans la zone du nez + inpainting).
Usage : python3 tools/denose.py in.mp4 out.mp4 t0 t1 x0 y0 x1 y1"""
import sys, subprocess, cv2, numpy as np
src, dst, t0, t1 = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
X0, Y0, X1, Y1 = map(int, sys.argv[5:9])
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS)
w, h = int(cap.get(3)), int(cap.get(4))
tmp = dst + '.v.mp4'
wr = cv2.VideoWriter(tmp, cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))
i, hit = 0, 0
while True:
    ok, f = cap.read()
    if not ok:
        break
    t = i / fps
    if t0 <= t <= t1:
        roi = f[Y0:Y1, X0:X1]
        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
        m = ((hsv[..., 2] > 185) & (hsv[..., 1] < 70)).astype(np.uint8)
        n, lab, st, cen = cv2.connectedComponentsWithStats(m)
        if n > 1:
            k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
            if st[k, cv2.CC_STAT_AREA] >= 6:
                cx, cy = cen[k]
                mask = np.zeros((h, w), np.uint8)
                cv2.circle(mask, (int(cx) + X0, int(cy) + Y0), 15, 255, -1)
                f = cv2.inpaint(f, mask, 7, cv2.INPAINT_TELEA)
                hit += 1
    wr.write(f)
    i += 1
wr.release()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', src, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '14',
                '-pix_fmt', 'yuv420p', '-c:a', 'copy', dst], check=True)
print('images corrigées', hit)
