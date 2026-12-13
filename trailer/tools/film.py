"""Montage du court-métrage : python3 film.py [h|v|both]
Images : clips/ (anciens plans, muets) + clips2/ (nouveaux plans, ambiance gardée).
Son : ambiance des plans + musique (audio/music.wav) + voix (audio/voix/*.mp3 placés par audio/voix.json)
      avec baisse automatique de la musique sous la voix.
"""
import json, subprocess, sys, os, shutil, hashlib
sys.path.insert(0, os.path.dirname(__file__))
import importlib
_tl = importlib.import_module(os.environ.get('TL', 'film_timeline'))
SEGMENTS, TEXTS, END_HOLD = _tl.SEGMENTS, _tl.TEXTS, _tl.END_HOLD
CVOICES = getattr(_tl, 'VOICES', [])      # (segment, t relatif, plan source, début, fin, gain)
OUTNAME = getattr(_tl, 'OUTNAME', 'Alicia-court-metrage')
MUSIC = getattr(_tl, 'MUSIC', 'music.wav')
MUSVOL = getattr(_tl, 'MUSVOL', 0.55)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DIRS = {'d': os.path.join(ROOT, 'audio', 'voix_dialogues'), 'c': os.path.join(ROOT, 'clips'), 'n': os.path.join(ROOT, 'clips2')}
AUD = os.path.join(ROOT, 'audio')
SCR = os.environ.get('SCR', '/tmp/claude-0/s/076361459566/scratchpad/film')
os.makedirs(SCR, exist_ok=True)
XD = 0.6


def run(a):
    subprocess.run(a, check=True)


def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))


def sdur(a, b, o):
    return (b - a) / o.get('speed', 1.0)


def src(f):
    d, n = f.split('/')
    return os.path.join(DIRS[d], n)


segs = [s for s in SEGMENTS if os.path.exists(src(s[1]))]
PREVIEW = os.environ.get('PREVIEW')      # aperçu : s'arrête après ce segment
if PREVIEW:
    segs = segs[:[s[0] for s in segs].index(PREVIEW) + 1]
    END_HOLD = 1.0
    OUTNAME += '-debut'
missing = [s[0] for s in SEGMENTS if not os.path.exists(src(s[1]))]
if missing:
    print('ATTENTION plans manquants, ignorés :', missing)

# ---- temps de chaque segment dans le film ----
starts, acc = {}, 0.0
plan = []
for i, (sid, f, a, b, o) in enumerate(segs):
    x = o.get('x', 'fade') if i else 'cut'
    xd = 0.0 if x == 'cut' else o.get('xd', XD)
    acc -= xd
    starts[sid] = acc
    plan.append((sid, f, a, b, o, x, xd, acc))
    acc += sdur(a, b, o)
total = acc + END_HOLD

items = []
for sid, a, b, kind, text, opt in TEXTS:
    if sid not in starts:
        continue
    s0 = starts[sid]
    items.append(dict(start=round(s0 + a, 3), end=round(total if b is None else s0 + b, 3), kind=kind, text=text, opt=opt))


def norm(seg, vertical):
    sid, f, a, b, o = seg[:5]
    key = hashlib.md5(json.dumps([f, a, b, o, vertical, os.path.getmtime(src(f))]).encode()).hexdigest()[:10]
    out = os.path.join(SCR, f"seg_{'v' if vertical else 'h'}_{sid}_{key}.mp4")
    if os.path.exists(out):
        return out
    sp = o.get('speed', 1.0)
    vf = f"trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},fps=30"
    for (bx, by, bw, bh) in o.get('blur', []):
        vf += f",split[m{bx}][n{bx}];[n{bx}]crop={bw}:{bh}:{bx}:{by},boxblur=18:3[bb{bx}];[m{bx}][bb{bx}]overlay={bx}:{by}"
    if o.get('memo'):
        vf += ",colorbalance=rs=.07:gs=.03:bs=-.07:rm=.05:bm=-.04,eq=saturation=0.85:brightness=0.03,vignette=angle=PI/4.5,noise=alls=7:allf=t"
    if o.get('black'):
        vf += ",drawbox=c=black:t=fill"
    if 'crop' in o:
        x, y, w, h = o['crop']
        vf += f",crop={w}:{h}:{x}:{y}"
    if o.get('flip'):
        vf += ",hflip"
    if vertical:
        vf = (f"{vf},split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.12:saturation=1.1[bg];"
              f"[b]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2,setsar=1,format=yuv420p")
    else:
        vf += ",scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080"
        kb = o.get('kb')
        D = max(0.3, b - a)
        if kb == 'punch':      # gros plan qui se pose vite (accroche)
            z = f"(1.0+0.16*max(0,1-t/0.35)+0.05*t/{D})"
        elif kb == 'in':
            z = f"(1.0+0.12*t/{D})"
        elif kb == 'out':
            z = f"(1.12-0.12*t/{D})"
        elif kb in ('left', 'right', 'up'):
            z = "1.12"
        else:
            z = None
        if z:
            if kb == 'left':
                cx, cy = f"(iw-1920)*(1-t/{D})", "(ih-1080)/2"
            elif kb == 'right':
                cx, cy = f"(iw-1920)*t/{D}", "(ih-1080)/2"
            elif kb == 'up':
                cx, cy = "(iw-1920)/2", f"(ih-1080)*(1-t/{D})"
            else:
                cx, cy = "(iw-1920)/2", "(ih-1080)/2"
            vf += (f",scale=w='trunc(1920*{z}/2)*2':h=-2:eval=frame:flags=bicubic,"
                   f"crop=1920:1080:'{cx}':'{cy}'")
        vf += ",unsharp=5:5:0.4,setsar=1,format=yuv420p"
    amb = o.get('amb', 0)
    d = sdur(a, b, o)
    args = ['ffmpeg', '-v', 'error', '-y', '-i', src(f), '-f', 'lavfi', '-t', f'{d}', '-i', 'anullsrc=r=48000:cl=stereo']
    if amb > 0:
        af = f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{'atempo=%s,' % max(0.5, o.get('speed', 1.0)) if o.get('speed') else ''}aresample=48000,aformat=channel_layouts=stereo,volume={amb},afade=t=in:d=0.15,afade=t=out:st={max(0, d-0.2)}:d=0.2,apad[ao]"
    else:
        af = "[1:a]anull[ao]"
    args += ['-filter_complex', f"[0:v]{vf}[vo];{af}", '-map', '[vo]', '-map', '[ao]', '-t', f'{d}',
             '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', out.replace('.mp4', '.mkv')]
    run(args)
    os.rename(out.replace('.mp4', '.mkv'), out)
    return out


