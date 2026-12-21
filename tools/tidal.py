"""Make sea-joined river mouths tidal (sea level), which the engine needs for estuaries.
Usage: python3 tidal.py <engine-height.png> <engine-kinds.png> [engine-salt.png]   (edits the height file in place)
With a salt map: channels at least half salty and joined to the sea. Without: river cells 3 m or lower joined to the sea."""
import sys,numpy as np
from PIL import Image
from collections import deque
hp,kp=sys.argv[1:3]; sp=sys.argv[3] if len(sys.argv)>3 else None
a=np.asarray(Image.open(hp)).copy(); H=a[:,:,0].astype(int)*256+a[:,:,1]-1000
K=np.asarray(Image.open(kp))[:,:,0]; D,W=K.shape
if sp: ok=(K==1)&(np.asarray(Image.open(sp))[:,:,0]>=128); rule='salt map >= half'
else: ok=(K==1)&(H<=3); rule='low river (<=3 m)'
seen=np.zeros_like(ok); q=deque()
for y,x in zip(*np.where(ok)):
    if (K[max(0,y-1):y+2,max(0,x-1):x+2]==0).any(): seen[y,x]=1; q.append((y,x))
while q:
    y,x=q.popleft()
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            yy,xx=y+dy,x+dx
            if 0<=yy<D and 0<=xx<W and ok[yy,xx] and not seen[yy,xx]: seen[yy,xx]=1; q.append((yy,xx))
H2=np.where(seen,0,H); raw=H2+1000
a[:,:,0]=raw//256; a[:,:,1]=raw%256; a[:,:,2]=np.where(seen,77,a[:,:,2])  # 0.3 m
Image.fromarray(a).save(hp)
print(rule,'-> tidal river cells',int(seen.sum()),'of',int(ok.sum()),'candidates')
