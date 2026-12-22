import numpy as np, cv2, time, ctypes, json
from warp import *
from scipy import ndimage as nd
from load import P
t0=time.time()
w,d=W*2,D*2   # 20 m working grid
qx,qz=field(w//4,d//4)
sx=cv2.resize(qx,(w,d),interpolation=cv2.INTER_CUBIC); sz=cv2.resize(qz,(w,d),interpolation=cv2.INTER_CUBIC)
ext=(W*CELL,D*CELL)
def fine(cell,seed,amp): return cv2.resize(noise((d//4,w//4),cell,seed,ext),(w,d),interpolation=cv2.INTER_CUBIC)*(amp/30.)
# re-roughen: small wiggles, the same for ground and colours, so nothing slides apart
sx+=fine(2300,21,95)+fine(800,22,48)+fine(330,23,20); sz+=fine(2300,24,80)+fine(800,25,40)+fine(330,26,16)
# --- main continent warps smoothly; every island moves as one unstretched piece
lab,n=nd.label(idx!=0,structure=np.ones((3,3))); sizes=np.bincount(lab.ravel()); sizes[0]=0; main=sizes.argmax()
print('islands',n-1,'main share',sizes[main]/sizes.sum())
kmain=np.where(lab==main,idx,0).astype(np.uint8)
K=cv2.remap(kmain,sx,sz,cv2.INTER_NEAREST,borderValue=0)
# height source with land heights bled outward so the coast does not sample sea depths
_,(iy,ix)=nd.distance_transform_edt(idx==0,return_indices=True); Hl=H[iy,ix]
Hh=cv2.remap(Hl,sx,sz,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
# forward positions of islands: nearest output pixel to each centre, on the 1/8 grid
sm=(sx[4::8,4::8],sz[4::8,4::8]); from scipy.spatial import cKDTree
tree=cKDTree(np.c_[sm[0].ravel(),sm[1].ravel()])
obj=nd.find_objects(lab); placed=0;scales=[]
for i in np.argsort(-sizes):
    if i in (0,main) or sizes[i]==0: continue
    s=obj[i-1]; m=lab[s]==i; cy=(s[0].start+s[0].stop)/2; cx=(s[1].start+s[1].stop)/2
    _,q=tree.query([cx,cy]); r,c=divmod(q,sm[0].shape[1]); r=min(max(r,2),sm[0].shape[0]-3); c=min(max(c,2),sm[0].shape[1]-3)
    J=np.array([[sm[0][r,c+2]-sm[0][r,c-2],sm[0][r+2,c]-sm[0][r-2,c]],[sm[1][r,c+2]-sm[1][r,c-2],sm[1][r+2,c]-sm[1][r-2,c]]])/32.
    sc=float(np.clip(1/np.sqrt(abs(np.linalg.det(J))),1.0,1.95)); scales.append(sc)  # output px (20 m) per source px (30 m); 1.5 = same size
    hh,ww=m.shape; oh,ow=max(1,round(hh*sc)),max(1,round(ww*sc))
    oy=int(r*8+4-oh/2); ox=int(c*8+4-ow/2)
    if oy<60 or ox<60 or oy+oh>d-60 or ox+ow>w-60: 
        oy=min(max(oy,60),d-60-oh); ox=min(max(ox,60),w-60-ow)
    # little wiggle so that edges are not blocky
    yy=(np.arange(oh)+.5)/sc-.5+s[0].start; xx=(np.arange(ow)+.5)/sc-.5+s[1].start
    mx=np.tile(xx.astype(np.float32),(oh,1)); my=np.tile(yy.astype(np.float32)[:,None],(1,ow))
    kk=cv2.remap(np.where(lab[max(0,s[0].start-1):s[0].stop+1,max(0,s[1].start-1):s[1].stop+1]==i,idx[max(0,s[0].start-1):s[0].stop+1,max(0,s[1].start-1):s[1].stop+1],0).astype(np.uint8),mx-max(0,s[1].start-1),my-max(0,s[0].start-1),cv2.INTER_NEAREST,borderValue=0)
    zz=cv2.remap(Hl,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    v=(slice(oy,oy+oh),slice(ox,ox+ow)); put=(kk!=0)&(K[v]==0)
    K[v][put]=kk[put]; Hh[v][put]=zz[put]; placed+=1
print('placed',placed,'scale med',np.median(scales)/1.5,round(time.time()-t0))
# --- soften ruler-straight borders between woods, meadow and farm only
ax=sx+fine(3400,31,330)+fine(1000,32,75); az_=sz+fine(3400,33,330)+fine(1000,34,75)
K2=cv2.remap(kmain,ax,az_,cv2.INTER_NEAREST,borderValue=0)
soft=np.isin(K,(4,5,6)); near=cv2.erode(soft.astype(np.uint8),np.ones((13,13),np.uint8))
sw=(near==1)&np.isin(K2,(4,5,6)); K[sw]=K2[sw]
# --- vote down to 40 m squares, the repo's rule: rivers x2.6, lakes x1.5
votes=np.zeros((13,D,W),np.float32)
for c in range(13): votes[c]=cv2.resize((K==c).astype(np.float32),(W,D),interpolation=cv2.INTER_AREA)
votes[1]*=2.6; votes[2]*=1.5
KE=votes.argmax(0).astype(np.uint8); del votes
HE=cv2.resize(Hh,(W,D),interpolation=cv2.INTER_AREA).astype(np.float32)
np.savez('mid.npz',K=KE,H=HE); print('mid',round(time.time()-t0),(KE!=0).mean())
