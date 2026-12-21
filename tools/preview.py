"""Make a coloured, hill-shaded preview of an engine map pair so a person can look at it.
Usage: python3 preview.py <engine-height.png> <engine-kinds.png> <out.png>"""
import sys,numpy as np
from PIL import Image
hp,kp,op=sys.argv[1:4]
pal=['#1F4E8C','#4FC3F7','#0097A7','#1B5E20','#66BB6A','#C5E1A5','#FFEB3B','#6D6B2F','#FFE0B2','#FF9800','#B71C1C','#9E9E9E','#FFFFFF']
P=np.array([[int(c[i:i+2],16) for i in (1,3,5)] for c in pal],float)
a=np.asarray(Image.open(hp)).astype(float); H=a[:,:,0]*256+a[:,:,1]-1000
K=np.asarray(Image.open(kp))[:,:,0]
gy,gx=np.gradient(H); shade=np.clip(1+(-gx-gy)*0.012,0.55,1.35)
col=P[K]*np.where(K[...,None]==0,1,shade[...,None])
Image.fromarray(np.clip(col,0,255).astype(np.uint8)).save(op)
