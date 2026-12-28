"""Remplace le contenu d'une bulle de pensée (cercle suivi image par image) par une image.
usage: bulle.py in.mp4 image.png out.mp4 t_debut t_fondu x y r [t_fin]
(x,y,r = position approximative de la bulle au début)"""
import cv2,sys,numpy as np,subprocess
src,imgp,out=sys.argv[1:4];t0,tf=float(sys.argv[4]),float(sys.argv[5]);px,py,pr=map(float,sys.argv[6:9]);t1=float(sys.argv[9]) if len(sys.argv)>9 else 1e9
cap=cv2.VideoCapture(src);fps=cap.get(5);W=int(cap.get(3));H=int(cap.get(4))
img=cv2.imread(imgp)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i',src,
  '-map','0:v','-map','1:a?','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','copy',out],stdin=subprocess.PIPE)
yy,xx=np.mgrid[0:H,0:W];i=0;last=None
while True:
    ok,f=cap.read()
    if not ok:break
    t=i/fps;i+=1
    if t0<=t<t1:
        g=cv2.medianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),5)
        c=cv2.HoughCircles(g,cv2.HOUGH_GRADIENT,1.2,60,param1=80,param2=40,minRadius=int(__import__("os").environ.get("MINR","50")),maxRadius=200)
        best=None
        if c is not None:
            for x,y,r in c[0]:
                d=np.hypot(x-px,y-py)+abs(r-pr)
                lim=60 if last else 80
                if d<lim and (best is None or d<best[0]):best=(d,x,y,r)
        if best: 
            _,x,y,r=best
            if last and best[0]<60: x,y,r=[0.5*a+0.5*b for a,b in zip((x,y,r),last)]
            px,py,pr=x,y,r;last=(x,y,r)
        x,y,r=px,py,pr
        ri=r*0.93;s=int(2*ri)+2
        im=cv2.resize(img,(s,s),interpolation=cv2.INTER_LANCZOS4)
        bl=cv2.GaussianBlur(im,(0,0),1.2);im=cv2.addWeighted(im,1.5,bl,-0.5,0)
        x0,y0=int(round(x-s/2)),int(round(y-s/2))
        lay=f.copy().astype(np.float32)
        xa,ya,xb,yb=max(x0,0),max(y0,0),min(x0+s,W),min(y0+s,H)
        lay[ya:yb,xa:xb]=im[ya-y0:yb-y0,xa-x0:xb-x0]
        d=np.hypot(xx-x,yy-y)
        m=np.clip((ri-d)/6,0,1)*min(1,(t-t0)/tf)
        o=f.astype(np.float32)*(1-m[...,None])+lay*m[...,None]
        # reflets de la bulle d'origine
        lum=f.astype(np.float32).mean(2);sat=f.max(2).astype(np.float32)-f.min(2)
        hl=np.clip((lum-215)/40,0,1)*np.clip((40-sat)/40,0,1)*m*0.8
        o=o*(1-hl[...,None])+255*hl[...,None]
        o=o*(1-m[...,None]*0.0)
        f=np.clip(o,0,255).astype(np.uint8)
    p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
