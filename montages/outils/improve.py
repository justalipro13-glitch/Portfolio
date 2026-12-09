"""Retouche des 3 montages d'Alicia : netteté, étalonnage, passage en 1080x1920. Le son d'origine est gardé."""
import subprocess, sys
U = "/root/.claude/uploads/9f465334-37d5-5dfd-99c2-74a0450a12a9/"
O = "/home/user/Portfolio/montages/"
JOBS = [
    ("bcaf05c4-v24044gl0000d0qg8dfog65nvgbp3qhg.mp4", "12-ameliore-this-place-and-you.mp4",
     "eq=contrast=1.06:saturation=1.12:gamma=0.98,colorbalance=rm=0.04:bm=-0.04:rh=0.03:bh=-0.02,vignette=PI/6"),
    ("2e0b8a96-v24044gl0000d1e3ig7og65h3c9ekrog.mp4", "13-ameliore-plage-noir-et-blanc.mp4",
     "eq=contrast=1.14:gamma=0.96,curves=preset=strong_contrast:interp=pchip,vignette=PI/5,noise=alls=4:allf=t"),
    ("fabd7219-v24044gl0000d1vv5kvog65kj5sr8kl0.mp4", "14-ameliore-street-food.mp4",
     "eq=contrast=1.07:saturation=1.15:gamma=1.03,colorbalance=rs=0.03:bs=-0.02,vignette=PI/7"),
]
for src, out, grade in JOBS:
    if len(sys.argv) > 1 and out[:2] not in sys.argv[1:]: continue
    vf = f"scale=1080:1920:flags=lanczos,{grade},unsharp=5:5:0.7:5:5:0,format=yuv420p"
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", U + src, "-vf", vf, "-c:v", "libx264", "-preset", "medium",
                        "-crf", "21", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                        "-movflags", "+faststart", O + out], capture_output=True, text=True)
    print(out, "OK" if r.returncode == 0 else r.stderr[-800:])
