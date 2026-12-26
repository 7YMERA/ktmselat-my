import glob,subprocess,os,sys
import numpy as np
from PIL import Image
R='/home/user/ktmselat-my/'; BAR=240/104; F=30; SR=48000
# shot, start bar, end bar, first frame, step, caption
E=[('sky',0,3.5,0,1,None),('dickson',3.5,5,45,1,'selat'),('ipoh',5,6.5,40,1,'ipoh'),('map',6.5,8,162,1,'kbk'),('bintulu',8,9.25,40,2,'kbk'),('city',9.25,10.5,100,2,'melaka'),('oldtown',10.5,12,30,2,'melaka'),('elmina',12,13.5,50,1,'elmina'),('putra',13.5,15,60,1,'putrajaya'),('end',15,17.15,0,0,None)]
fr=lambda b:round(b*BAR*F); N=fr(17.15); X=5
P={e[0]:sorted(glob.glob(e[0]+'/*.jpg')) for e in E}; K={k:np.asarray(Image.open(f'card-{k}.png').convert('RGBA'),dtype=np.float32) for k in('selat','ipoh','kbk','melaka','elmina','putrajaya')}
END=np.asarray(Image.open('card-end.png').convert('RGB'),dtype=np.float32)
def pic(e,i):
    if e[0]=='end': return END
    L=P[e[0]]; j=e[3]+(i-fr(e[1]))*e[4]; assert -20<j<len(L)+20,(e[0],j,len(L)); return np.asarray(Image.open(L[min(max(j,0),len(L)-1)]).convert('RGB'),dtype=np.float32)
s=lambda u:(lambda x:x*x*(3-2*x))(min(1,max(0,u)))
def cap(i):
    # one caption stays up across the two shots of the same line
    out=[]
    for k in K:
        S=[e for e in E if e[5]==k]; a,b=fr(S[0][1]),fr(S[-1][2]); v=s((i-a-4)/10)*s((b-3-i)/8)
        if v>0: out.append((k,v))
    return out
def sound():
    dec=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,dtype=np.float32).reshape(-1,2).copy()
    m=dec(R+'music/selat.mp3'); b=lambda n:round(n*BAR*SR); c=round(.03*SR); f=np.linspace(0,1,c)[:,None]
    a=m[:b(4)+c]; z=m[b(28):]; a[-c:]=a[-c:]*np.cos(f*np.pi/2)+z[:c]*np.sin(f*np.pi/2); o=np.concatenate([a,z[c:]]); n=round(N/F*SR); o=np.pad(o[:n],((0,max(0,n-len(o))),(0,0)))
    o[-SR:]*=np.linspace(1,0,SR)[:,None]
    v=dec(R+'music/voice/home.mp3'); at=round(1.1*SR); g=np.ones(n); r=round(.25*SR); g[at-r:at]=np.linspace(1,.42,r); g[at:at+len(v)]=.42; g[at+len(v):at+len(v)+2*r]=np.linspace(.42,1,2*r)
    print('peak music',abs(o).max(),'voice',abs(v).max()); o=o*g[:,None]*1.25; o[at:at+len(v)]+=v*(.85/abs(v).max()); pk=abs(o).max(); o*=min(1,.94/pk); o.astype(np.float32).tofile('t.f32')
sound()
os.makedirs(R+'trailer',exist_ok=True); out=R+'trailer/mind-the-train.mp4'
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-f','f32le','-ar',str(SR),'-ac','2','-i','t.f32','-c:v','libx264','-preset','medium','-crf','25','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
for i in range(N):
    n=max(j for j,e in enumerate(E) if fr(e[1])<=i); x=pic(E[n],i)
    # short dissolves, centred on the bar
    if n+1<len(E) and fr(E[n+1][1])-i<=X: x=x+(pic(E[n+1],i)-x)*s((X-(fr(E[n+1][1])-i)+1)/(2*X+1))
    elif n and i-fr(E[n][1])<X: p=pic(E[n-1],i); x=p+(x-p)*s((X+i-fr(E[n][1])+1)/(2*X+1))
    for k,v in cap(i): a=K[k][...,3:]/255*v; x=x*(1-a)+K[k][...,:3]*a
    if i<12: x=x*s((i+1)/12)
    ff.stdin.write(np.clip(x+.5,0,255).astype(np.uint8).tobytes())
ff.stdin.close(); assert ff.wait()==0; print(N/F,'s',round(os.path.getsize(out)/1048576,2),'MB')
