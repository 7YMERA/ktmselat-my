import json,math,heapq
from PIL import Image,ImageDraw
R=json.load(open('roads.json'))['elements']
KX=111.32*math.cos(math.radians(2.24));KY=110.57
G={};W={'trunk':.55,'primary':.6,'secondary':.75,'tertiary':.95,'residential':1.5,'unclassified':1.2}
def d(a,b): return math.hypot((a[0]-b[0])*KY,(a[1]-b[1])*KX)
for e in R:
    if e['type']!='way': continue
    w=W.get(e['tags']['highway'],1);P=[(round(g['lat'],7),round(g['lon'],7)) for g in e['geometry']]
    for a,b in zip(P,P[1:]):
        L=d(a,b);G.setdefault(a,[]).append((b,L*w));G.setdefault(b,[]).append((a,L*w))
def _():pass
def near(p): return min(G,key=lambda q:d(p,q))
def sp(a,b):
    D={a:0};pr={};h=[(0,a)]
    while h:
        c,u=heapq.heappop(h)
        if u==b: break
        if c>D[u]: continue
        for v,w in G[u]:
            if c+w<D.get(v,1e9): D[v]=c+w;pr[v]=u;heapq.heappush(h,(c+w,v))
    o=[b]
    while o[-1]!=a: o.append(pr[o[-1]])
    return o[::-1]
S=[('Ayer Keroh',2.2850,102.2970),('Zoo Melaka',2.2763,102.2985),('MITC',2.2705,102.2918),('Bukit Beruang',2.2440,102.2790),('Al-Azim',2.2160,102.2620),('Kampung Morten',2.2045,102.2520),('Old Town',2.1965,102.2490)]
if __name__=='__main__':
    full=[];N=[near(s[1:]) for s in S]
    for (s,a),(t,b) in zip(zip(S,N),list(zip(S,N))[1:]):
        p=sp(a,b);L=sum(d(x,y) for x,y in zip(p,p[1:]));print(s[0],'->',t[0],round(L,2),'km  straight',round(d(a,b),2));full+=p
    print('total',round(sum(d(x,y) for x,y in zip(full,full[1:])),2))
    la1,la0,lo0,lo1=2.293,2.183,102.232,102.312;sc=9000;im=Image.new('RGB',(int((lo1-lo0)*sc),int((la1-la0)*sc)),'#eee8da');dr=ImageDraw.Draw(im);f=lambda p:((p[1]-lo0)*sc,(la1-p[0])*sc)
    for fn,c in(('water.json','#4aa3c0'),):
        for e in json.loads(open(fn,'rb').read().decode('utf8','ignore'))['elements']:
            for g in ([e['geometry']] if 'geometry' in e else [m['geometry'] for m in e.get('members',[]) if 'geometry' in m]): dr.line([f((q['lat'],q['lon'])) for q in g],fill=c,width=2)
    for fn in('bld.json','bld2.json'):
        E=json.loads(open(fn,'rb').read().decode('utf8','ignore'))['elements'];print(fn,len(E))
        for e in E:
            g=e.get('geometry')
            if g and len(g)>2: dr.polygon([f((q['lat'],q['lon'])) for q in g],fill='#c9785a')
    import collections;print(collections.Counter(e['tags'].get('name') for e in R if e['tags']['highway'] in('trunk','primary')).most_common(16))
    for e in R:
        if e['tags']['highway'] in('trunk','primary','secondary'): dr.line([f((q['lat'],q['lon'])) for q in e['geometry']],fill='#b7b0a0',width=2)
    dr.line([f(p) for p in full],fill='#d0006f',width=4)
    for s,n in zip(S,N): x,y=f(n);dr.ellipse((x-6,y-6,x+6,y+6),fill='#003');dr.text((x+9,y-5),s[0],fill='#000')
    im.save('route.png');print(im.size)
