import math,sys,os,concurrent.futures as F,urllib.request,io
from PIL import Image
def xy(la,lo,z): n=256*2**z;return (lo+180)/360*n,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
def ll(x,y,z): n=256*2**z;return math.degrees(math.atan(math.sinh(math.pi*(1-2*y/n)))),x/n*360-180
def one(u,f):
    if not os.path.exists(f):
        for k in range(4):
            try: b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read();open(f,'wb').write(b);break
            except Exception as e: err=e
        else: print('miss',u,err)
    return Image.open(f).convert('RGB')
def mosaic(kind,z,la1,lo0,la0,lo1):
    x0,y0=xy(la1,lo0,z);x1,y1=xy(la0,lo1,z);X=range(int(x0//256),int(x1//256)+1);Y=range(int(y0//256),int(y1//256)+1);g=Image.new('RGB',(len(X)*256,len(Y)*256))
    U={'s':lambda x,y:f'https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}','h':lambda x,y:f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'}[kind];d=os.path.dirname(os.path.abspath(__file__))+'/t/'
    J=[(x,y) for x in X for y in Y]
    with F.ThreadPoolExecutor(8) as P:
        for (x,y),im in zip(J,P.map(lambda q:one(U(*q),f'{d}{kind}{z}-{q[0]}-{q[1]}'),J)): g.paste(im,((x-X[0])*256,(y-Y[0])*256))
    return g.crop((round(x0-X[0]*256),round(y0-Y[0]*256),round(x1-X[0]*256),round(y1-Y[0]*256)))
