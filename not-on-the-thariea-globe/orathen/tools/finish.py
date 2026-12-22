import numpy as np, cv2, ctypes, json, sys
from scipy import ndimage as nd
from warp import W,D,noise,CELL
from load import P
import os; L=ctypes.CDLL(os.path.abspath('flood.so'))
z=np.load('mid.npz'); K=z['K'].copy(); H=z['H'].astype(np.float32).copy()
E8=np.ones((3,3)); ext=(W*CELL,D*CELL); rep={}
# specks: tiny lakes/sea holes and 1-square islets
for c,lim in ((2,20),(0,12)):
    l,n=nd.label(K==c); sz=np.bincount(l.ravel()); sm=(sz<lim); sm[0]=False; m=sm[l]
    if m.any():
        _,(iy,ix)=nd.distance_transform_edt(m,return_indices=True); K=K[iy,ix]
l,n=nd.label(K!=0,structure=E8); sz=np.bincount(l.ravel()); sm=sz<4; sm[0]=False; K[sm[l]]=0
land=K!=0
# land height at least 1 m; lakes flat
H[land]=np.maximum(H[land],1.0)
lab,nl=nd.label(K==2); 
for i,s in enumerate(nd.find_objects(lab),1):
    m=lab[s]==i; h=H[s]; h[m]=np.median(h[m])
rep['lakes']=nl
def river_state():
    rl,rn=nd.label(K==1,structure=E8); t=nd.binary_dilation(K==0,structure=E8)|nd.binary_dilation(K==2,structure=E8)
    ok=np.unique(rl[t&(K==1)]); return rl,rn,len(ok[ok>0])
rl,rn,ok=river_state(); print('river pieces',rn,'reaching',ok,'sizes',np.sort(np.bincount(rl.ravel())[1:])[-25:])
# join loose river ends: walk downhill on a filled copy
F=H.copy(); s=ctypes.c_double(); Kt=np.where(K==2,1,K).astype(np.uint8)
H[~land]=-2
F=H.copy(); L.flood.restype=ctypes.c_long
L.flood(F.ctypes.data_as(ctypes.c_void_p),K.ctypes.data_as(ctypes.c_void_p),W,D,ctypes.c_float(.01),ctypes.byref(s))
reach=set(np.unique(rl[(nd.binary_dilation(K==0,structure=E8)|nd.binary_dilation(K==2,structure=E8))&(K==1)]))
added=0;dropped=0;bc=np.bincount(rl.ravel())
for i in range(1,rn+1):
    if i in reach: continue
    ys,xs=np.where(rl==i)
    if len(ys)<6:
        K[ys,xs]=0; dropped+=len(ys); continue
    j=F[ys,xs].argmin(); y,x=ys[j],xs[j]
    for _ in range(6000):
        b=min(((F[y+a,x+c],y+a,x+c) for a in (-1,0,1) for c in (-1,0,1) if a or c))
        if b[0]>=F[y,x] and K[b[1],b[2]]!=0: break
        y,x=b[1],b[2]
        if K[y,x] in (0,2) or (K[y,x]==1 and rl[y,x]!=i): break
        K[y,x]=1; added+=1
        if added%1==0 and x+1<W and K[y,x+1]>2: K[y,x+1]=1
if dropped:
    m=(K==0)&land; _,(iy,ix)=nd.distance_transform_edt(m|(K==1),return_indices=True); K=np.where(m,K[iy,ix],K).astype(np.uint8)
