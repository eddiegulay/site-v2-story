import shutil, os, subprocess
H=os.path.dirname(os.path.abspath(__file__))
subprocess.run(['python3',H+'/src/gen.py'],check=True)
S=H+'/site'; A=S+'/assets'
if os.path.exists(A): shutil.rmtree(A)
os.makedirs(A)
for d in ['css','js','vendor','fonts']: shutil.copytree(H+'/shared/'+d, A+'/'+d)
os.makedirs(A+'/logos'); [shutil.copy(H+'/shared/logos/'+f, A+'/logos/') for f in ['qr-whatsapp.svg','taic-ink.png','kthais-ink.png','meta-ink.png','neon-ink.png','aaltoai-ink.png','tib-ink.png']]
html=open(H+'/src/page.html').read()
os.makedirs(A+'/media')
import re
used=set(re.findall(r'assets/media/([\w.-]+)',html))|{'grain.png'}
for f in os.listdir(H+'/shared/media'):
    if f in used or (f.endswith(('.webp','.jpg')) and f.rsplit('.',1)[0] in {u.rsplit('.',1)[0] for u in used}):
        shutil.copy(H+'/shared/media/'+f, A+'/media/')
open(S+'/index.html','w').write(html)
os.makedirs(S+'/sw',exist_ok=True); shutil.copy(H+'/src/sw.html', S+'/sw/index.html')
for d in [H+'/shared/seo', H+'/src/root']:
    for f in os.listdir(d): shutil.copy(d+'/'+f, S+'/'+f)
tot=sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(S) for f in fs)
print('site built', len(os.listdir(A+'/media')), 'media files', round(tot/1e6,2),'MB')
