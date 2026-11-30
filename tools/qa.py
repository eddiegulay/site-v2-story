import asyncio, os
from playwright.async_api import async_playwright
O='/workspace/twiga/website-build/v3/shots/qa/'; os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome')
        for name,kw in [('reduced-d',dict(viewport={'width':1440,'height':900},reduced_motion='reduce')),('reduced-m',dict(viewport={'width':390,'height':844},reduced_motion='reduce',is_mobile=True,has_touch=True)),('nojs-d',dict(viewport={'width':1440,'height':900},java_script_enabled=False))]:
            ctx=await b.new_context(**kw); pg=await ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e: errs.append(str(e)))
            await pg.goto('http://localhost:8771/site/',wait_until='networkidle'); await pg.wait_for_timeout(1500)
            H=await pg.evaluate('document.documentElement.scrollHeight')
            for y in range(0,H,500): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(40)
            await pg.wait_for_timeout(800)
            await pg.screenshot(path=O+name+'.png',full_page=True)
            ow=await pg.evaluate('[document.documentElement.scrollWidth,innerWidth]')
            # elements wider than viewport
            wide=await pg.evaluate('''[...document.querySelectorAll("body *")].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1&&getComputedStyle(e).position!=="fixed"&&!e.closest(".question__field,.collage__field,.quote__photos,.dark__col,.drawer")&&r.width>0}).slice(0,8).map(e=>e.className+":"+Math.round(e.getBoundingClientRect().right))''')
            print(name,'H',H,'sw/iw',ow,'wide',wide,'errs',errs[:3]); await ctx.close()
        # review mode placeholders count
        ctx=await b.new_context(viewport={'width':1440,'height':900}); pg=await ctx.new_page()
        await pg.goto('http://localhost:8771/site/?review=1',wait_until='networkidle'); await pg.wait_for_timeout(1500)
        print('review ph visible',await pg.evaluate('[...document.querySelectorAll(".ph")].filter(e=>e.offsetParent!==null||getComputedStyle(e).display!=="none").length'), 'total',await pg.evaluate('document.querySelectorAll(".ph").length'))
        await pg.goto('http://localhost:8771/site/',wait_until='networkidle'); await pg.wait_for_timeout(1000)
        print('default ph visible',await pg.evaluate('[...document.querySelectorAll(".ph")].filter(e=>getComputedStyle(e).display!=="none").length'))
        await b.close()
asyncio.run(main())
# js default mode overflow at both sizes
async def js_overflow():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome')
        for name,kw in [('js-d',dict(viewport={'width':1440,'height':900})),('js-m',dict(viewport={'width':390,'height':844},is_mobile=True,has_touch=True))]:
            ctx=await b.new_context(**kw); pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
            await pg.goto('http://localhost:8771/site/',wait_until='networkidle'); await pg.wait_for_timeout(2500)
            H=await pg.evaluate('document.documentElement.scrollHeight'); mx=0
            for y in range(0,H,450):
                await pg.evaluate(f'TW.lenis?TW.lenis.scrollTo({y},{{immediate:true}}):scrollTo(0,{y})'); await pg.wait_for_timeout(30)
                mx=max(mx,await pg.evaluate('document.documentElement.scrollWidth'))
            print(name,'H',H,'max scrollWidth',mx,'errs',errs[:3]); await ctx.close()
        await b.close()
asyncio.run(js_overflow())
