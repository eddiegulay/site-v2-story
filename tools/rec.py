import asyncio, glob, os, shutil, sys, json
from playwright.async_api import async_playwright
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/presentation/'
FPS_JS='''window.__ft=[];(function f(t){window.__ft.push(t);requestAnimationFrame(f)})(performance.now());'''
async def main(which):
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required'])
        VD=f'/tmp/v3rec-{which}'; shutil.rmtree(VD,ignore_errors=True)
        if which=='d':
            ctx=await b.new_context(viewport={'width':1440,'height':900},record_video_dir=VD,record_video_size={'width':1440,'height':900})
        else:
            ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,record_video_dir=VD,record_video_size={'width':780,'height':1688})
        pg=await ctx.new_page(); await pg.goto(os.environ.get('TWIGA_URL','http://localhost:8771/')); await pg.wait_for_timeout(4200)
        H=await pg.evaluate('document.documentElement.scrollHeight-innerHeight')
        await pg.evaluate(FPS_JS)
        if which=='d':
            await pg.mouse.move(720,450)
            steps=int(sys.argv[2]) if len(sys.argv)>2 else 600; dy=H/steps/0.9*1.03; acc=0
            for i in range(steps):
                acc+=dy; d=int(acc); acc-=d
                await pg.mouse.wheel(0,d); await pg.wait_for_timeout(42)
            await pg.wait_for_timeout(2500)
        else:
            await pg.evaluate('''new Promise(function(res){var H=document.documentElement.scrollHeight-innerHeight, T=54000, t0=performance.now();
              (function f(t){var k=Math.min(1,(t-t0)/T); window.scrollTo(0,H*k); if(k<1) requestAnimationFrame(f); else res();})(t0);})''')
            await pg.wait_for_timeout(2000)
        ft=await pg.evaluate('window.__ft')
        d=[ft[i+1]-ft[i] for i in range(len(ft)-1)]
        d.sort(); n=len(d)
        stats=dict(frames=n,avg_fps=round(1000/(sum(d)/n),1),p50_ms=round(d[n//2],1),p95_ms=round(d[int(n*.95)],1),p99_ms=round(d[int(n*.99)],1),over_33ms=sum(1 for x in d if x>33.4),over_50ms=sum(1 for x in d if x>50))
        print(json.dumps(stats))
        json.dump(stats,open(P+f'fps-{which}.json','w'))
        await ctx.close(); await b.close()
        v=glob.glob(VD+'/*.webm')[0]
        out=P+('scroll-desktop-1440.mp4' if which=='d' else 'scroll-mobile-390.mp4')
        os.system(f'ffmpeg -v error -y -ss 0.6 -i {v} -vf fps=30,format=yuv420p -c:v libx264 -crf 22 -preset slow -movflags +faststart {out}')
        os.system(f'ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 {out}')
asyncio.run(main(sys.argv[1]))
