import sys,os
from PIL import Image,ImageDraw,ImageFont
R=sys.argv[1]; W='/workspace/twiga/website-inspiration/walton/'; S=f'/workspace/twiga/website-build/v3/shots/{R}/'
M=[('01-hero',[('02-hero-headline-where-opportunity-takes-root','d-01-hero')]),
('02-belief',[('03-intro-statement-01','d-02-belief')]),
('03-collage',[('04-collage-parallax','d-03-collage')]),
('04-question',[('07-question-02-start','d-04-question-a'),('08-question-02-converging','d-04-question-b'),('09-question-02-dispersing','d-04-question-c')]),
('05-source',[('10-gallup-intro-text','d-05-source'),('11-gallup-drawer-open','d-05-source-drawer')]),
('06-stat-scenes',[('14-stat-67-circle','d-06-scene-a'),('17-stat-7in10-network','d-06-scene-b'),('16-stat-agency-viz','d-06-scene-c'),('30-environment-stat-8in10','d-06-scene-d')]),
('07-breather',[('19-lets-go-deeper','d-07-breather')]),
('08-work',[('21-stat-50-halfcircle','d-08-work-a'),('22-stat-64-rings','d-08-work-b')]),
('09-limits',[('23-section-04-what-creates-limits','d-09-limits')]),
('10-practice',[('24-practice-paragraph-collage','d-10-practice')]),
('11-before',[('26-education-header-05','d-11-before-head'),('25-education-stat-57','d-11-before-media'),('29-education-dark-vision-sticky-photos','d-11-before-dark')]),
('12-during',[('33-home-region-header-07','d-12-during-head'),('34-home-region-stat-housing','d-12-during-media'),('35-home-region-dark-delta','d-12-during-dark')]),
('13-after',[('32-environment-header-06','d-13-after-head'),('30-environment-stat-8in10','d-13-after-media'),('29-education-dark-vision-sticky-photos','d-13-after-dark')]),
('14-meeting',[('36-meeting-moment-quote-08','d-14-meeting')]),
('15-quote',[('38-quote-sticky-bw','d-15-quote')]),
('16-footer',[('37-footer-related-content','d-16-footer')]),
('00-nav-menu',[('39-menu-open','d-00-menu')])]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
def load_w(n):
    im=Image.open(W+n+'.webp').convert('RGB'); w,h=im.size; return im.crop((0,int(h*.085),w,int(h*.935)))
allrows=[]
for part,pairs in M:
    tiles=[]
    for wn,tn in pairs:
        p=S+tn+'.png'
        if not os.path.exists(p): continue
        a=load_w(wn).resize((720,int(720*.85*1200/1920/ (1) ))); a=load_w(wn); a=a.resize((720,round(a.height*720/a.width)))
        b=Image.open(p).convert('RGB').resize((720,450))
        h=max(a.height,b.height)+34; t=Image.new('RGB',(1480,h),(24,24,22)); d=ImageDraw.Draw(t)
        d.text((10,8),'Walton: '+wn,fill=(200,200,190),font=f); d.text((750,8),'Twiga v3: '+tn,fill=(240,120,90),font=f)
        t.paste(a,(10,32)); t.paste(b,(750,32)); tiles.append(t)
    if not tiles: continue
    o=Image.new('RGB',(1480,sum(t.height for t in tiles)),(24,24,22)); y=0
    for t in tiles: o.paste(t,(0,y)); y+=t.height
    d=f'/workspace/twiga/website-build/v3/parts/{part}/'; os.makedirs(d,exist_ok=True); o.save(d+f'{R}-compare.jpg',quality=82)
    allrows.append(o)
print('parts',len(allrows))
if len(sys.argv)>2:
    o=Image.new('RGB',(1480,sum(t.height for t in allrows)),(24,24,22)); y=0
    for t in allrows: o.paste(t,(0,y)); y+=t.height
    o.save(sys.argv[2],quality=80); print(sys.argv[2],o.size)
