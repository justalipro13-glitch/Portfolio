"""Montage final de la bande-annonce : python3 build.py [h|v|both]"""
import json, subprocess, sys, os, shutil
sys.path.insert(0, os.path.dirname(__file__))
from timeline import CLIPS, TEXTS, XF, END_HOLD

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CL = os.path.join(ROOT, 'clips')
SCR = os.environ.get('SCR', '/tmp/claude-0/s/076361459566/scratchpad/edit')
os.makedirs(SCR, exist_ok=True)

def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

clips = []
for f, a, b in CLIPS:
    p = os.path.join(CL, f)
    b = b if b is not None else dur(p) - 0.05
    clips.append((p, a, b))
starts, acc = [], 0.0
for i, (p, a, b) in enumerate(clips):
    starts.append(acc)
    acc += (b - a) - XF
total = acc + XF + END_HOLD

items = []
for seq, a, b, kind, text, opt in TEXTS:
    s0, (p, ina, inb) = starts[seq - 1], clips[seq - 1]
    ga = s0 + (a - ina)
    gb = total if b is None else s0 + (b - ina)
    items.append(dict(start=round(ga, 3), end=round(gb, 3), kind=kind, text=text, opt=opt))

def build(vertical):
    tag = 'v' if vertical else 'h'
    W, H = (1080, 1920) if vertical else (1920, 1080)
    ij = os.path.join(SCR, f'items_{tag}.json')
    json.dump(dict(items=items, duration=total), open(ij, 'w'), ensure_ascii=False)
    fr = os.path.join(SCR, f'frames_{tag}')
    shutil.rmtree(fr, ignore_errors=True)
    subprocess.run(['node', os.path.join(ROOT, 'tools', 'render_overlay.js'), ij, fr, '1' if vertical else '0'], check=True)

    args = ['ffmpeg', '-v', 'error', '-stats', '-y']
    for p, a, b in clips:
        args += ['-i', p]
    args += ['-framerate', '30', '-i', os.path.join(fr, '%05d.png')]
    n = len(clips)
    fl = []
    for i, (p, a, b) in enumerate(clips):
        base = f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30"
        if vertical:
            fl.append(f"{base},split[a{i}][b{i}]")
            fl.append(f"[a{i}]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.12:saturation=1.1[bg{i}]")
            fl.append(f"[b{i}]scale=1080:-2:flags=lanczos[fg{i}]")
            fl.append(f"[bg{i}][fg{i}]overlay=0:(H-h)/2,setsar=1,format=yuv420p[v{i}]")
        else:
            fl.append(f"{base},scale=1920:-2:flags=lanczos,crop=1920:1080,unsharp=5:5:0.4,setsar=1,format=yuv420p[v{i}]")
        fl.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[a{i}]")
    prev_v, prev_a = 'v0', 'a0'
    for i in range(1, n):
        trans = 'fadeblack' if i in (1, 7) else ('slideleft' if i == 3 else ('fadewhite' if i == 6 else 'fade'))
        fl.append(f"[{prev_v}][v{i}]xfade=transition={trans}:duration={XF}:offset={starts[i]:.3f}[x{i}]")
        fl.append(f"[{prev_a}][a{i}]acrossfade=d={XF}:c1=tri:c2=tri[y{i}]")
        prev_v, prev_a = f'x{i}', f'y{i}'
    fl.append(f"[{prev_v}]tpad=stop_mode=add:stop_duration={END_HOLD}:color=black,fade=t=out:st={total-END_HOLD-0.8}:d=1.2:color=0x0e0806[vb]")
    fl.append(f"[{n}:v]format=rgba[ov]")
    fl.append(f"[vb][ov]overlay=0:0:format=auto,format=yuv420p,fade=t=in:st=0:d=0.8[vout]")
    fl.append(f"[{prev_a}]apad=pad_dur={END_HOLD},afade=t=out:st={total-END_HOLD-1.0}:d={END_HOLD+0.9},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[aout]")
    out = os.path.join(ROOT, f"Alicia-bande-annonce-{'9x16' if vertical else '16x9'}.mp4")
    args += ['-filter_complex', ';'.join(fl), '-map', '[vout]', '-map', '[aout]', '-t', f'{total:.3f}',
             '-c:v', 'libx264', '-preset', 'slow', '-crf', '21', '-maxrate', '7M', '-bufsize', '14M', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
             '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]
    subprocess.run(args, check=True)
    print(out, round(total, 2), 's')

mode = sys.argv[1] if len(sys.argv) > 1 else 'both'
print('durée totale', round(total, 2))
if mode in ('h', 'both'): build(False)
if mode in ('v', 'both'): build(True)
