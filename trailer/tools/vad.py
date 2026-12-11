import sys, subprocess, webrtcvad, numpy as np
def speech(path, agg=3):
    pcm = subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar','16000','-af','highpass=f=200,lowpass=f=3500','-f','s16le','-'],capture_output=True).stdout
    v = webrtcvad.Vad(agg); fr = 480*2  # 30 ms
    flags = [v.is_speech(pcm[i:i+fr],16000) for i in range(0,len(pcm)-fr,fr)]
    # smooth: segments of speech >= 0.15s
    segs=[];s=None
    for i,f in enumerate(flags+[False]):
        t=i*0.03
        if f and s is None: s=t
        if not f and s is not None:
            if t-s>=0.15: segs.append((round(s,2),round(t,2)))
            s=None
    return segs
for p in sys.argv[1:]:
    print(p, speech(p))
