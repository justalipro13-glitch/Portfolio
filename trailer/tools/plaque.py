"""Retire une plaque d'immatriculation (rectangle clair sur carrosserie) : détection image par image
dans une fenêtre qui suit la plaque, puis on la repeint.
usage: plaque.py in.mp4 out.mp4 [t0 t1 x y]...  (plusieurs plages possibles ; x,y = centre de la plaque au début de la plage)"""
import sys, subprocess, cv2, numpy as np
src, dst = sys.argv[1], sys.argv[2]
rng = [tuple(map(float, sys.argv[i:i + 4])) for i in range(3, len(sys.argv), 4)]
cap = cv2.VideoCapture(src); fps = cap.get(5); w = int(cap.get(3)); h = int(cap.get(4))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(fps), '-i', '-',
    '-i', src, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'copy', dst], stdin=subprocess.PIPE)
state = {}; i = 0; n = 0
while True:
    ok, f = cap.read()
    if not ok: break
    t = i / fps; i += 1
    for k, (t0, t1, x0, y0) in enumerate(rng):
        if t0 <= t < t1:
            cx, cy = state.get(k, (x0, y0)); W = 80
            xa, ya = int(max(0, cx - W)), int(max(0, cy - W * 0.6))
            win = f[ya:int(cy + W * 0.6), xa:int(cx + W)]
            hsv = cv2.cvtColor(win, cv2.COLOR_BGR2HSV)
            m = ((hsv[..., 2] > 140) & (hsv[..., 1] < 70)).astype(np.uint8) * 255
            m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 7), np.uint8))
            cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            best = None
            for c in cs:
                bx, by, bw, bh = cv2.boundingRect(c)
                if bw < 8 or bh < 3 or not (2.2 * bh <= bw <= 7 * bh): continue
                d = np.hypot(xa + bx + bw / 2 - cx, ya + by + bh / 2 - cy)
                sc = bw * bh / (1 + d * 0.5)
                if best is None or sc > best[0]: best = (sc, bx, by, bw, bh)
            if best:
                _, bx, by, bw, bh = best
                state[k] = (xa + bx + bw / 2, ya + by + bh / 2)
                mk = np.zeros((h, w), np.uint8)
                pad = max(3, int(bh * 0.5))
                mk[ya + by - pad:ya + by + bh + pad, xa + bx - pad - 2:xa + bx + bw + pad + 2] = 255
                f = cv2.inpaint(f, mk, 7, cv2.INPAINT_TELEA); n += 1
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(dst, 'plaques repeintes', n)
