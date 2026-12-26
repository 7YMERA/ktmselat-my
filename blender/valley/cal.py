import cv2,numpy as np,json
from get import *
z=11;A=(4.85,100.4,3.95,101.3);m=cv2.cvtColor(np.array(mosaic('s',z,*A)),cv2.COLOR_RGB2GRAY);k=cv2.cvtColor(cv2.resize(cv2.imread('/home/user/ktmselat-my/ipoh/map.jpg'),(1200,982),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
o=cv2.SIFT_create(8000);a,da=o.detectAndCompute(k,None);b,db=o.detectAndCompute(m,None);M=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.75*q.distance];H,I=cv2.estimateAffinePartial2D(np.float32([a[p.queryIdx].pt for p in M]),np.float32([b[p.trainIdx].pt for p in M]),ransacReprojThreshold=1.5)
print(len(M),int(I.sum()),H.round(4).tolist());X0,Y0=xy(A[0],A[1],z);X0=round(X0);Y0=round(Y0)
for n,x,y in(('Ipoh',82.349,11.547),('Seri Iskandar',67.425,55.757),('UTP',66.94,51.485),('Tronoh',70.152,44.241),('corner0',0,0),('corner1',100,100)):
    # data.js x is % of width, y is % of height
    p=H@np.array([x*12,y*9.82,1]);print(n,[round(v,4) for v in ll(p[0]+X0,p[1]+Y0,z)])
json.dump({'H':H.tolist(),'X0':X0,'Y0':Y0,'z':z},open('cal.json','w'))
