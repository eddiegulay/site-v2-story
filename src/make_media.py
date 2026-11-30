import os, subprocess
from PIL import Image
DM='/workspace/twiga/drive-media/'; V2='/workspace/twiga/website-build/v2/shared/media/'; SRC=V2+'src/'
O='shared/media/'; T='/tmp/v3grade/'; os.makedirs(O,exist_ok=True); os.makedirs(T,exist_ok=True)
G="eq=contrast=1.06:saturation=0.78:gamma=0.97,colorbalance=rs=0.035:gs=0.01:bs=-0.04:rm=0.03:bm=-0.03,curves=all='0/0.05 0.5/0.5 1/0.95'"
# name: (source, frac box l,t,r,b, long side, graded?)
tiles={
 't-phonehands':(DM+'PXL_20260718_123101714-frame-0100.jpg',(.05,.0,.75,1.0),720,0),
 't-phonechat':(DM+'PXL_20260522_084312472.jpg',(0,.18,1,.82),640,0),
 't-handbag':(DM+'PXL_20260522_085033899.jpg',(0,.42,1,.95),640,0),
 't-teacherlab':(DM+'twiga-shot-1-frame-0142.jpg',(.0,.0,.85,1),720,0),
 't-crowd':(DM+'PXL_20260828_090349873.jpg',(.08,.05,.92,1),720,0),
 't-team':(DM+'PXL_20260522_090439877.jpg',(.0,.0,1,1),720,0),
 't-podium':(DM+'PXL_20260828_080907503.jpg',(.38,0,.95,1),640,0),
 't-boardclose':(SRC+'st-board.png',(.1,.05,.75,.9),640,1),
 't-books':(SRC+'st-books.png',(.15,0,.85,1),640,1),
 't-room':(SRC+'st-room.png',(0,0,1,1),720,1),
 't-desk':(SRC+'st-desk.png',(.3,0,1,1),640,1),
 't-before':(SRC+'pn-before.png',(0,0,1,1),640,1),
 't-during':(SRC+'pn-during.png',(0,0,1,1),640,1),
 't-after':(SRC+'pn-after.png',(0,0,1,1),640,1),
 't-boardwide':(SRC+'ft-board.png',(0,0,1,1),720,1),
}
for n,(src,(l,t,r,b),L,graded) in tiles.items():
    im=Image.open(src).convert('RGB'); w,h=im.size
    im=im.crop((int(l*w),int(t*h),int(r*w),int(b*h))); s=L/max(im.size); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    p=T+n+'.png'; im.save(p)
    if not graded:
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vf',G,T+n+'-g.png'],check=True); im=Image.open(T+n+'-g.png').convert('RGB')
    im.save(O+n+'.webp',quality=70,method=6); im.save(O+n+'.jpg',quality=72,optimize=True,progressive=True)
    print(n,im.size)
