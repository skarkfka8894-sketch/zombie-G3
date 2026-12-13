# 분홍(마젠타) 배경 지우고 워터마크 자리 지우기. 사용: python3 cutout.py 원본 결과.webp [최대높이]
import sys,numpy as np
from PIL import Image
src,dst=sys.argv[1],sys.argv[2];mh=int(sys.argv[3]) if len(sys.argv)>3 else 1100
im=Image.open(src).convert('RGB');a=np.asarray(im).astype(np.int32);r,g,b=a[...,0],a[...,1],a[...,2]
mag=np.minimum(r,b)-g;al=np.clip(255-(mag-60)*255/80,0,255)
a[...,0]=np.where(mag>20,np.minimum(r,g+20),r);a[...,2]=np.where(mag>20,np.minimum(b,g+20),b)
o=np.dstack([a,al]).astype(np.uint8);H,W=o.shape[:2];o[int(H*.9):,int(W*.88):,3]=0
o=Image.fromarray(o,'RGBA');o=o.crop(o.getchannel('A').point(lambda v:255 if v>30 else 0).getbbox());o.thumbnail((1000,mh),Image.LANCZOS)
o.save(dst,quality=80);print(dst,o.size)
