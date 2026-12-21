"""Turn an image-AI colour map + height map into the two pictures the engine reads.
Usage: python3 convert.py <source-kinds.png> <source-height.png> <outdir> <name>
Writes <name>-terrain-height.png, <name>-terrain-kinds.png and <name>-report.json. See docs/3-fixing-imperfect-maps.md."""
import sys,heapq,base64,re,json
from PIL import Image
import numpy as np
from scipy import ndimage as nd
kin,hin,out,name=sys.argv[1:5]
pal=['#1F4E8C','#4FC3F7','#0097A7','#1B5E20','#66BB6A','#C5E1A5','#FFEB3B','#6D6B2F','#FFE0B2','#FF9800','#B71C1C','#9E9E9E','#FFFFFF']
P=np.array([[int(c[i:i+2],16) for i in (1,3,5)] for c in pal])
k=np.asarray(Image.open(kin).convert('RGB')).astype(int)
d=((k[:,:,None,:]-P[None,None,:,:])**2).sum(-1); idx=d.argmin(-1); far=(np.sqrt(d.min(-1))>30).mean()
# clean blend specks: tiny lake or sea pieces become the nearest other kind
specks=np.zeros(idx.shape,bool)
for c in (0,2):
    l,n=nd.label(idx==c); sz=np.bincount(l.ravel()); small=sz<40; small[0]=False; specks|=small[l]
_,(iy,ix)=nd.distance_transform_edt(specks,return_indices=True); idx=idx[iy,ix]; speck_count=int(specks.sum())
hi=Image.open(hin); v=np.asarray(hi).astype(float)
if v.ndim==3: v=v[:,:,0]
eight=hi.mode in ('L','RGB','RGBA','P','LA')
if eight: v=np.where(idx==0,v,np.maximum(v,nd.grey_closing(v,size=(7,7))))  # fill painted river grooves on land
if v.shape!=idx.shape: v=np.asarray(Image.fromarray(v.astype(np.float32),mode='F').resize(idx.shape[::-1],Image.BILINEAR))
if eight:
    # 8-bit grey: sea 0..sea_top shades = deep..shallow, land floor..255 shades = coast..peak (curved so lowlands stay low)
    seamask=idx==0
    sea_top=max(1.0,np.percentile(v[seamask],99)); floor=np.percentile(v[~seamask],1)
    t=np.clip((v-floor)/(255-floor),0,1)
    H=np.where(seamask,-2-(1-np.clip(v/sea_top,0,1))*298,1+2699*t**1.6)
else:
    H=np.where(v<2048,(v-2048)/2048*300,(v-2048)/(65535-2048)*2700)
W,D=1152,768
votes=np.zeros((13,D,W))
for c in range(13):
    votes[c]=np.asarray(Image.fromarray(((idx==c)*255).astype(np.uint8)).resize((W,D),Image.BOX))/255.
votes[1]*=2.6; votes[2]*=1.5
K=votes.argmax(0).astype(np.uint8)
Hs=np.asarray(Image.fromarray(H.astype(np.float32),mode='F').resize((W,D),Image.BOX)).astype(float)
if eight:
    # painted 8-bit maps: soften shade noise, then cap slopes at 55 degrees so ridges become peaks, not walls
    pk=np.percentile(Hs[Hs>0],99.95); Hs=nd.gaussian_filter(Hs,2.2)
    up=Hs>0; Hs[up]=Hs[up]*(pk/np.percentile(Hs[up],99.95))
    st=np.tan(np.radians(55))*40
    for _ in range(200):
        pad=np.pad(Hs,1,mode='edge'); m=Hs.copy()
        for dy in (-1,0,1):
            for dx in (-1,0,1):
                if dy or dx: m=np.minimum(m,pad[1+dy:1+dy+D,1+dx:1+dx+W]+st*(1.4142 if dy and dx else 1))
        if np.abs(m-Hs).max()<0.01: break
        Hs=m
land=K!=0
Hs[land]=np.maximum(Hs[land],1.0); Hs[~land]=np.minimum(Hs[~land],-2.0)
lab,n=nd.label(K==2)
for i in range(1,n+1):
    s=lab==i; Hs[s]=np.median(Hs[s])
done=~land; pq=[]
for y,x in zip(*np.where((~land)&nd.binary_dilation(land))): heapq.heappush(pq,(Hs[y,x],y,x))
raised=0
while pq:
    hv,y,x=heapq.heappop(pq)
    for dy,dx in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
        yy,xx=y+dy,x+dx
        if 0<=yy<D and 0<=xx<W and not done[yy,xx]:
            done[yy,xx]=True
            if Hs[yy,xx]<hv+0.01 and K[yy,xx]!=2:
                raised+=(hv+0.01-Hs[yy,xx])>0.5; Hs[yy,xx]=hv+0.01
            heapq.heappush(pq,(Hs[yy,xx],yy,xx))
def joinrivers():
    global K
    rl,rn=nd.label(K==1,structure=np.ones((3,3))); added=0
    for i in range(1,rn+1):
        cells=np.argwhere(rl==i); hv=Hs[rl==i]; y,x=cells[hv.argmin()]
        for _ in range(4000):
            best=None
            for dy,dx in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                yy,xx=y+dy,x+dx
                if 0<=yy<D and 0<=xx<W and (best is None or Hs[yy,xx]<Hs[best]): best=(yy,xx)
            if Hs[best]>=Hs[y,x] and K[best]!=0: break
            y,x=best
            if K[y,x] in (0,2) or (K[y,x]==1 and rl[y,x]!=i): break
            K[y,x]=1; added+=1
    return added
river_added=joinrivers()
rl,rn=nd.label(K==1,structure=np.ones((3,3)))
touch=nd.binary_dilation(K==0,iterations=2)|nd.binary_dilation(K==2,iterations=2)
reach=sum(1 for i in range(1,rn+1) if (touch&(rl==i)).any())
raw=np.clip(np.round(Hs+1000),0,65535).astype(np.int32)
o=np.zeros((D,W,3),np.uint8); o[:,:,0]=raw//256; o[:,:,1]=raw%256
Image.fromarray(o).save(f'{out}/{name}-terrain-height.png')
ko=np.zeros((D,W,3),np.uint8); ko[:,:,0]=K; Image.fromarray(ko).save(f'{out}/{name}-terrain-kinds.png')
a=np.asarray(Image.open(f'{out}/{name}-terrain-height.png')).astype(float); err=np.abs(((a[:,:,0]*256+a[:,:,1])/10-100)*10-Hs).max()
names=['sea','river','lake','pine forest','leafy forest','grass','farm','fen','sand','desert','mesa','rock','snow']
rep={'height_mode':hi.mode,'specks_cleaned':speck_count,'river_cells_added':int(river_added),'off_key_pixels':round(float(far),4),'land_pct':round(100*land.mean(),1),'raised_cells':int(raised),'land_cells':int(land.sum()),
     'rivers':int(rn),'rivers_reaching_sea_or_lake':int(reach),'lakes':int(n),'min_m':round(float(Hs.min())),'max_m':round(float(Hs.max())),'decode_err_m':round(float(err),2),
     'kinds_pct_of_map':{nm:round(100*float((K==i).mean()),1) for i,nm in enumerate(names)}}
json.dump(rep,open(f'{out}/{name}-report.json','w'),indent=1); print(json.dumps(rep))
