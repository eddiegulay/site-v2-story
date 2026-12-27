"""Render the share image, logo and icons into shared/seo/ (served at the site root).
`python3 tools/make_seo.py og` renders the share image only."""
import os, subprocess, sys, tempfile
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(H)
OUT = R + '/shared/seo'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
INK, WHITE, GOLD = '#14171A', '#FFFFFF', '#F2B33D'
os.makedirs(OUT, exist_ok=True)

mark = open(R + '/shared/logos/twiga-mark.svg').read()
def coloured(disc, ink):
    return mark.replace('class="lg-disc"', f'fill="{disc}"').replace('class="lg-ink"', f'fill="{ink}"')

def shot(html_path, w, h, png, *flags):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--allow-file-access-from-files', f'--window-size={w},{h}', f'--screenshot={png}',
                    '--virtual-time-budget=3000', *flags, 'file://' + html_path], check=True, capture_output=True)

tmp = tempfile.mkdtemp()

if sys.argv[1:] != ['og']:
    # browser tab icon (favicon.svg, favicon.ico): only the giraffe in its white circle, nothing behind it
    tab = coloured(WHITE, INK).replace('viewBox="0 0 1080 1080"', 'viewBox="40 40 1000 1000"', 1)
    open(OUT + '/favicon.svg', 'w').write(tab)
    tab_html = tmp + '/tab.html'
    open(tab_html, 'w').write('<html><body style="margin:0;background:transparent">' + tab.replace('<svg ', '<svg width=960 height=960 style="display:block" ', 1) + '</body></html>')
    shot(tab_html, 960, 1100, tmp + '/tab.png', '--default-background-color=00000000')
    Image.open(tmp + '/tab.png').convert('RGBA').crop((0, 0, 960, 960)).resize((48, 48), Image.LANCZOS).save(OUT + '/favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])

    # square logo and icons from one 1024 render (mark in its white circle on gold)
    icon_html = tmp + '/icon.html'
    open(icon_html, 'w').write(f'<html><body style="margin:0;background:{GOLD}"><div style="width:1024px;height:1024px;display:grid;place-items:center">'
                               f'<div style="width:900px;height:900px">{coloured(WHITE, INK).replace("<svg ", "<svg width=900 height=900 ", 1)}</div></div></body></html>')
    shot(icon_html, 1024, 1024, tmp + '/icon.png')
    big = Image.open(tmp + '/icon.png').convert('RGB').crop((0, 0, 1024, 1024))
    for name, size in [('logo.png', 512), ('icon-512.png', 512), ('icon-192.png', 192), ('apple-touch-icon.png', 180)]:
        big.resize((size, size), Image.LANCZOS).save(OUT + '/' + name, optimize=True)

# share image, 1200x630
shot(H + '/seo/og.html', 1200, 630, tmp + '/og.png')
Image.open(tmp + '/og.png').convert('RGB').crop((0, 0, 1200, 630)).save(OUT + '/og.jpg', quality=92, subsampling=0, optimize=True, progressive=True)

for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(OUT + '/' + f))
