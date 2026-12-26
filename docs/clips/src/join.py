import sys,os,glob,subprocess
import numpy as np
from PIL import Image
R='/home/user/ktmselat-my/docs/'
C={'sky-ride':(['sky'],30),'melaka':(['city','oldtown'],30),'borneo-dive':(['map','bintulu'],30)}
name=sys.argv[1]; shots,X=C[name]; I=lambda f:np.asarray(Image.open(f).convert('RGB'),dtype=np.float32)
L=[sorted(glob.glob(f'{s}/*.jpg')) for s in shots]; os.makedirs(R+'clips',exist_ok=True)
e=lambda u:u*u*(3-2*u)
# the first X frames of the first shot are used up by the last dissolve, so the end meets the start with no jump
seq=[(a,None,0) for a in L[0][X:len(L[0])-(X if len(L)>1 or True else 0)]]
for n in range(len(L)):
    a=L[n]; b=L[(n+1)%len(L)]
    seq+=[(a[len(a)-X+i],b[i],e((i+1)/(X+1))) for i in range(X)]
    if n+1<len(L): seq+=[(f,None,0) for f in b[X:len(b)-X]]
out=R+f'clips/{name}.mp4'
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-an','-c:v','libx264','-preset','slow','-crf','21','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
for a,b,k in seq:
    x=I(a)
    if b: x=x*(1-k)+I(b)*k
    p.stdin.write(np.clip(x+.5,0,255).astype(np.uint8).tobytes())
p.stdin.close(); assert p.wait()==0
print(name,len(seq)/30,'s',round(os.path.getsize(out)/1048576,2),'MB mp4',flush=True)
