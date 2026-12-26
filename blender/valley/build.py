import json,re,numpy as np,cv2,subprocess
from get import *
O='/home/user/ktmselat-my/ipoh/valley/';LA1,LO0,LA0,LO1=4.70,100.58,4.12,101.36
c=json.load(open('cal.json'));H=np.array(c['H']);geo=lambda x,y:ll(*(H@np.array([x,y,1])+[c['X0'],c['Y0']]),c['z'])
base=mosaic('s',12,LA1,LO0,LA0,LO1);w=2048;base=base.resize((w,round(w*base.height/base.width)),Image.LANCZOS);base.save(O+'ground.webp',quality=80);base.resize((1024,round(1024*base.height/base.width)),Image.LANCZOS).save(O+'ground-1k.webp',quality=78)
D=(4.635,100.915,4.315,101.125);d=mosaic('s',14,*D);d=d.resize((1536,round(1536*d.height/d.width)),Image.LANCZOS);d.save(O+'close.webp',quality=76);print(base.size,d.size)
h=np.asarray(mosaic('h',11,LA1,LO0,LA0,LO1)).astype(float);h=h[...,0]*256+h[...,1]+h[...,2]/256-32768;print(h.shape,h.min(),h.max())
h=np.clip(cv2.GaussianBlur(h,(0,0),.8),0,None);h=cv2.resize(h,(640,round(640*h.shape[0]/h.shape[1])),interpolation=cv2.INTER_AREA);mx=float(h.max());Image.fromarray(np.uint8(np.round(np.sqrt(h/mx)*255))).save(O+'height.png',optimize=True)
KX=110.9*np.cos(np.radians(4.41));KY=110.6
def wh(la,lo): x=(lo-LO0)*KX;z=(LA1-la)*KY;return x,z
def ht(x,z):
    X=np.clip(x/((LO1-LO0)*KX)*(h.shape[1]-1),0,h.shape[1]-1);Y=np.clip(z/((LA1-LA0)*KY)*(h.shape[0]-1),0,h.shape[0]-1);return float(h[int(round(Y)),int(round(X))])
def path(dd):
    n=[float(v) for v in re.findall(r'-?[\d.]+',dd)];P=[n[:2]];i=2
    while i<len(n):
        a=np.array(P[-1]);b,cc,e=[np.array(n[i+j:i+j+2]) for j in(0,2,4)]
        for t in np.linspace(0,1,9)[1:]: P.append(list((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*cc+t**3*e))
        i+=6
    R=[]
    for x,y in P:
        la,lo=geo(x,y)
        if LA0<la<LA1 and LO0<lo<LO1: X,Z=wh(la,lo);R+=[round(X,3),round(Z,3)]
    return R
K=json.loads(subprocess.check_output(['node','-e',"global.window={};require('/home/user/ktmselat-my/ipoh/data.js');console.log(JSON.stringify(window.IPOH))"]))
S=[]
for s in K['S']:
    la,lo=geo(s['x']*12,s['y']*9.82);X,Z=wh(la,lo);S.append([s['n'],round(X,2),round(Z,2)])
V=dict(w=round((LO1-LO0)*KX,2),d=round((LA1-LA0)*KY,2),h=mx,close=[round(v,2) for v in(*wh(D[0],D[1]),*wh(D[2],D[3]))],rail=path(K['rail']),bus=path(K['bus']),ktm=path(K['ktm']),sel=path(K['sel']),S=S)
open(O+'data.js','w').write("// The Kinta Valley in kilometres from its north-west corner. Made from Esri World Imagery and the Terrain Tiles height data (SRTM)\nwindow.VALLEY="+json.dumps(V,separators=(',',':'))+';\n');print(S,V['w'],V['d'],mx)
