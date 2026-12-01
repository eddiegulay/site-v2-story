import os, sys, json, subprocess
from PIL import Image, ImageOps
# source folders: TWIGA_DRIVE_MEDIA (original photos and videos), TWIGA_V2_MEDIA (graded stills from the v2 site)
DM=os.environ['TWIGA_DRIVE_MEDIA']+'/'; V2=os.environ['TWIGA_V2_MEDIA']+'/'; SRC=V2+'src/'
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
# hi-res photos: python3 src/make_media.py hires <originals folder>
# name: (file in ORIG, video time in s or None, frac box l,t,r,b, widths)
hires={
 'h-classroom':('PXL_20260522_084517381.mp4',1.967,(0,0,1,1),(1600,2400)),
 'h-lab':('PXL_20260718_124053574.mp4',28,(.06,0,.62,1),(1000,1600)),
 'h-chat':('PXL_20260718_124053574.mp4',34,(.3,0,.86,1),(1000,1600)),
 'h-team':('PXL_20260522_090446639.jpg',None,(0,0,1,1),(1600,2400)),
 'v-panel':('udsm/PXL_20260828_085650155.jpg',None,(0,0,1,1),(1600,2400)),
}
def export_hires(orig):
    sz=json.load(open('src/sizes.json'))
    for n,(f,ts,(l,t,r,b),widths) in hires.items():
        src=os.path.join(orig,f)
        if ts is not None:
            fr=T+n+'-frame.png'; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ts),'-i',src,'-frames:v','1',fr],check=True); src=fr
        im=Image.open(src); im=ImageOps.exif_transpose(im).convert('RGB'); w,h=im.size
        im=im.crop((int(l*w),int(t*h),int(r*w),int(b*h))); p=T+n+'.png'; im.save(p)
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vf',G,T+n+'-g.png'],check=True); im=Image.open(T+n+'-g.png').convert('RGB')
        for W in widths:
            o=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
            o.save(O+f'{n}-{W}.webp',quality=74,method=6); o.save(O+f'{n}-{W}.jpg',quality=78,optimize=True,progressive=True)
            sz[f'{n}-{W}']=list(o.size); print(n,W,o.size)
    json.dump(sz,open('src/sizes.json','w'))
def export_hero(orig):
    src=os.path.join(orig,'PXL_20260522_084407468.mp4'); out=O
    for W in (1920,1080):
        subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-t','12','-an','-vf',f'{G},scale={W}:-2,fps=30,format=yuv420p','-c:v','libx264','-preset','slow','-crf','27','-movflags','+faststart',out+f'hero-{W}.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss','1','-i',src,'-frames:v','1','-vf',f'{G},scale=1920:-2','-q:v','4',out+'hero-poster.jpg'],check=True)

def export_pitch(src):
    for W,crf in ((1280,'27'),(1920,'28')):
        subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-map','0:v:0','-map','0:a:0','-vf',f'scale={W}:-2,fps=30,format=yuv420p','-c:v','libx264','-preset','slow','-crf',crf,'-profile:v','high','-c:a','aac','-b:a','96k','-ac','2','-movflags','+faststart',O+f'pitch-{720 if W==1280 else 1080}.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss','14.6','-i',src,'-frames:v','1','-vf','crop=1408:792:512:0,scale=1600:-2','-q:v','3',O+'pitch-poster.jpg'],check=True)

if len(sys.argv)>2 and sys.argv[1]=='pitch':
    export_pitch(sys.argv[2]); sys.exit()
if len(sys.argv)>2 and sys.argv[1]=='hero':
    export_hero(sys.argv[2]); sys.exit()
if len(sys.argv)>2 and sys.argv[1]=='hires':
    export_hires(sys.argv[2]); sys.exit()
for n,(src,(l,t,r,b),L,graded) in tiles.items():
    im=Image.open(src).convert('RGB'); w,h=im.size
    im=im.crop((int(l*w),int(t*h),int(r*w),int(b*h))); s=L/max(im.size); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    p=T+n+'.png'; im.save(p)
    if not graded:
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vf',G,T+n+'-g.png'],check=True); im=Image.open(T+n+'-g.png').convert('RGB')
    im.save(O+n+'.webp',quality=70,method=6); im.save(O+n+'.jpg',quality=72,optimize=True,progressive=True)
    print(n,im.size)