def build(vertical):
    tag = ('v' if vertical else 'h') + ('p' if PREVIEW else '')
    FINAL_ONLY = os.environ.get('FINAL_ONLY')   # réutilise base + textes déjà calculés (son et encodage seulement)
    files = [] if FINAL_ONLY else [norm(p, vertical) for p in plan]
    # 1) enchaînement image + ambiance, par morceaux (mémoire limitée)
    def chain(entries, out):
        # entries : liste de (fichier, durée, transition, durée_transition) ; la 1re transition est ignorée
        args = ['ffmpeg', '-v', 'error', '-y']
        for e in entries:
            args += ['-i', e[0]]
        fl = [f"[{i}:v]fps=30,settb=1/30,setpts=N/30/TB,format=yuv420p[iv{i}];[{i}:a]aresample=48000,asetpts=N/SR/TB[ia{i}]" for i in range(len(entries))]
        pv, pa, length = 'iv0', 'ia0', entries[0][1]
        for i in range(1, len(entries)):
            _, d, x, xd = entries[i]
            if x == 'cut':
                fl.append(f"[{pv}][{pa}][iv{i}][ia{i}]concat=n=2:v=1:a=1[xc{i}][y{i}];[xc{i}]settb=1/30[x{i}]")
            else:
                fl.append(f"[{pv}][iv{i}]xfade=transition={x}:duration={xd}:offset={length - xd:.3f}[x{i}]")
                fl.append(f"[{pa}][ia{i}]acrossfade=d={xd}:c1=tri:c2=tri[y{i}]")
            length += d - xd
            pv, pa = f'x{i}', f'y{i}'
        run(args + ['-filter_complex', ';'.join(fl), '-map', f'[{pv}]', '-map', f'[{pa}]', '-t', f'{length:.3f}',
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '15', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', out])
        return length
    base = os.path.join(SCR, f'base_{tag}.mkv')
    fr = os.path.join(SCR, f'frames_{tag}')
    if FINAL_ONLY:
        return final(vertical, tag, base, fr)
    K = 6
    chunks = []
    for c in range(0, len(plan), K):
        part = plan[c:c + K]
        ent = [(files[c + j], sdur(p[2], p[3], p[4]), p[5], p[6]) for j, p in enumerate(part)]
        cf = os.path.join(SCR, f'chunk_{tag}_{c // K:02d}.mkv')
        L = chain(ent, cf)
        chunks.append((cf, L, part[0][5], part[0][6]))
        print('morceau', c // K, round(L, 2), flush=True)
    base0 = os.path.join(SCR, f'base0_{tag}.mkv')
    L = chain(chunks, base0)
    base = os.path.join(SCR, f'base_{tag}.mkv')
    run(['ffmpeg', '-v', 'error', '-y', '-i', base0, '-vf', (f'tpad=stop_mode=clone:stop_duration={END_HOLD}' if getattr(_tl, 'END_FREEZE', False) else f'tpad=stop_mode=add:stop_duration={END_HOLD}:color=black'),
         '-af', f'apad=pad_dur={END_HOLD}', '-t', f'{total:.3f}', '-c:v', 'libx264', '-preset', 'fast', '-crf', '15',
         '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', base])

    # 2) textes animés
    ij = os.path.join(SCR, f'items_{tag}.json')
    json.dump(dict(items=items, duration=total), open(ij, 'w'), ensure_ascii=False)
    fr = os.path.join(SCR, f'frames_{tag}')
    shutil.rmtree(fr, ignore_errors=True)
    run(['node', os.path.join(ROOT, 'tools', 'render_overlay.js'), ij, fr, '1' if vertical else '0'])

    return final(vertical, tag, base, fr)


def final(vertical, tag, base, fr):
    # 3) son : ambiance + musique (baissée sous la voix) + voix
    args = ['ffmpeg', '-v', 'error', '-stats', '-y', '-i', base, '-framerate', '30', '-i', os.path.join(fr, '%05d.png')]
    fl = ["[1:v]format=rgba[ov]",
          f"[0:v][ov]overlay=0:0:format=auto,fade=t=in:st=0:d=0.5,fade=t=out:st={total-1.6}:d=1.5,format=yuv420p[vout]",
          "[0:a]volume=1.0[amb]"]
    mix = ['[amb]']
    n = 2
    music = os.path.join(AUD, MUSIC)
    vj = os.path.join(AUD, 'voix.json')
    voices = json.load(open(vj)) if os.path.exists(vj) else []
    voices = [v for v in voices if v['seg'] in starts and os.path.exists(os.path.join(AUD, 'voix', v['file']))]
    cv = [v for v in CVOICES if v[0] in starts]
    if voices or cv:
        parts = []
        for (sg, tr, f, a, b, g) in cv:
            args += ['-i', src(f)]
            ms = int((starts[sg] + tr) * 1000)
            fl.append(f"[{n}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,highpass=f=90,"
                      f"afade=t=in:d=0.06,afade=t=out:st={max(0, b-a-0.12):.3f}:d=0.12,volume={g},adelay={ms}|{ms}[vo{n}]")
            parts.append(f'[vo{n}]')
            n += 1
        for v in voices:
            args += ['-i', os.path.join(AUD, 'voix', v['file'])]
            ms = int((starts[v['seg']] + v['t']) * 1000)
            fl.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={v.get('gain', 1.0)},adelay={ms}|{ms}[vo{n}]")
            parts.append(f'[vo{n}]')
            n += 1
        fl.append(f"{''.join(parts)}amix=inputs={len(parts)}:normalize=0,apad,atrim=0:{total:.3f},asplit=2[voice][vkey]")
    if os.path.exists(music):
        args += ['-i', music]
        fl.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{total:.3f},volume={MUSVOL},afade=t=out:st={total-3.5}:d=3.5[mus]")
        if voices or cv:
            fl.append("[mus][vkey]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=600:makeup=1[musd]")
            mix.append('[musd]')
        else:
            mix.append('[mus]')
        n += 1
    sfx = os.path.join(AUD, 'sfx.wav')
    if os.path.exists(sfx) and getattr(_tl, 'USE_SFX', False):
        args += ['-i', sfx]
        fl.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{total:.3f},volume={getattr(_tl, 'SFXVOL', 1.0)}[sfx]")
        mix.append('[sfx]')
        n += 1
    if voices or cv:
        mix.append('[voice]')
    fl.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0,afade=t=out:st={total-2.5}:d=2.4,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[aout]")
    out = os.path.join(ROOT, f"{OUTNAME}-{'9x16' if vertical else '16x9'}.mp4")
    # son et image en deux passes séparées (une seule passe se bloquait juste avant la fin), puis assemblage
    aud = os.path.join(SCR, f'mix_{tag}.wav')
    vid = os.path.join(SCR, f'video_{tag}.mp4')
    run(args + ['-filter_complex', ';'.join(fl[2:]), '-map', '[aout]', '-t', f'{total:.3f}', '-c:a', 'pcm_s16le', aud])
    print('son ok', flush=True)
    run(args[:11] + ['-filter_complex', ';'.join(fl[:2]), '-map', '[vout]', '-t', f'{total:.3f}',
             '-c:v', 'libx264', '-preset', 'slow', '-crf', os.environ.get('CRF', '25'), '-maxrate', os.environ.get('MAXRATE', '1900k'), '-bufsize', '3800k',
             '-pix_fmt', 'yuv420p', '-profile:v', 'high', vid])
    print('image ok', flush=True)
    run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', aud, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
         '-c:a', 'aac', '-b:a', '160k', '-t', f'{total:.3f}', '-movflags', '+faststart', out])
    print(out, round(total, 2), 's', round(os.path.getsize(out) / 1e6, 1), 'Mo')


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'both'
    print('durée totale', round(total, 2), 's')
    if mode == 'starts':
        for k, v in starts.items():
            print(k, round(v, 2))
        for it in items:
            print(' ', it['start'], it['end'], it['kind'], it['text'][:40])
    if mode in ('h', 'both'):
        build(False)
    if mode in ('v', 'both'):
        build(True)
