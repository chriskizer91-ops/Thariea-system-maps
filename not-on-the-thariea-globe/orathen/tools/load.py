import cv2,numpy as np
T='tiles/'
def mos(n,f): return np.vstack([np.hstack([cv2.imread(f'{T}{r}{c}-{n}.png',f) for c in '123']) for r in 'AB'])
ter=mos('terrain',cv2.IMREAD_COLOR)[:,:,::-1]; hei=mos('height',cv2.IMREAD_UNCHANGED)
full=cv2.imread('../source/Orathen-Terrain.png')[:,:,::-1]
pal=['#1F4E8C','#4FC3F7','#0097A7','#1B5E20','#66BB6A','#C5E1A5','#FFEB3B','#6D6B2F','#FFE0B2','#FF9800','#B71C1C','#9E9E9E','#FFFFFF']
P=np.array([[int(c[i:i+2],16) for i in (1,3,5)] for c in pal],np.uint8)
idx=np.full(ter.shape[:2],255,np.uint8)
for i,p in enumerate(P): idx[(ter==p).all(-1)]=i
if __name__=='__main__':
    print(ter.shape,hei.shape,hei.dtype,'tiles==attached',(ter==full).all(),'offkey',(idx==255).sum())
    H=np.where(hei<2048,(hei.astype(float)-2048)/2048*300,(hei.astype(float)-2048)/63487*2700)
    print('min max',H.min(),H.max(),'land%',(idx!=0).mean())
    print('sea>=0',((idx==0)&(H>=0)).sum(),'land<=0',((idx!=0)&(H<=0)).sum())
    for i in range(13): print(i,(idx==i).sum(),np.percentile(H[idx==i],[5,50,95]).round(1))
    np.savez('src.npz',idx=idx,H=H.astype(np.float32))
    land=idx!=0
    ys=[(np.where(land[:,x])[0][[0,-1]] if land[:,x].any() else (0,0)) for x in range(0,4608,256)]
    print(ys)
    xs=np.where(land.any(0))[0];print(xs[0],xs[-1])
