# Writes the site's music. Original tunes, played by the FluidR3 GM sound set (MIT licence).
# Needs: fluidsynth, fluid-soundfont-gm, ffmpeg, numpy.   python3 compose.py [name ...]
import re,struct,subprocess,sys,os,random,wave
import numpy as np
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');TMP=os.environ.get('TMPDIR','/tmp')
PC={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
Q={'':[0,4,7],'m':[0,3,7],'7':[0,4,7,10],'m7':[0,3,7,10],'M7':[0,4,7,11],'6':[0,4,7,9],'m6':[0,3,7,9],'9':[4,7,10,14],'m9':[0,3,7,10],'M9':[4,7,11,14],'sus':[0,5,7,10],'add9':[0,4,7,14],'5':[0,7,12],'dim':[0,3,6,9]}
def pc(s): return PC[s[0]]+s.count('#')-s[1:].count('b')
def note(s): m=re.match(r'([A-G][#b]?)(\d)$',s); return pc(m[1])+12*(int(m[2])+1)
def chord(s): m=re.match(r'([A-G][#b]?)(.*)$',s); return pc(m[1]),Q[m[2]]
def voice(s,lo): # close voicing from lo upward
    r,q=chord(s); return sorted(lo+((r+i-lo)%12) for i in q)
class Song:
    def __init__(s,bpm,beats=4,seed=1): s.bpm=bpm;s.bb=beats;s.ev=[];s.ch={};s.R=random.Random(seed);s.gongs=[]
    def inst(s,name,prog,vol=90,pan=64,rev=50,bank=0): c=9 if bank else [i for i in range(16) if i!=9][len([k for k in s.ch if k!='dr'])]; s.ch[name]=c; s.ev+=[(0,0,[0xC0|c,prog]),(0,0,[0xB0|c,7,vol]),(0,0,[0xB0|c,10,pan]),(0,0,[0xB0|c,91,rev])]
    def n(s,i,beat,p,d,v,sw=0): # small human wobble in time and touch
        c=s.ch[i];t=max(0,beat+s.R.uniform(-.012,.012));v=int(max(8,min(120,v*s.R.uniform(.9,1.08))));s.ev+=[(t,2,[0x90|c,p,v]),(t+max(.05,d),1,[0x80|c,p,0])]
    def tune(s,i,bar,txt,v=80,leg=.94,tr=0): # "D5/1 r/.5 E5/.5"; ~ before a note adds a quick grace from above
        b=bar*s.bb
        for w in txt.replace('|',' ').split():
            a,d=w.split('/');d=float(d)
            if a!='r':
                g=a[0]=='~';p=note(a.lstrip('~'))+tr
                if g: s.n(i,b-.0,p+2,.1,v*.7);s.n(i,b+.12,p,d*leg-.12,v)
                else: s.n(i,b,p,d*leg,v*(1.06 if b%s.bb==0 else .97))
            b+=d
        return b
    def each(s,chs,f,start=0):
        for k,c in enumerate(chs): f(start+k,c)
    def drums(s,bar,n,pat,v=1):
        for k in range(n):
            for p,hits in pat.items():
                for h in hits:
                    b,vv=h if isinstance(h,tuple) else (h,70);s.n('dr',(bar+k)*s.bb+b,p,.2,vv*v)
    def midi(s,f):
        T=480;E=sorted(((int(t*T),o,m) for t,o,m in s.ev),key=lambda e:(e[0],e[1]));o=bytearray();us=int(6e7/s.bpm);o+=b'\0\xff\x51\x03'+us.to_bytes(3,'big');l=0
        for t,_,m in E:
            d=t-l;l=t;b=[d&127];d>>=7
            while d: b.insert(0,d&127|128);d>>=7
            o+=bytes(b)+bytes(m)
        o+=b'\0\xff\x2f\0';open(f,'wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,T)+b'MTrk'+struct.pack('>I',len(o))+o)
SR=44100
def gong(f,d,v,big=0): # a struck bossed gong: a strong hum note, a slightly wide octave and a few clangy partials
    t=np.arange(int(SR*d))/SR;y=0
    for m,a,k in ([(1,1,.9),(1.006,.5,.9),(2.02,.45,1.6),(2.76,.22,3),(3.9,.12,5),(5.2,.07,8)] if not big else [(1,1,.45),(1.012,.7,.5),(1.52,.35,.9),(2.01,.4,1.1),(2.63,.2,1.8),(3.4,.1,3)]): y=y+a*np.sin(2*np.pi*f*m*t)*np.exp(-k*t*(1 if big else 1.6))
    return y*v*np.minimum(1,t/.004)
def render(name,S,lufs=-20,wet=''):
    m,w=f'{TMP}/{name}.mid',f'{TMP}/{name}.wav';S.midi(m)
    subprocess.run(['fluidsynth','-ni','-q','-g','.5','-r',str(SR),'-o','synth.reverb.room-size=.72','-o','synth.reverb.damp=.35','-o','synth.reverb.width=.9','-o','synth.reverb.level=.7','-F',w,SF,m],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    if S.gongs:
        h=wave.open(w);A=np.frombuffer(h.readframes(h.getnframes()),np.int16).reshape(-1,2).astype(float)/32768
        for b,f,d,v,p,big in S.gongs:
            y=gong(f,d,v,big);i=int(b*60/S.bpm*SR);
            if i+len(y)>len(A): A=np.vstack([A,np.zeros((i+len(y)-len(A),2))])
            for dl,k in((0,1),(.071,.16),(.127,.1),(.19,.07)): # a little room
                j=i+int(dl*SR);e=min(len(A),j+len(y));A[j:e,0]+=y[:e-j]*k*(1-p);A[j:e,1]+=y[:e-j]*k*p
        A=A/max(1,np.abs(A).max()*1.02);h=wave.open(w,'wb');h.setnchannels(2);h.setsampwidth(2);h.setframerate(SR);h.writeframes((A*32767).astype(np.int16).tobytes());h.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-af',f'silenceremove=start_periods=1:start_threshold=-60dB,highpass=f=35,{wet}loudnorm=I={lufs}:TP=-2:LRA=9,areverse,silenceremove=start_periods=1:start_threshold=-52dB,afade=d=1.2,areverse','-ar',str(SR),'-c:a','libmp3lame','-b:a','112k','-map_metadata','-1',f'{OUT}/{name}.mp3'],check=True)
    os.remove(m);os.remove(w)

# --- the tunes
def platform(): # front page: a slow, sleepy jazz waltz-free groove for waiting on a platform
    S=Song(76,seed=3);S.inst('ep',4,82,54,60);S.inst('bass',32,92,64,20);S.inst('vib',11,84,80,75);S.inst('str',49,44,64,90);S.inst('gtr',26,56,40,50);S.inst('dr',40,70,bank=1)
    A='FM9 Dm9 Gm9 C9 FM9 Am7 BbM9 Csus'.split();B='BbM9 Am7 Gm9 FM9 BbM9 Am7 Gm9 C9'.split();P=A+B+A
    def comp(k,c):
        b=k*4;v=voice(c,53)
        for t,d,q in((0,1.6,50),(1.5,.4,34),(2.5,1.3,44)):
            for i,p in enumerate(v): S.n('ep',b+t+i*.018,p,d,q)
        r,q=chord(c);r=36+(r-4)%12+4;S.n('bass',b,r,1.4,76);S.n('bass',b+1.5,r+7 if r<43 else r-5,.45,54);S.n('bass',b+2,r,1.2,66);S.n('bass',b+3.5,r+(2 if k%2 else -1),.4,50)
        if 8<=k<16 or k>=20:
            for p in voice(c,60)[:3]: S.n('str',b,p,3.9,44)
        if k>=8:
            for i,t in enumerate((1,3)): S.n('gtr',b+t+.5,voice(c,60)[i+1],.5,46)
    S.each(P,comp);sw=.62
    S.drums(2,21,{51:[(0,42),(1,50),(1+sw,30),(2,42),(3,50),(3+sw,30)],38:[(1,30),(3,34)],36:[(0,44),(2.5,30)]})
    T='r/1 C5/.62 D5/.38 F5/1.5 A5/.5|G5/2.5 r/.5 F5/.62 E5/.38|D5/1 Bb4/1 D5/.62 F5/.38 A5/1|G5/3 r/1|r/1 A5/.62 G5/.38 F5/1 C5/1|E5/1.5 D5/.5 C5/2|D5/.62 F5/.38 A5/1 C6/1 A5/1|G5/2 F5/2'
    S.tune('vib',2-2+0,'r/8',0);S.tune('vib',0,T,70);S.tune('vib',8,'D5/.62 F5/.38 A5/1 G5/2|E5/.62 G5/.38 C6/1 A5/2|Bb5/1 A5/.62 G5/.38 F5/1 D5/1|C5/3 r/1|D5/.62 F5/.38 A5/1 C6/2|B5/0.01 A5/1.99 G5/1 E5/1|F5/1 G5/1 A5/1 Bb5/1|C6/3 r/1'.replace('B5/0.01 A5/1.99','A5/2'),74);S.tune('vib',16,T,68)
    for p in voice('FM9',53)+[29]: S.n('ep',96,p,6,48)
    return S
def selat(): # the strait by day: accordion, violin, gambus and rebana, in the manner of an inang
    S=Song(104,seed=5);S.inst('acc',21,66,70,50);S.inst('vln',40,58,46,70);S.inst('gam',24,96,84,45);S.inst('bass',32,88,60,20);S.inst('dr',0,84,bank=1);S.inst('pad',48,34,64,90)
    A='Dm Dm Gm A7 Dm Bb Gm A7'.split();B='F C Bb F Gm Dm A7 Dm'.split();P=A[:4]+A+B+A+B+A[:4]
    def comp(k,c):
        b=k*4;v=voice(c,57);r,_=chord(c);r=36+(r-2)%12+2
        S.n('bass',b,r,.9,80);S.n('bass',b+1.5,r+7,.4,58);S.n('bass',b+2,r,.9,72);S.n('bass',b+3,r+7,.8,62)
        for i,t in enumerate((0,.5,1,1.5,2,2.5,3,3.5)): S.n('gam',b+t,(v+[v[0]+12])[(0,2,1,3,2,1,3,2)[i]],.45,64 if i%2==0 else 50)
        if k>=4:
            for p in v[:3]: S.n('pad',b,p,3.9,40)
    S.each(P,comp);S.drums(2,len(P)-3,{64:[(0,82),(2,64),(2.5,56)],63:[(1,62),(3,70),(3.5,52)],62:[(.5,34),(1.5,40)],54:[(1,30),(3,34)]})
    T='D5/1 F5/.5 E5/.5 D5/1 A4/1|~D5/1.5 E5/.5 F5/2|G5/1 Bb5/.5 A5/.5 G5/1 F5/1|~E5/3 r/1|F5/1 A5/.5 G5/.5 F5/1 D5/1|D5/.5 F5/.5 Bb5/1 A5/2|G5/.5 A5/.5 G5/.5 F5/.5 E5/1 F5/1|~E5/1 C#5/1 A4/2'
    U='A5/1.5 G5/.5 F5/1 C5/1|E5/1 G5/1 C6/2|~Bb5/1 A5/.5 G5/.5 F5/1 D5/1|~F5/3 r/1|G5/1 A5/.5 Bb5/.5 A5/1 G5/1|F5/1 E5/.5 F5/.5 A5/2|G5/.5 F5/.5 E5/1 C#5/1 E5/1|~D5/3 r/1'
    S.tune('acc',4,T,76);S.tune('vln',12,U,72,.98);S.tune('acc',20,T,74);S.tune('vln',20,'F4/4|A4/4|Bb4/4|C#5/4|A4/4|Bb4/4|D5/4|C#5/4',44,1);S.tune('acc',28,U,74);S.tune('vln',28,U,46,.98,-12);S.tune('gam',36,'D5/1 F5/.5 E5/.5 D5/2|r/4|r/4|A4/1 C#5/1 E5/2',70)
    for p in(38,57,62,65): S.n('gam',160,p,4,60)
    return S
def night(): # the northern sleeper, and stations after dark
    S=Song(58,seed=7);S.inst('pno',0,84,60,80);S.inst('pad',89,46,64,90);S.inst('vc',42,54,50,85);S.inst('cel',8,46,86,95)
    P='DM9 Bm9 GM9 Asus DM9 F#m7 GM9 A9'.split();P=P+'GM9 A6 F#m7 Bm9 GM9 Em9 Asus A9'.split()+P[:2]
    def comp(k,c):
        b=k*4;v=voice(c,55);r,_=chord(c);r=38+(r-2)%12
        for i,t in enumerate((0,.5,1,1.5,2,2.5,3)): S.n('pno',b+t,([r,r+7]+v+[v[1]+12])[(0,1,2,3,5,4,3)[i]],2.2,50-4*(i>0))
        for p in v[:3]: S.n('pad',b,p,4.1,48)
        if k%2: S.n('cel',b+2.5,v[-1]+24,1,34);S.n('cel',b+3,v[1]+24,1,30)
    S.each(P,comp)
    S.tune('pno',1,'r/2 F#5/1 A5/1|B5/3 A5/1|E5/4|F#5/2 E5/1 D5/1|C#5/3 A4/1|D5/2 B4/1 D5/1|E5/4',56);S.tune('vc',8,'B3/3 D4/1|E4/4|C#4/3 A3/1|D4/4|B3/2 D4/2|G4/3 F#4/1|E4/4|C#4/3 r/1',62,1);S.tune('pno',12,'r/2 D5/1 F#5/1|G5/3 F#5/1|E5/4|r/4|F#5/3 E5/1|D5/4',50)
    for p in(26,50,57,62,66): S.n('pno',72,p,7,46)
    return S
def melaka(): # the old town and the tram: kroncong, the plucked music with Portuguese roots
    S=Song(92,seed=11);S.inst('cak',25,60,30,40);S.inst('cuk',24,74,98,40);S.inst('vc',45,96,56,30);S.inst('fl',73,72,72,70);S.inst('vln',40,48,44,75);S.inst('gtr',24,72,64,45)
    A='C C G7 G7 G7 G7 C C'.split();B='F F C C D7 G7 C G7'.split();P=A[:2]+['G7','C']+A+B+A+B[:7]+['C']
    def comp(k,c):
        b=k*4;v=voice(c,67);r,_=chord(c);r=36+r%12
        for t in np.arange(0,4,.5):
            for p in v[:3]: S.n('cuk' if t%1==0 else 'cak',b+t,p if t%1==0 else p+0,.18,48 if t%1 else 56)
        for t,p in((0,r),(.75,r+7),(1.5,r+12),(2,r+7),(2.75,r+4 if '7' not in c else r+10),(3.5,r+7)): S.n('vc',b+t,p,.4,84 if t==0 else 60)
        w=voice(c,52)
        for i,t in enumerate(np.arange(0,4,.25)): 
            if i%4!=0 or k%2: S.n('gtr',b+t,(w+[w[0]+12])[(0,1,2,3,2,1,2,3)[i%8]%len(w+[0])],.25,38)
    S.each(P,comp)
    T='G5/1.5 E5/.5 C5/1 E5/1|~G5/2.5 A5/.5 G5/1|F5/1.5 D5/.5 B4/1 D5/1|~F5/3 r/1|F5/1 E5/.5 D5/.5 G5/1 F5/1|~E5/.5 D5/.5 B4/1 D5/2|C5/.5 E5/.5 G5/1 A5/.5 G5/.5 E5/1|~C5/3 r/1'
    U='A5/1.5 G5/.5 F5/1 A5/1|~C6/2.5 B5/.5 A5/1|G5/1.5 F5/.5 E5/1 G5/1|~E5/3 r/1|F#5/1 A5/1 C6/1 A5/1|~B5/1 A5/.5 G5/.5 F5/1 D5/1|E5/.5 G5/.5 C6/1 B5/.5 A5/.5 G5/1|~F5/1 E5/.5 D5/.5 B4/2'
    S.tune('fl',4,T,74);S.tune('vln',12,U,76,.99);S.tune('fl',20,T,72);S.tune('vln',20,'E4/4|G4/4|F4/4|D4/4|B4/4|F4/4|E4/4|G4/4',52,1);S.tune('fl',28,U.rsplit('|',1)[0]+'|~C5/3 r/1',74)
    for p in(48,64,67,72): S.n('gtr',144,p,4,54)
    return S
def ipoh(): # a kopitiam morning with the radio on: light swing
    S=Song(118,seed=13);S.inst('cl',71,70,74,60);S.inst('gtr',26,82,44,40);S.inst('bass',32,96,64,20);S.inst('dr',40,74,bank=1);S.inst('tp',59,54,90,65);S.inst('pno',0,50,34,55)
    A='Bb6 G7 Cm7 F7 Dm7 G7 Cm7 F7'.split();B='EbM7 Ebm6 Dm7 G7 Cm7 F7 Bb6 F7'.split();P=A[:4]+A+B+A+B;L=len(P);s=.66
    def comp(k,c):
        b=k*4;v=voice(c,55);r,q=chord(c);r=36+(r-3)%12+3;nx=36+(chord(P[(k+1)%L])[0]-3)%12+3
        for t,p in enumerate((r,r+q[1],r+q[2],nx+(1 if nx<r+q[2] else -1))): S.n('bass',b+t,p,.85,78)
        for t in range(4):
            for p in v: S.n('gtr',b+t,p,.3,50 if t%2 else 40)
        if k>=4 and k%2:
            for p in voice(c,60)[1:]: S.n('pno',b+1+s,p,.25,50);S.n('pno',b+3,p,.3,44)
    S.each(P,comp);S.drums(0,L,{51:[(0,48),(1,54),(1+s,34),(2,48),(3,54),(3+s,34)],38:[(1,26),(3,30)],44:[(1,40),(3,40)]})
    T=f'r/1 D5/{s} F5/.34 Bb5/1 G5/1|F5/1.5 r/.5 D5/{s} B4/.34 G4/1|Eb5/1 G5/1 F5/{s} Eb5/.34 D5/1|C5/2.5 r/1.5|r/1 A5/{s} G5/.34 F5/1 D5/1|F5/1 D5/{s} F5/.34 G5/2|Eb5/{s} F5/.34 G5/1 Bb5/{s} A5/.34 G5/1|F5/2 r/2'
    U=f'G5/1 Bb5/1 D6/1.5 r/.5|C6/1 Bb5/{s} Gb5/.34 Eb5/2|F5/1 A5/1 C6/{s} A5/.34 F5/1|B4/1 D5/1 F5/2|Eb5/{s} D5/.34 Eb5/1 G5/1 Bb5/1|A5/1 F5/{s} Eb5/.34 C5/2|D5/{s} F5/.34 Bb5/3|r/4'
    S.tune('cl',4,T,76);S.tune('tp',12,U,70);S.tune('cl',20,T,76);S.tune('cl',28,U,72);S.tune('tp',28,U,40,.9,-3 if 0 else 0)
    for p in(34,58,62,65,67): S.n('gtr',L*4,p,3,56)
    return S
def sarawak(): # Kuching to Miri: a plucked line over a drone, the way a sape sits
    S=Song(88,seed=17);S.inst('sape',24,104,58,60);S.inst('sape2',105,38,72,60);S.inst('low',25,66,40,50);S.inst('pad',89,40,64,95);S.inst('fl',75,50,92,95);S.inst('dr',0,64,bank=1);S.inst('tk',116,50,60,70)
    A=['D4/.5 A4/.5 B4/.5 A4/.5 F#4/.5 E4/.5 D4/1','D4/.5 F#4/.5 A4/.5 B4/.5 ~D5/1 B4/.5 A4/.5','B4/.5 A4/.5 F#4/.5 A4/.5 E4/.5 F#4/.5 D4/1','E4/.5 F#4/.5 A4/1 ~B4/1 A4/1']
    B=['D5/.5 E5/.5 F#5/1 E5/.5 D5/.5 B4/1','A4/.5 B4/.5 D5/.5 B4/.5 A4/.5 F#4/.5 E4/1','F#5/.5 E5/.5 D5/.5 E5/.5 ~D5/1 B4/.5 A4/.5','B4/.5 A4/.5 F#4/.5 E4/.5 D4/2']
    F=A[:2]+A+A+B+B+A+B+A
    for k,t in enumerate(F):
        q=2 if k>=0 else 0;S.tune('sape',k,t,82,1.5);S.tune('sape2',k,t,46,.6)
        for x,p in((0,38),(1,45),(1.5,50),(2,38),(3,45),(3.5,50)): S.n('low',k*4+x,p,1.6,60 if x==0 else 44)
        c=(['D5','Bm7','GM7','A6'][(k//2)%4] if k>=10 else 'D5')
        for p in voice(c,50): S.n('pad',k*4,p,4.1,44)
    S.drums(6,len(F)-8,{70:[(x/2,26 if x%2 else 38) for x in range(8)]})
    for k in range(6,len(F)-2): S.n('tk',k*4,41,1,58);S.n('tk',k*4+2.5,43,.6,40)
    S.tune('fl',10,'A5/3 B5/1|A5/4|F#5/3 E5/1|D5/4',56,1);S.tune('fl',22,'D6/2 B5/2|A5/4|B5/2 A5/2|F#5/4',52,1)
    for p in(38,50,57,62): S.n('sape',len(F)*4,p,5,66)
    return S
def sabah(): # Beaufort to Tanjung Aru: a row of small gongs over two big ones
    S=Song(100,seed=19);S.inst('mar',12,72,48,55);S.inst('pad',89,44,64,95);S.inst('fl',77,46,88,95);S.inst('dr',0,70,bank=1);S.inst('tk',116,62,60,60);S.inst('gtr',24,70,80,55)
    hz=lambda p:440*2**((p-69)/12);R=[62,64,67,69,71,74,76,79]
    a=[0,2,3,2,4,3,2,1];b=[4,5,4,3,2,3,1,2];c=[5,6,5,4,3,4,2,3];d=[3,2,1,2,0,1,2,0];F=[a,a,b,a,b,d,a,c,b,d,c,c,b,d,a,b,c,d,a,a,b,c,b,d,a,d];n=len(F)
    for k,pt in enumerate(F):
        for i,x in enumerate(pt): S.gongs.append((k*4+i*.5+S.R.uniform(-.01,.01),hz(R[x]),1.7,(.075 if i%2==0 else .052)*S.R.uniform(.85,1.1),.35+.05*x,0))
        S.gongs.append((k*4,hz(43 if k%4<2 else 38),4.5,.17,.45,1));S.gongs.append((k*4+2.5,hz(50),3,.07,.58,1))
        if k>=4:
            for i in range(8): S.n('mar',k*4+i*.5+.25,R[(pt[i]+2)%8]-12,.3,50)
        ch=['G6','Em7','Cadd9','Dsus'][(k//2)%4]
        for p in voice(ch,55): S.n('pad',k*4,p,4.1,44)
        if k>=6:
            for i,x in enumerate((0,1.5,2,3.5)): S.n('gtr',k*4+x,voice(ch,55)[i%3],.6,56)
    S.drums(3,n-4,{64:[(0,66),(1.5,50),(3,56)],63:[(1,48),(2.5,52),(3.5,44)],70:[(x/2+.0,28) for x in range(8)]})
    for k in range(3,n-1): S.n('tk',k*4,43,1,60)
    S.tune('fl',8,'B5/3 A5/1|G5/4|E5/2 G5/2|A5/4',56,1);S.tune('fl',16,'D6/3 B5/1|A5/2 G5/2|E5/3 G5/1|D5/4',54,1)
    return S
def elmina(): # a neighbourhood morning
    S=Song(108,seed=23);S.inst('uke',24,86,46,40);S.inst('mar',12,80,84,50);S.inst('wh',78,46,70,70);S.inst('bass',32,84,62,20);S.inst('gl',9,40,96,70);S.inst('dr',0,62,bank=1);S.inst('pno',0,44,36,60)
    A='A E F#m D A E D E'.split();B='D E C#m F#m Bm E A A'.split();P=A[:4]+A+B+A+B;L=len(P)
    def comp(k,c):
        b=k*4;v=voice(c,64);r,q=chord(c);r=33+(r-9)%12
        for t,vv in((0,58),(1,46),(1.5,40),(2.5,48),(3,42),(3.5,38)):
            for i,p in enumerate(v): S.n('uke',b+t+i*.012,p,.3,vv)
        S.n('bass',b,r,1,74);S.n('bass',b+2,r+7,.9,62);S.n('bass',b+3.5,r+q[1],.4,50)
        if k>=12:
            for p in v: S.n('pno',b,p,3.6,44)
    S.each(P,comp);S.drums(4,L-4,{36:[(0,56),(2,44)],39:[(1,26),(3,30)],70:[(x/2,22+8*(x%2)) for x in range(8)]})
    T='C#5/.5 E5/.5 A5/1 G#5/.5 F#5/.5 E5/1|B4/.5 E5/.5 G#5/1 F#5/.5 E5/.5 B4/1|C#5/.5 F#5/.5 A5/1 G#5/.5 A5/.5 F#5/1|~E5/1 D5/.5 E5/.5 F#5/2|E5/.5 A5/.5 C#6/1 B5/.5 A5/.5 E5/1|G#5/1 F#5/.5 E5/.5 B4/2|D5/.5 F#5/.5 A5/1 F#5/1 D5/1|E5/3 r/1'
    U='F#5/1 A5/1 D6/1 A5/1|G#5/1 B5/1 E6/2|E6/.5 D6/.5 C#6/1 G#5/2|A5/1 G#5/.5 F#5/.5 C#5/2|D5/1 F#5/1 B5/1 D6/1|C#6/.5 B5/.5 G#5/1 E5/2|A5/1 C#6/.5 B5/.5 A5/2|r/4'
    S.tune('mar',4,T,80);S.tune('wh',12,U,64,.98);S.tune('mar',20,T,78);S.tune('gl',20,T,36,.8,12);S.tune('wh',28,U,64,.98);S.tune('mar',28,'A4/2 F#5/2|B4/2 G#5/2|G#4/2 E5/2|A4/2 C#5/2|B4/2 F#5/2|G#4/2 D5/2|C#5/1 E5/1 A5/2|r/4',52)
    for p in(45,57,64,69,73): S.n('uke',L*4,p,3,58)
    return S
def putrajaya(): # lake, bridge, a little future
    S=Song(112,seed=29);S.inst('kal',108,84,46,70);S.inst('pad',89,60,64,95);S.inst('bass',38,64,64,20);S.inst('vib',11,76,80,85);S.inst('str',50,40,64,90);S.inst('dr',25,60,bank=1);S.inst('ep',5,50,40,70)
    P=('EM9 EM9 C#m9 C#m9 AM9 AM9 Bsus B6 '*5).split()[:36];L=len(P)
    def comp(k,c):
        b=k*4;v=voice(c,64);r,_=chord(c);r=33+(r-9)%12;w=v+[v[0]+12,v[1]+12]
        for i in range(8): S.n('kal',b+i*.5,w[(0,2,4,3,1,3,5,2)[i]],.6,(60 if i%4==0 else 46)*(.85 if k<4 else 1))
        for p in voice(c,52): S.n('pad',b,p,4.1,48)
        if k>=4:
            for t in(0,.75,1.5,2.5,3.25): S.n('bass',b+t,r,.4,66 if t==0 else 52)
        if 16<=k<32:
            for p in v[:3]: S.n('str',b,p,4,44)
            for p in v: S.n('ep',b+1.5,p,.3,44);S.n('ep',b+3,p,.5,40)
    S.each(P,comp);S.drums(8,L-10,{36:[(0,62),(1,50),(2,60),(3,50)],42:[(x+.5,34) for x in range(4)],39:[(1,26),(3,28)]})
    T='G#5/1.5 F#5/.5 E5/1 B4/1|D#5/4|E5/1.5 G#5/.5 B5/1 G#5/1|F#5/3 E5/1|C#5/1.5 E5/.5 G#5/1 B5/1|A5/2 G#5/1 E5/1|F#5/4|r/4';U='B5/2 G#5/2|F#5/1 G#5/1 B5/2|C#6/2 B5/1 G#5/1|E5/4|E5/1 G#5/1 C#6/2|B5/3 A5/1|F#5/2 B5/2|r/4'
    S.tune('vib',8,T,72,1.1);S.tune('vib',16,U,74,1.1);S.tune('vib',24,T,70,1.1)
    for p in voice('EM9',52)+[28]: S.n('pad',L*4,p,4,46);S.n('kal',L*4,p+12,2,46)
    return S
def klang(): # Klang Valley after work
    S=Song(90,seed=31);S.inst('ep',4,84,52,55);S.inst('bass',33,94,64,15);S.inst('gt',28,52,96,35);S.inst('vib',11,70,78,70);S.inst('sax',66,52,60,70);S.inst('dr',0,78,bank=1);S.inst('pad',89,38,64,90)
    A='FM9 E7 Am9 C9'.split()*2;B='Dm9 Em7 FM9 G6 Dm9 E7 Am9 Am9'.split();P=A[:4]+A+B+A+A[:4];L=len(P);s=.58
    def comp(k,c):
        b=k*4;v=voice(c,55);r,q=chord(c);r=33+(r-9)%12
        for t,d,x in((0,.9,58),(1.5+.06,.35,42),(2.5+.06,1.2,50)):
            for i,p in enumerate(v): S.n('ep',b+t+i*.012,p,d,x)
        for t,p,x in((0,r,84),(.75,r,56),(1.5,r+12,64),(2.5,r+7,62),(3,r,70),(3.5,r+10 if r<40 else r-2,54)): S.n('bass',b+t,p,.4,x)
        for p in v[:3]: S.n('pad',b,p,4,42)
        if k>=4:
            for t in(.5,1.25,2.75,3.5): S.n('gt',b+t,v[-1]+12,.12,54)
    S.each(P,comp);S.drums(2,L-3,{36:[(0,78),(1.75,48),(2.5,66)],37:[(1,60),(3,64)],42:[(x+o,44 if o==0 else 30) for x in range(4) for o in(0,s)],46:[(3.58,26)]})
    T=f'r/.5 C5/.5 E5/.5 G5/.5 A5/1.5 G5/.5|G#5/1 E5/1 D5/.5 B4/1.5|C5/.5 D5/.5 E5/1 A5/.5 G5/.5 E5/1|D5/2 r/2|r/.5 A5/.5 C6/.5 A5/.5 G5/1 E5/1|G#5/.5 B5/.5 E5/1 D5/2|E5/1 C5/.5 A4/.5 B4/.5 C5/.5 E5/1|D5/3 r/1'
    U='F4/1.5 A4/.5 C5/1 E5/1|D5/1 B4/1 G4/2|A4/1 C5/.5 E5/.5 G5/2|~B4/3 r/1|F4/1 A4/1 D5/1 F5/1|E5/1 D5/.5 C5/.5 B4/2|A4/4|r/4'
    S.tune('vib',4,T,72);S.tune('sax',12,U,72,.98);S.tune('vib',20,T,70)
    for p in voice('Am9',55)+[33]: S.n('ep',L*4,p,5,54)
    return S
ALL={'platform':(platform,-20),'selat':(selat,-20),'night':(night,-22),'melaka':(melaka,-20),'ipoh':(ipoh,-20),'sarawak':(sarawak,-20),'sabah':(sabah,-20),'elmina':(elmina,-20),'putrajaya':(putrajaya,-20),'klang':(klang,-20)}
if __name__=='__main__':
    for n in sys.argv[1:] or ALL: render(n,ALL[n][0](),ALL[n][1]);print(n,flush=True)
