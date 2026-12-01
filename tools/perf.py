import os
import asyncio, sys, json
from playwright.async_api import async_playwright
CSS=sys.argv[1] if len(sys.argv)>1 else ''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome')
        ctx=await b.new_context(viewport={'width':1440,'height':900}); pg=await ctx.new_page()
        await pg.goto(os.environ.get('TWIGA_URL','http://localhost:8771/')); await pg.wait_for_timeout(3500)
        if CSS: await pg.add_style_tag(content=CSS)
        H=await pg.evaluate('document.documentElement.scrollHeight-innerHeight')
        await pg.evaluate('window.__ft=[];(function f(t){window.__ft.push(t);requestAnimationFrame(f)})(performance.now());')
        await pg.mouse.move(720,450); steps=500; dy=H/steps; acc=0
        for i in range(steps):
            acc+=dy; d=int(acc); acc-=d; await pg.mouse.wheel(0,d); await pg.wait_for_timeout(42)
        ft=await pg.evaluate('window.__ft'); d=sorted(ft[i+1]-ft[i] for i in range(len(ft)-1)); n=len(d)
        print(CSS[:40] or 'baseline', dict(avg_fps=round(1000/(sum(d)/n),1),p95=round(d[int(n*.95)],1),over33=sum(1 for x in d if x>33.4),frames=n))
        await b.close()
asyncio.run(main())
