import os
import asyncio, sys, io
from playwright.async_api import async_playwright
from PIL import Image
MODE=sys.argv[1]; OUT=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome')
        if MODE=='d': ctx=await b.new_context(viewport={'width':1440,'height':900}); scale=1
        else: ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True); scale=2
        pg=await ctx.new_page(); await pg.goto(os.environ.get('TWIGA_URL','http://localhost:8771/'),wait_until='networkidle'); await pg.wait_for_timeout(3500)
        go=lambda y: pg.evaluate(f'TW.lenis?TW.lenis.scrollTo({y},{{immediate:true}}):scrollTo(0,{y})')
        H=await pg.evaluate('document.documentElement.scrollHeight'); vh=await pg.evaluate('innerHeight')
        for y in range(0,H,350): await go(y); await pg.wait_for_timeout(50)
        await pg.wait_for_timeout(800)
        # finish every scrubbed / once animation that is not a pin, keep pins and colour triggers live
        await pg.evaluate('''ScrollTrigger.getAll().forEach(function(st){ if(!st.pin){ if(st.animation) st.animation.progress(1); st.kill(false); } });document.documentElement.classList.remove('tone-dark','past-hero')''')
        await pg.add_style_tag(content='.dark,.foot{background:#141412!important;--fg:#F7F3EB;--fg-2:#A39C8F;--rule:rgba(243,238,228,.24);color:#F7F3EB} .collage__sticky,.dark__txt,.quote__c{position:relative!important} .collage__sticky{position:absolute!important;inset:0;height:100%!important} .quote__c{height:190vh!important} body{transition:none!important}')
        await pg.evaluate('ScrollTrigger.refresh()'); await pg.wait_for_timeout(600)
        
        pins=await pg.evaluate('ScrollTrigger.getAll().filter(s=>s.pin).map(s=>[Math.round(s.start),Math.round(s.end),s.pin.className]).sort((a,b)=>a[0]-b[0])')
        H=await pg.evaluate('document.documentElement.scrollHeight'); maxs=H-vh
        print('pins',pins,'H',H)
        parts=[]
        async def shot(y,top=0,h=None):
            await go(y); await pg.wait_for_timeout(1100)
            im=Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')
            h=vh if h is None else h
            parts.append(im.crop((0,int(top*scale),im.width,int((top+h)*scale))))
            if len(parts)==1: await pg.add_style_tag(content='.top,.wapill,.rail{visibility:hidden!important}')
            if len(parts)==1: await pg.evaluate("document.documentElement.classList.add('past-hero')")
        frames={'question__stage':[0.42],'scenes__stage':[0.16,0.43,0.69,0.96]}
        seg_start=0
        for (s,e,cls) in pins+[[maxs+vh,maxs+vh,'END']]:
            # normal flow content between seg_start and s
            y=seg_start
            while y < s:
                if y+vh<=s: await shot(y)
                else:
                    if y<=maxs: await shot(y,0,s-y)
                    else: await shot(maxs, y-maxs, s-y)
                y+=vh
            if cls=='END': break
            key=[k for k in frames if k in cls][0]
            for f in frames[key]: await shot(int(s+(e-s)*f))
            seg_start=e+vh
        W=parts[0].width; tot=sum(p.height for p in parts)
        out=Image.new('RGB',(W,tot)); yy=0
        for p_ in parts: out.paste(p_,(0,yy)); yy+=p_.height
        out.save(OUT); print(OUT,out.size,len(parts),'slices')
        await b.close()
asyncio.run(main())
