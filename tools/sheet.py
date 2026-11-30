import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
d=sys.argv[1]; pat=sys.argv[2]; out=sys.argv[3]; cols=int(sys.argv[4]) if len(sys.argv)>4 else 3; W=int(sys.argv[5]) if len(sys.argv)>5 else 600
fs=sorted(glob.glob(os.path.join(d,pat)))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
ims=[Image.open(x).convert('RGB') for x in fs]
H=max(int(im.height*W/im.width) for im in ims)
rows=(len(ims)+cols-1)//cols
o=Image.new('RGB',(cols*(W+12),rows*(H+26)),'white'); dr=ImageDraw.Draw(o)
for i,(x,im) in enumerate(zip(fs,ims)):
    im=im.resize((W,int(im.height*W/im.width))); c=i%cols; r=i//cols
    o.paste(im,(c*(W+12),r*(H+26))); dr.text((c*(W+12),r*(H+26)+H+5),os.path.basename(x),fill='black',font=f)
o.save(out,quality=82); print(out,o.size)
