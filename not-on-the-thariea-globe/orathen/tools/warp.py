import numpy as np, cv2, sys
Z=np.load('src.npz'); idx=Z['idx']; H=Z['H']
W,D=3456,2304; CELL=40.; SS=2   # engine grid, 2x supersampled for the kinds vote
def noise(shape,cell,seed,ext):
    # smooth noise over ext metres with features of size cell
    r=np.random.default_rng(seed); n=(int(ext[1]/cell)+4,int(ext[0]/cell)+4)
    g=r.normal(size=n).astype(np.float32)
    ys=(np.arange(shape[0])+.5)/shape[0]*ext[1]/cell+1; xs=(np.arange(shape[1])+.5)/shape[1]*ext[0]/cell+1
    return cv2.remap(g,np.tile(xs.astype(np.float32),(shape[0],1)),np.tile(ys.astype(np.float32)[:,None],(1,shape[1])),cv2.INTER_CUBIC)
def field(w,d,k=.86,ax=66500.,az=42900.,big=1.):
    ext=(W*CELL,D*CELL)
    x=(np.arange(w)+.5)/w*ext[0]; z=(np.arange(d)+.5)/d*ext[1]
    X,Zz=np.meshgrid(x.astype(np.float32),z.astype(np.float32))
    s=(d//4,w//4)
    def n(cell,seed,amp): return cv2.resize(noise(s,cell,seed,ext),(w,d),interpolation=cv2.INTER_CUBIC)*amp
    X=X+big*(n(26000,3,1900)+n(9000,4,520)+n(2600,5,130)); Zz=Zz+big*(n(26000,6,2100)+n(9000,7,560)+n(2600,8,130))
    U=(X-ext[0]/2)/ax; V=(Zz-ext[1]/2)/az
    u=U.copy(); v=V.copy()
    for _ in range(40):
        u=U/np.sqrt(np.clip(1-k*v*v/2,.18,1)); v=V/np.sqrt(np.clip(1-k*u*u/2,.18,1))
        u=np.clip(u,-2,2); v=np.clip(v,-2,2)
    # source land spans x 22..4559, z 53..1984 px
    sx=2290+u*2300; sz=1019+v*1000
    return sx.astype(np.float32),sz.astype(np.float32)
if __name__=='__main__':
    w,d=W//2,D//2
    sx,sz=field(w,d)
    k=cv2.remap(idx,sx,sz,cv2.INTER_NEAREST,borderValue=0)
    from load import P
    im=P[k]; h=cv2.remap(H,sx,sz,cv2.INTER_LINEAR,borderValue=-207)
    gy,gx=np.gradient(h); sh=np.clip(1+(-gx-gy)*.008,.6,1.3)[...,None]
    im=np.where(k[...,None]==0,im,np.clip(im*sh,0,255)).astype(np.uint8)
    cv2.imwrite('shape.png',im[:,:,::-1]); print((k!=0).mean())
