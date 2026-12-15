"""Regenerate site/ from src/ and shared/: pages, then only the media and logos they reference."""
import os, re, shutil, subprocess, sys

H = os.path.dirname(os.path.abspath(__file__))
S = H + '/site'
A = S + '/assets'

def read(path):
    with open(path, encoding='utf-8') as f: return f.read()

def copy_used(kind, pages):
    """Copy shared/<kind>/ files the pages reference; for media, also the .webp/.jpg twins of each name."""
    used = set()
    for html in pages: used |= set(re.findall(rf'assets/{kind}/([\w.-]+)', html))
    stems = {u.rsplit('.', 1)[0] for u in used}
    os.makedirs(A + '/' + kind)
    for f in os.listdir(H + '/shared/' + kind):
        if f in used or (kind == 'media' and f.endswith(('.webp', '.jpg')) and f.rsplit('.', 1)[0] in stems):
            shutil.copy(H + '/shared/' + kind + '/' + f, A + '/' + kind + '/')

subprocess.run([sys.executable, H + '/src/gen.py'], check=True)
PAGES = {'index.html': 'page.html', 'sw/index.html': 'sw.html', 'gaps/index.html': 'gaps.html', 'sw/gaps/index.html': 'sw-gaps.html'}
pages = [read(H + '/src/' + src) for src in PAGES.values()]

if os.path.exists(A): shutil.rmtree(A)
os.makedirs(A)
for d in ['css', 'js', 'vendor', 'fonts']: shutil.copytree(H + '/shared/' + d, A + '/' + d)
copy_used('logos', pages)
copy_used('media', pages)

for out, src in PAGES.items():
    os.makedirs(os.path.dirname(S + '/' + out), exist_ok=True)
    shutil.copy(H + '/src/' + src, S + '/' + out)
for d in [H + '/shared/seo', H + '/src/root']:
    for f in os.listdir(d): shutil.copy(d + '/' + f, S + '/' + f)

tot = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(S) for f in fs)
print('site built', len(os.listdir(A + '/media')), 'media files', round(tot / 1e6, 2), 'MB')
