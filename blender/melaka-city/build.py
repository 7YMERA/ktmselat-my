"""Make the ground, heights, buildings and route of Tram Melaka's city scene.
Needs roads.json, water.json, bld.json and bld2.json from Overpass (OpenStreetMap, ODbL). get.py is in ../valley."""
import json,struct,math,random,os,numpy as np,cv2
from get import *
from route import sp,near,d
O='/home/user/ktmselat-my/melaka/city/';LA1,LO0,LA0,LO1=2.297,102.228,2.183,102.314
KX=111.32*math.cos(math.radians(2.24));KY=110.57;W=(LO1-LO0)*KX;D=(LA1-LA0)*KY;w=lambda la,lo:((lo-LO0)*KX,(LA1-la)*KY)
rd=lambda f:json.loads(open(f,'rb').read().decode('utf8','ignore'))['elements']
g=mosaic('s',15,LA1,LO0,LA0,LO1);print(g.size);hh=2048;g.resize((round(hh*W/D),hh),Image.LANCZOS).save(O+'ground.webp',quality=78);g.resize((round(1024*W/D),1024),Image.LANCZOS).save(O+'ground-1k.webp',quality=74)
DT=(2.226,102.236,2.186,102.268);q=mosaic('s',17,*DT);q.resize((1638,2048),Image.LANCZOS).save(O+'close.webp',quality=72)
h=np.asarray(mosaic('h',13,LA1,LO0,LA0,LO1)).astype(float);h=h[...,0]*256+h[...,1]+h[...,2]/256-32768;h=np.clip(cv2.GaussianBlur(h,(0,0),2.2),0,None);h=cv2.resize(h,(256,round(256*D/W)),interpolation=cv2.INTER_AREA);mx=float(h.max());print('high',mx);Image.fromarray(np.uint8(np.round(np.sqrt(h/mx)*255))).save(O+'height.png',optimize=True)
# route: real roads between the stops, except the first leg, which has its own track past the botanical garden
S=[('ayer-keroh','Ayer Keroh',(2.2850,102.2970)),('zoo-melaka','Zoo Melaka',(2.2763,102.2985)),('bukit-beruang','Bukit Beruang',(2.2475,102.2788)),('al-azim','Al-Azim',(2.2160,102.2620)),('melaka-sentral','Melaka Sentral',(2.2212,102.2512)),('kampung-morten','Kampung Morten',(2.2035,102.2478)),('old-town','Old Town',(2.1985,102.2477))]
N=[near(s[2]) for s in S];path=[];km=[0]
for i,(a,b) in enumerate(zip(N,N[1:])):
    p=sp(a,b) if i else [a,(2.2832,102.2995),(2.2800,102.2998),b]
    km.append(km[-1]+sum(d(x,y) for x,y in zip(p,p[1:])));print(S[i][0],S[i+1][0],round(km[-1]-km[-2],2),'straight',round(d(a,b),2));path+=p[(1 if path else 0):]
st=[dict(id=s[0],n=s[1],x=round(w(*n)[0],3),z=round(w(*n)[1],3),km=round(k,1)) for s,n,k in zip(S,N,km)]
# buildings: one short record each, positions in units of 0.5 m
P=np.array([w(*p) for p in path]);B=[]
for f in('bld.json','bld2.json'):
    for e in rd(f):
        G=e.get('geometry')
        if not G or len(G)<4: continue
        p=[w(q['lat'],q['lon']) for q in G[:-1]];c=np.array(p,np.float32);ar=cv2.contourArea(c)*1e6
        if ar<45: continue
        c=cv2.approxPolyDP((c*2000).round().astype(np.int32),3,True)[:,0]
        if len(c)<3 or len(c)>60 or c.min()<0 or c.max()>65535: continue
        m=(c/2000).mean(0)
        if np.hypot(*(P-m).T).min()>2.6 : continue
        t=e['tags'];lv=t.get('building:levels','');lv=float(lv) if lv.replace('.','').isdigit() else 0
        ht=float(t['height']) if t.get('height','').replace('.','').isdigit() else lv*3.4 if lv else 6.5 if ar<260 else 8 if ar<1500 else 11
        B.append((ar,min(250,max(4,ht)),c))
random.seed(4);b=bytearray(struct.pack('<H',len(B)))
for ar,ht,c in B: b+=struct.pack('<BBB',len(c),int(ht),random.randrange(256)); b+=c.astype('<u2').tobytes()
open(O+'buildings.bin','wb').write(b);print(len(B),'buildings',len(b)//1024,'KB')
def simp(p,e=.004): return cv2.approxPolyDP(np.array(p,np.float32),e,False)[:,0]
river=[]
for e in rd('water.json'):
    for G in ([(e['geometry'],e['tags'])] if 'geometry' in e else []):
        if G[1].get('waterway') in('river','canal'):
            p=[w(q['lat'],q['lon']) for q in G[0]];p=[q for q in p if 0<q[0]<W and 0<q[1]<D]
            if len(p)>2: river.append([round(float(v),3) for v in simp(p).ravel()])
r=[round(float(v),3) for v in simp(P,.003).ravel()]
open(O+'data.js','w').write('// Melaka in kilometres from its north-west corner. Route and buildings from OpenStreetMap (ODbL), ground from Esri World Imagery, heights from Terrain Tiles (SRTM)\nwindow.CITY='+json.dumps(dict(w=round(W,3),d=round(D,3),h=mx,close=[round(v,3) for v in(*w(DT[0],DT[1]),*w(DT[2],DT[3]))],rail=r,river=river,S=st),separators=(',',':'))+';\n');print(round(km[-1],1),'km',len(r)//2,len(river),[ (s['id'],s['km']) for s in st])
