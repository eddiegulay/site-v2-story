import asyncio, sys, os
from playwright.async_api import async_playwright
R=sys.argv[1]; MODE=sys.argv[2] if len(sys.argv)>2 else 'd'; ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
URL=os.environ.get('TWIGA_URL','http://localhost:8771/')+('?review=1' if 'review' in R else '')
O=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+f'/shots/{R}/'; os.makedirs(O,exist_ok=True)
# (name, kind, selector, value)  kind: top=element top + v*vh ; pin = pin trigger containing selector at progress v
D=[('01-hero','y',None,0),('02-belief','top','.belief',0),('03-collage','top','.collage',.55),
 ('04-question-a','pin','.question__stage',.02),('04-question-b','pin','.question__stage',.42),('04-question-c','pin','.question__stage',.8),
 ('05-source','top','.source',0.0),('05-source-drawer','drawer','.source',0.0),
 ('06-scene-a','pin','.scenes__stage',.16),('06-scene-b','pin','.scenes__stage',.43),('06-scene-c','pin','.scenes__stage',.69),('06-scene-d','pin','.scenes__stage',.96),
 ('07-breather','top','.breather',0),('08-work-a','top','.work__row',0.0),('08-work-b','top','.work__row--flip',0.0),
 ('09-limits','top','.limits',0.0),('10-practice','top','.practice',0.0),
 ('11-before-head','top','#ch05',0.05),('11-before-media','top','#ch05 .chap__media',-.25),('11-before-dark','top','#ch05 + .dark',.45),
 ('12-during-head','top','#ch06',0.05),('12-during-media','top','#ch06 .chap__media',-.25),('12-during-dark','top','#ch06 + .dark',.45),
 ('13-after-head','top','#ch07',0.05),('13-after-media','top','#ch07 .chap__media',-.25),('13-after-dark','top','#ch07 + .dark',.45),
 ('14-meeting','top','.meeting',0.05),('14-meeting-b','top','.meeting__grid',-.2),('15-quote','top','.quote',.45),
 ('16-footer','top','.foot',0.0),('16-footer-end','end',None,0),('00-menu','menu','.limits',0)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome')
        if MODE=='d': ctx=await b.new_context(viewport={'width':1440,'height':900})
        else: ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(3500)
        cur=0
        async def scroll_to(y):
            nonlocal cur
            step=300 if y>cur else -300
            for t in range(int(cur),int(y),step):
                await pg.evaluate(f'TW.lenis?TW.lenis.scrollTo({t},{{immediate:true}}):scrollTo(0,{t})'); await pg.wait_for_timeout(25)
            await pg.evaluate(f'TW.lenis?TW.lenis.scrollTo({y},{{immediate:true}}):scrollTo(0,{y})'); cur=y
        for name,kind,sel,v in D:
            if ONLY and not any(name.startswith(o) for o in ONLY): continue
            if kind=='y': y=v
            elif kind=='end': y=await pg.evaluate('document.documentElement.scrollHeight-innerHeight')
            elif kind=='pin':
                y=await pg.evaluate('''([s,v])=>{const el=document.querySelector(s);const st=ScrollTrigger.getAll().find(t=>t.pin===el);return st?st.start+(st.end-st.start)*v:el.getBoundingClientRect().top+scrollY}''',[sel,v])
            else:
                y=await pg.evaluate('''([s,v])=>{const el=document.querySelector(s);return el.getBoundingClientRect().top+scrollY+v*innerHeight}''',[sel,v])
            await scroll_to(max(0,int(y)))
            await pg.wait_for_timeout(1800)
            if kind=='drawer':
                await pg.click('.source__btn'); await pg.wait_for_timeout(1100)
            if kind=='menu':
                await pg.click('.top__menu'); await pg.wait_for_timeout(800)
            await pg.screenshot(path=O+f'{MODE}-{name}.png')
            if kind=='drawer': await pg.keyboard.press('Escape'); await pg.wait_for_timeout(800)
            if kind=='menu': await pg.keyboard.press('Escape')
        print('errors',errs)
        await b.close()
asyncio.run(main())
