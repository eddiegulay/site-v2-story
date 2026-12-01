"""Render the share image, logo and icons into shared/seo/ (served at the site root)."""
import os, subprocess, tempfile
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(H)
OUT = R + '/shared/seo'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
INK, CREAM = '#141412', '#F7F3EB'
os.makedirs(OUT, exist_ok=True)

mark = open(R + '/shared/logos/twiga-mark.svg').read()
def coloured(disc, ink):
    return mark.replace('class="lg-disc"', f'fill="{disc}"').replace('class="lg-ink"', f'fill="{ink}"')

def shot(html_path, w, h, png):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--allow-file-access-from-files', f'--window-size={w},{h}', f'--screenshot={png}',
                    '--virtual-time-budget=3000', 'file://' + html_path], check=True, capture_output=True)

# favicon.svg: the Twiga mark, ink giraffe on a cream disc
open(OUT + '/favicon.svg', 'w').write(coloured(CREAM, INK))

# square logo and icons from one 1024 render (mark on cream, small margin)
tmp = tempfile.mkdtemp()
icon_html = tmp + '/icon.html'
open(icon_html, 'w').write(f'<html><body style="margin:0;background:{CREAM}"><div style="width:1024px;height:1024px;display:grid;place-items:center">'
                           f'<div style="width:900px;height:900px">{coloured(CREAM, INK).replace("<svg ", "<svg width=900 height=900 ", 1)}</div></div></body></html>')
shot(icon_html, 1024, 1024, tmp + '/icon.png')
big = Image.open(tmp + '/icon.png').convert('RGB').crop((0, 0, 1024, 1024))
for name, size in [('logo.png', 512), ('icon-512.png', 512), ('icon-192.png', 192), ('apple-touch-icon.png', 180)]:
    big.resize((size, size), Image.LANCZOS).save(OUT + '/' + name, optimize=True)
big.resize((48, 48), Image.LANCZOS).save(OUT + '/favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])

# share image, 1200x630
og_src = open(H + '/seo/og.html').read().replace('MARK', coloured(CREAM, INK).replace('<svg ', '<svg width=46 height=46 ', 1))
og_html = H + '/seo/_og.html'
open(og_html, 'w').write(og_src)
shot(og_html, 1200, 630, tmp + '/og.png')
os.remove(og_html)
Image.open(tmp + '/og.png').convert('RGB').crop((0, 0, 1200, 630)).save(OUT + '/og.jpg', quality=84, optimize=True, progressive=True)

for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(OUT + '/' + f))
