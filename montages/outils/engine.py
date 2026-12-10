"""Petit moteur de montage : clips -> recadrage 1080x1920, vitesse, zoom lent, transitions, étalonnage, textes ASS."""
import json, os, subprocess, sys

ROOT = "/home/user/Portfolio/source"
FONTS = "/tmp/claude-0/s/949759799109/scratchpad/fonts/static"
OUT = "/home/user/Portfolio/montages"
W, H, FPS = 1080, 1920, 30

_ids = {}
for l in open(os.path.join(ROOT, "ids.txt")):
    if l.strip():
        k, v = l.split(); _ids[k] = v
_bm = json.load(open(os.path.join(ROOT, "blobmap.json")))


def src(key):
    if key.startswith("/"): return key
    return os.path.normpath(os.path.join(ROOT, _bm[_ids["v:" + key]]))


def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass_file(path, styles, events):
    head = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "ScaledBorderAndShadow: yes", "",
            "[V4+ Styles]",
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding"]
    for name, s in styles.items():
        d = dict(font="Inter", size=60, color="&H00FFFFFF", outline_color="&H00000000", back="&H64000000", bold=0, italic=0, spacing=0,
                 border=1, outline=0, shadow=2, align=5, ml=80, mr=80, mv=0)
        d.update(s)
        if d['border'] == 3 and d['outline'] == 0:
            d['outline'] = 18; d['outline_color'] = d['back']
        elif d['border'] == 1 and d['outline'] == 0:
            d['outline'] = 2; d['outline_color'] = '&H90000000'
        head.append(f"Style: {name},{d['font']},{d['size']},{d['color']},&H000000FF,{d['outline_color']},{d['back']},{d['bold']},{d['italic']},0,0,100,100,{d['spacing']},0,{d['border']},{d['outline']},{d['shadow']},{d['align']},{d['ml']},{d['mr']},{d['mv']},1")
    head += ["", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for e in events:
        a, b, style, text = e[:4]
        layer = e[4] if len(e) > 4 else 0
        head.append(f"Dialogue: {layer},{ts(a)},{ts(b)},{style},,0,0,0,,{text}")
    open(path, "w").write("\n".join(head) + "\n")


def render(name, clips, styles, events, grade="", trans="fade", tdur=0.4, extra_vf=""):
    """clips: list of dict(key, ss, d, speed=1, zoom=0.06, pos='center', hflip=False, trans=None)"""
    os.makedirs(OUT, exist_ok=True)
    args = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
    fc = []
    lens = []
    for i, c in enumerate(clips):
        sp = c.get("speed", 1.0)
        need = c["d"] * sp
        args += ["-ss", str(c["ss"]), "-t", f"{need + 0.05:.3f}", "-i", src(c["key"])]
        z = c.get("zoom", 0.06)
        dd = c["d"]
        # zoom lent (ou dézoom si z<0) sur toute la durée du clip
        if z >= 0:
            sc = f"(1.02+{z}*t/{dd:.3f})"
        else:
            sc = f"(1.02+{-z}*(1-t/{dd:.3f}))"
        flip = ",hflip" if c.get("hflip") else ""
        fc.append(f"[{i}:v]setpts=(PTS-STARTPTS)/{sp},fps={FPS}{flip},"
                  f"scale=w='if(gt(iw/ih,{W}/{H}),-2,{W}*{sc})':h='if(gt(iw/ih,{W}/{H}),{H}*{sc},-2)':eval=frame:flags=lanczos,"
                  f"crop={W}:{H}:(iw-{W})/2:(ih-{H})/2,setsar=1,format=yuv420p,trim=duration={dd:.3f},setpts=PTS-STARTPTS,settb=AVTB[c{i}]")
        lens.append(dd)
    # enchaînement
    cur = "c0"; total = lens[0]
    for i in range(1, len(clips)):
        t = clips[i].get("trans", trans)
        td = clips[i].get("tdur", tdur)
        if t == "cut" or td <= 0:
            fc.append(f"[{cur}][c{i}]concat=n=2:v=1:a=0,settb=AVTB[x{i}]")
            total += lens[i]
        else:
            off = total - td
            fc.append(f"[{cur}][c{i}]xfade=transition={t}:duration={td}:offset={off:.3f},settb=AVTB[x{i}]")
            total = total + lens[i] - td
        cur = f"x{i}"
    # début de chaque clip dans le montage final (les fondus se chevauchent)
    starts = [0.0]; tt = lens[0]
    for i in range(1, len(clips)):
        t = clips[i].get("trans", trans); td = clips[i].get("tdur", tdur)
        if t == "cut" or td <= 0: starts.append(tt); tt += lens[i]
        else: starts.append(tt - td); tt = tt + lens[i] - td
    if callable(events): events = events(starts, total)
    ass = os.path.join(OUT, f".{name}.ass")
    ass_file(ass, styles, events)
    post = []
    if grade: post.append(grade)
    post.append("unsharp=5:5:0.6:5:5:0")
    if extra_vf: post.append(extra_vf)
    post.append(f"ass={ass}:fontsdir={FONTS}")
    post.append("format=yuv420p")
    fc.append(f"[{cur}]" + ",".join(post) + "[v]")
    out = os.path.join(OUT, name + ".mp4")
    args += ["-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=44100:cl=stereo",
             "-filter_complex", ";".join(fc), "-map", "[v]", "-map", f"{len(clips)}:a",
             "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-profile:v", "high",
             "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart", out]
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); sys.exit(1)
    os.remove(ass)
    print(f"{name}: {total:.1f}s")
    return out, total