rl,rn,ok=river_state(); print('after join',rn,ok,'added',added,'dropped',dropped)
land=K!=0
# seabed from distance to shore: shelves near land, deep ocean away from it
dist=nd.distance_transform_edt(~land)*CELL
n1=noise((D,W),7000,41,ext); n2=noise((D,W),1900,42,ext)
f=np.clip(1+.22*n1+.10*n2,.45,1.6); ds=dist*f
sea=-(2+4.5*np.minimum(ds/120,1)+58*(1-np.exp(-ds/2600))+236*np.clip((ds-1500)/11000,0,1)**1.35)
H=np.where(land,H,np.clip(sea,-300,-2)).astype(np.float32)
# rivers: cut bumps along each course, then fill any remaining hollows
down=np.zeros(W*D,np.int32); mc=ctypes.c_float(); vp=ctypes.c_void_p
H=np.ascontiguousarray(H); K=np.ascontiguousarray(K); H0=H.copy()
miss=L.carve(H.ctypes.data_as(vp),K.ctypes.data_as(vp),W,D,down.ctypes.data_as(vp),ctypes.byref(mc))
cut=H0-H; print('rivers with no way out',miss,'max cut',mc.value,'cut>1m cells',(cut>1).sum(),'p99',np.percentile(cut[K==1],[50,90,99,99.9]))
# ease the banks down to a cut river so it is a valley, not a slot
deep=np.where((K==1),H,1e9).astype(np.float32); 
for it in range(14):
    e=cv2.erode(deep,np.ones((3,3),np.uint8))+13.; deep=np.minimum(deep,e)
bank=land&(K!=1)&(K!=2)&nd.binary_dilation(cut>1.5,iterations=14); print('eased',int((bank&(deep<H)).sum())); H=np.where(bank,np.minimum(H,deep),H).astype(np.float32)
H=np.ascontiguousarray(H)
r=L.flood(H.ctypes.data_as(vp),K.ctypes.data_as(vp),W,D,ctypes.c_float(.01),ctypes.byref(s)); rep['raised_cells']=int(r); print('raised >0.5m',r,'mean',s.value/max(1,r))
# tidal mouths (repo tidal.py rule, no salt map): river 3 m or lower joined to the sea -> 0.3 m
cand=(K==1)&(H<=3); l,n=nd.label(cand|(K==0),structure=E8); seaid=np.unique(l[K==0]); tid=cand&np.isin(l,seaid)
H[tid]=.3; rep['tidal_cells']=int(tid.sum())
rep.update(rivers=rn,rivers_reaching_sea_or_lake=ok,land_km2=round(float(land.sum())*.0016),land_pct=round(100*land.mean(),1),highest_m=float(H.max()),deepest_m=float(H.min()))
names=['sea','river','lake','pine forest','leafy forest','grass','farm','fen','sand','desert','mesa','rock','snow']
rep['kinds_pct']={nm:round(100*float((K==i).mean()),1) for i,nm in enumerate(names)}
rep['islands']=int(nd.label(land,structure=E8)[1])
raw=(np.round((np.clip(H,-300,None)+1000)*8)*32).astype(np.int64)
o=np.stack([raw>>16,(raw>>8)&255,raw&255],-1).astype(np.uint8)
dec=o[...,0]*256.+o[...,1]-1000+o[...,2]/256.; print('decode err',np.abs(dec-np.clip(H,-300,None)).max())
os.makedirs('out',exist_ok=True)
cv2.imwrite('out/engine-height.png',o[:,:,::-1],[cv2.IMWRITE_PNG_COMPRESSION,9])
ko=np.zeros((D,W,3),np.uint8); ko[...,0]=K; cv2.imwrite('out/engine-kinds.png',ko[:,:,::-1],[cv2.IMWRITE_PNG_COMPRESSION,9])
fy,fx=np.where(K==7); rep['fen_box_m']=[int(fx.min()*40),int(fx.max()*40+40),int(fy.min()*40),int(fy.max()*40+40)]
rep['shape']='3456 x 2304 squares of 40 m = 138.24 x 92.16 km'
json.dump(rep,open('out/stats.json','w'),indent=1); print(json.dumps(rep))
np.savez('final.npz',K=K,H=H)
im=P[K].astype(np.float32); gy,gx=np.gradient(H); sh=np.clip(1+(-gx-gy)*.012,.55,1.35)[...,None]
im=np.where(land[...,None],im*sh,P[0]*(1+np.clip(H,-300,0)[...,None]/300*.45+.25))
im=np.clip(im,0,255).astype(np.uint8); cv2.imwrite('out/preview.png',cv2.resize(im,(2304,1536),interpolation=cv2.INTER_AREA)[:,:,::-1])
l,n=nd.label(nd.binary_dilation(K==7,iterations=4)); b=np.bincount(l[K==7]); b[0]=0; ys,xs=np.where((l==b.argmax())&(K==7)); print('DELTA',xs.min()*40,xs.max()*40+40,ys.min()*40,ys.max()*40+40)
