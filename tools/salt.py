"""Shrink a salt (brackish water) picture to the engine grid.
Usage: python3 salt.py <source-salt.png> <source-kinds.png> <engine-kinds.png> <out engine-salt.png>
Source salt: greyscale, black = fresh or not water, white = full sea salt, drawn only on river channels.
Output: 1152 x 768, red channel 0..255. Sea cells = 255, lakes and land = 0, each river cell = the
average saltiness of the source river pixels inside it (or the nearest one if none landed inside)."""
import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
sp,skp,kp,op=sys.argv[1:5]
s=np.asarray(Image.open(sp).convert('L')).astype(np.float32)
k=np.asarray(Image.open(skp).convert('RGB')).astype(int)
riv=(np.abs(k-[0x4F,0xC3,0xF7]).sum(-1)<40).astype(np.float32)
W,D=1152,768
num=np.asarray(Image.fromarray(s*riv,mode='F').resize((W,D),Image.BOX)); den=np.asarray(Image.fromarray(riv,mode='F').resize((W,D),Image.BOX))
have=den>1e-6; avg=np.where(have,num/np.maximum(den,1e-6),0)
_,(iy,ix)=nd.distance_transform_edt(~have,return_indices=True)
K=np.asarray(Image.open(kp))[:,:,0]
salt=np.where(K==1,avg[iy,ix],0); salt=np.where(K==0,255,salt)
o=np.zeros((D,W,3),np.uint8); o[:,:,0]=np.clip(np.round(salt),0,255); Image.fromarray(o).save(op)
r=salt[K==1]; print('river cells',int((K==1).sum()),'salty (>=half)',int((r>=128).sum()))
