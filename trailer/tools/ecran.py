"""ecran.py in.mp4 out.mp4 dossierA dossierB t_bascule
Remplace l'écran vert d'un ordinateur par des captures de site qui défilent
(dossier A avant t_bascule, dossier B après). Le son du plan est gardé."""
import sys, os, glob, subprocess, cv2, numpy as np
src, out, da, db, tb = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5])
A = sorted(glob.glob(da + '/*.jpg')); B = sorted(glob.glob(db + '/*.jpg'))
cap = cv2.VideoCapture(src); fps = cap.get(5); n = int(cap.get(7))
W, H = int(cap.get(3)), int(cap.get(4))
tmp = out + '.v.mp4'
wr = cv2.VideoWriter(tmp, cv2.VideoWriter_fourcc(*'mp4v'), fps, (W, H))
nA = int(tb * fps); nB = n - nA
prev = None
def order(p):
    p = p.reshape(4, 2).astype(np.float32); s = p.sum(1); d = np.diff(p, axis=1).ravel()
    return np.array([p[s.argmin()], p[d.argmin()], p[s.argmax()], p[d.argmax()]], np.float32)
for i in range(n):
    ok, f = cap.read()
    if not ok: break
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (38, 90, 70), (88, 255, 255))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    q = None
    if cs:
        c = max(cs, key=cv2.contourArea)
        if cv2.contourArea(c) > W * H * 0.01:
            hull = cv2.convexHull(c)
            for e in (0.02, 0.04, 0.06, 0.1):
                ap = cv2.approxPolyDP(hull, e * cv2.arcLength(hull, True), True)
                if len(ap) == 4: q = order(ap); break
            if q is None:
                q = order(cv2.boxPoints(cv2.minAreaRect(c)))
    if q is not None:
        q = q if prev is None else 0.6 * q + 0.4 * prev; prev = q
        if i < nA: img = cv2.imread(A[min(len(A) - 1, int(i / max(1, nA - 1) * (len(A) - 1)))])
        else: img = cv2.imread(B[min(len(B) - 1, int((i - nA) / max(1, nB - 1) * (len(B) - 1)))])
        h, w = img.shape[:2]
        M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q)
        warp = cv2.warpPerspective(img, M, (W, H), flags=cv2.INTER_AREA)
        poly = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(poly, q.astype(np.int32), 255)
        mm = cv2.dilate(np.maximum(poly, m), np.ones((5, 5), np.uint8))
        # garder les doigts / objets devant l'écran : seuls les pixels verts ou dans le quad loin des bords
        keep = cv2.bitwise_and(mm, cv2.bitwise_or(m, cv2.erode(poly, np.ones((25, 25), np.uint8))))
        keep = cv2.GaussianBlur(keep, (5, 5), 0).astype(np.float32)[..., None] / 255
        f = (warp * keep + f * (1 - keep)).astype(np.uint8)
        # léger reflet pour l'intégrer
        f = cv2.addWeighted(f, 1, cv2.GaussianBlur(f, (0, 0), 3), 0, 0)
    wr.write(f)
wr.release()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', src, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264',
                '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'copy', out], check=True)
os.remove(tmp)
