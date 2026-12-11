import json, math, os, re
H=os.path.dirname(os.path.abspath(__file__))
def read(path):
    with open(path,encoding='utf-8') as f: return f.read()
def write(path, text):
    with open(path,'w',encoding='utf-8') as f: f.write(text)
S=json.loads(read(H+'/sizes.json'))
WA='https://wa.me/255743464912?text=Hi'
GH='https://github.com/Tanzania-AI-Community/twiga'
SITE='https://twiga.ai.or.tz'
MARK=read(H+'/../shared/logos/mark-symbol.svgfrag')
LASTMOD='2026-12-03'
ON=' class="on"'

def pic(n, cls='', alt='', eager=False):
    w,h=S[n]; ld='eager' if eager else 'lazy'
    return (f'<picture class="{cls}"><source type="image/webp" srcset="assets/media/{n}.webp">'
            f'<img src="assets/media/{n}.jpg" width="{w}" height="{h}" alt="{alt}" loading="{ld}" decoding="async"></picture>')

def ph(kind, text):
    return f'<span class="ph" data-ph="{kind}">[{kind}: {text}]</span>'

def wa_pill(label='Send Hi on WhatsApp'):
    return f'<a class="pill pill--red" href="{WA}" target="_blank" rel="noopener">{label}</a>'

CH=[('01','The belief'),('02','The gaps'),('03','What Twiga is'),('04','The film'),('05','Join')]

def label(n, text=''):
    t=f'<span class="lbl__t">{text}</span>' if text else ''
    return f'<p class="lbl"><span class="lbl__n">[{n}]</span>{t}</p>'

def hpic(n, widths, cls='', alt='', sizes='100vw', eager=False):
    w,h=S[f'{n}-{widths[-1]}']; ld='eager' if eager else 'lazy'
    ss=lambda ext: ', '.join(f'assets/media/{n}-{W}.{ext} {W}w' for W in widths)
    return (f'<picture class="{cls}"><source type="image/webp" srcset="{ss("webp")}" sizes="{sizes}">'
            f'<img src="assets/media/{n}-{widths[0]}.jpg" srcset="{ss("jpg")}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" loading="{ld}" decoding="async"></picture>')

def tag(t): return f'<span class="tag">{t}</span>'

def ann_ring(): return '<svg class="ann" viewBox="0 0 400 400" aria-hidden="true"><circle class="viz__ring" pathLength="1" cx="200" cy="200" r="150"/><circle class="viz__dot viz__mv" cx="200" cy="50" r="8"/></svg>'
def ann_box(): return '<svg class="ann" viewBox="0 0 400 400" aria-hidden="true"><rect class="viz__ring" pathLength="1" x="90" y="70" width="220" height="260"/><circle class="viz__dot" cx="90" cy="70" r="7"/><circle class="viz__dot" cx="310" cy="330" r="7"/></svg>'

# ---------- sections ----------
hero=f'''
<section class="hero" id="top" data-ch="0">
  <div class="hero__stage">
    <div class="hero__video"><video muted loop playsinline preload="none" poster="assets/media/hero-teach-poster.jpg" aria-label="A teacher teaching and talking with students in a Tanzanian secondary classroom"><source media="(max-width:760px)" data-src="assets/media/hero-teach-720.mp4" type="video/mp4"><source data-src="assets/media/hero-teach-1280.mp4" type="video/mp4"></video></div>
    <div class="hero__peep" aria-hidden="true">{"".join(f'<img src="assets/media/o-{n}.jpg" width="240" height="320" alt=""{ON if i==0 else ""} decoding="async">' for i,n in enumerate([6,1,3,5,4,2]))}</div>
    <div class="hero__veil" aria-hidden="true"></div>
    <div class="hero__head">
      <p class="hero__q">What does a teacher need beside them?</p>
      <h1 class="hero__t" aria-label="Every teacher deserves a companion">
        <span class="ln"><span>Every <em>teacher</em></span></span>
        <span class="ln"><span>deserves a</span></span>
        <span class="ln"><span>c<span class="hero__o">o</span>mpanion</span></span>
      </h1>
      <p class="hero__sub">Twiga is a teaching companion for Tanzania&rsquo;s secondary school teachers, on WhatsApp.</p>
    </div>
    <div class="hero__belief">
      <p class="lbl"><span class="lbl__t">What we believe</span></p>
      <h2 class="hero__bt">Teachers shape everything that comes after them.</h2>
      <p class="hero__bp">Twiga starts from a simple belief. A skilled teacher, given the right support at the right moment, can do extraordinary things for a classroom. So we built a companion that stays beside Tanzania&rsquo;s teachers.</p>
    </div>
  </div>
  <div class="hero__mark" id="ch01" data-ch="1" data-tone="dark"></div>
</section>
'''

def ring_net():
    s='<svg class="ann ann--net" viewBox="0 0 400 400" aria-hidden="true">'
    pts=[(200+150*math.cos(a),200+150*math.sin(a)) for a in [i*2*math.pi/9-math.pi/2 for i in range(9)]]
    for x,y in pts: s+=f'<line class="viz__ln" pathLength="1" x1="200" y1="200" x2="{x:.1f}" y2="{y:.1f}"/>'
    for x,y in pts: s+=f'<circle class="viz__dot" cx="{x:.1f}" cy="{y:.1f}" r="6"/>'
    s+='<circle class="viz__hub" cx="200" cy="200" r="16"/></svg>'; return s
def ring_half():
    return ('<svg class="ann" viewBox="0 0 400 400" aria-hidden="true"><path class="viz__ring" pathLength="1" d="M50 200 A150 150 0 0 1 350 200"/>'
            '<path class="viz__ring viz__ring--dim" pathLength="1" d="M350 200 A150 150 0 0 1 50 200"/>'
            '<circle class="viz__dot" cx="50" cy="200" r="8"/><circle class="viz__dot" cx="350" cy="200" r="8"/></svg>')

def rows(steps):
    out=''
    for i,st in enumerate(steps):
        out+=(f'<div class="row{" row--flip" if i%2 else ""}">'
              f'<figure class="row__photo shot" data-reveal>{st["img"]}{st["ann"]}{tag(st["tag"])}</figure>'
              f'<div class="row__txt" data-reveal>{st["txt"]}</div></div>')
    return f'<section class="rows" data-ch="2">{out}</section>'

def st_img(n, alt): return pic(n,'',alt)
def st_vid(n, alt): return f'<video muted loop playsinline preload="none" poster="assets/media/{n}.jpg" data-src="assets/media/{n}.mp4" aria-label="{alt}"></video>'
WB='https://documents1.worldbank.org/curated/en/099092523030514417/pdf/P1796070183df100c082d702966387de2ed.pdf'
def src_i(links,word):
    """the source sits behind a small i: shown on hover or focus, so the fact reads clean"""
    return f'<span class="srci"><button class="srci__b" type="button" aria-label="{word}">i</button><span class="srci__tip" role="tooltip">{word}: {links}</span></span>'
def prow(k,fact,help_,srcs,img,tagt,ann):
    src=', '.join(f'<a class="ul" href="{u}" target="_blank" rel="noopener">{n}</a>' for n,u in srcs)
    return dict(img=img,ann=ann,tag=tagt,txt=f'<p class="lbl"><span class="lbl__t">{k}</span></p><p class="row__t">{fact}{src_i(src,"Source")}</p><p class="row__p row__help">{help_}</p>')
scene_steps=[
 prow('Teachers','Maths and science teachers are <em>scarcest.</em>','A colleague in the pocket, for when there is no one else to ask.',[('World Bank, 2023',WB)],st_img('st-room','Adults seated at desks in a classroom, seen from behind'),'1 teacher',ring_net()),
 prow('Books','Up to <em>7 students</em> per book.','Walk into every lesson ready, from TIE textbook content.',[('World Bank, 2023',WB)],st_img('st-board','A chalkboard with a topic written on it'),'Books',ann_ring()),
 prow('Training','A new curriculum, <em>little time</em> to learn it.','It is not training. It helps a teacher prepare a topic.',[('World Bank, 2023',WB)],st_vid('c-board','A teacher writing on a chalkboard'),'Curriculum',ann_ring()),
 prow('Language','Kiswahili until Form 1, <em>then English.</em>','Twiga adapts to how each teacher talks, in their style and their language.',[('World Bank, 2023',WB)],st_img('t-handbag','A teacher holding a phone at a wooden desk'),'Your style, your language',ann_ring()),
 prow('Exams','Only <em>37 percent</em> left Form 4 with a good pass.','Close the loop with NECTA-style practice and marking schemes.',[('World Bank, 2023',WB)],st_img('st-books','Hands writing in an exercise book'),'Exams',ring_half()),
]
scenes=rows(scene_steps)


def gaps():
    return f'''
<section class="gaps gaps--door" id="ch02" data-ch="2">
  <div class="gaps__head"><h2 class="gaps__t" data-reveal>Further from town, <em>the gaps grow.</em></h2>
  <p class="gaps__p" data-reveal>A teacher&rsquo;s day is full anywhere. In rural and public schools, the support around it thins out too.</p></div>
</section>'''

CIT_LAB='https://www.thecitizen.co.tz/tanzania/news/national/lab-crisis-hits-40-percent-of-secondary-schools-threatening-science-drive-5368628'
TIF='https://www.nbs.go.tz/uploads/statistics/documents/en-1751295876-2024_Tanzania_in_Figure_Engl.pdf'
facts_items=[('128,696','secondary school teachers live a day like this'),
('3.3<small>million</small>','students in Forms 1 to 6 learn from them'),
('6,269','secondary schools across Tanzania Mainland')]
facts_li=''.join(f'<li data-reveal><p class="facts__n">{n}</p><p class="facts__p">{t}</p></li>' for n,t in facts_items)
facts=f'''
<section class="facts" data-ch="2" data-tone="sand">
  <h3 class="facts__k" data-reveal>That is one teacher&rsquo;s day. <em>Now multiply it.</em></h3>
  <ul class="facts__l">{facts_li}</ul>
  <p class="facts__src" data-reveal>Tanzania Mainland, 2024, provisional. Source: Ministry of Education, Science and Technology, in NBS <a class="ul" href="{TIF}" target="_blank" rel="noopener">Tanzania in Figures 2024</a>.</p>
</section>'''

twiga=f'''
<section class="proofwrap" id="ch03" data-ch="3"><div class="proof">
  <div class="proof__bg panel"><video class="js-bgvid" muted loop playsinline preload="none" poster="assets/media/hero-poster.jpg" aria-label="A teacher typing a question to Twiga on WhatsApp in a classroom"><source media="(max-width:760px)" data-src="assets/media/hero-1080.mp4" type="video/mp4"><source data-src="assets/media/hero-1920.mp4" type="video/mp4"></video></div>
  <div class="proof__card" data-reveal>
    <p class="proof__t">Twiga answers from <span class="hl">Tanzania Institute of Education textbook content</span>.</p>
  </div>
</div></section>
<section class="pair pair--flip" data-ch="3">
  <figure class="pair__photo shot">{hpic('h-chat',(1000,1600),'','A Twiga WhatsApp chat on a teacher&rsquo;s phone with a classroom game for practising word stress','(max-width:760px) 90vw, 40vw')}{ann_box()}{tag('A class game, ready in seconds')}</figure>
  <div class="pair__txt">
    <p class="pair__p" data-reveal>Twiga is an AI teaching companion that lives inside WhatsApp, the app teachers already use, so there is nothing new to install. A teacher sends Hi and asks. Answers come from Tanzania Institute of Education textbook content, across the full secondary curriculum, Forms 1 to 6.</p>
    <ul class="pair__l" data-reveal><li>Walk into every lesson <em>ready.</em></li><li>A second pair of <em>hands.</em></li><li>Close the <em>loop.</em></li></ul>
    <p data-reveal>{wa_pill()}</p>
  </div>
</section>'''

film=f'''
<section class="filmwrap" id="ch04" data-ch="4" data-tone="dark" data-ts="top 8%" data-te="bottom 92%"><div class="film">
  <div class="panel" aria-hidden="true"></div>
  <div class="film__head">
    <p class="lbl"><span class="lbl__t">The film</span></p>
    <h2 class="film__t" data-reveal>Twiga in <em>three minutes.</em></h2>
    <p class="film__p" data-reveal>The story on this page, from the classroom to the code, in one short film.</p>
  </div>
  <figure class="film__frame" tabindex="-1">
    <video class="film__v" controls playsinline preload="none" poster="assets/media/pitch-poster.jpg" aria-label="Twiga film, 3 minutes 4 seconds"><source media="(max-width:900px)" src="assets/media/pitch-720.mp4" type="video/mp4"><source src="assets/media/pitch-1080.mp4" type="video/mp4"></video>
    <button class="film__play" aria-label="Play the film, 3 minutes 4 seconds"><span class="film__cta"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-play" d="M8 5.5v13l10.5-6.5z"/></svg>Play the film&ensp;3:04</span></button>
    <div class="fc"><button class="fc__pp" aria-label="Pause"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-play" d="M8 5.5v13l10.5-6.5z"/><path class="i-pause" d="M8 5.5v13M16 5.5v13"/></svg></button><span class="fc__t">0:00</span><div class="fc__bar" role="slider" tabindex="0" aria-label="Seek" aria-valuemin="0" aria-valuemax="184" aria-valuenow="0"><i class="fc__buf"></i><i class="fc__fill"></i></div><span class="fc__d">3:04</span><button class="fc__sp" aria-label="Playback speed">1&times;</button><button class="fc__mute" aria-label="Mute"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-snd" d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z"/><path class="i-on" d="M15.5 9.5a3.5 3.5 0 0 1 0 5M18 7a7 7 0 0 1 0 10"/><path class="i-off" d="M16 9.5l5 5M21 9.5l-5 5"/></svg></button><button class="fc__fs" aria-label="Full screen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg></button></div>
  </figure>
</div></section>'''

voice=f'''
<section class="voice" data-ch="4" data-tone="sand">
  <figure class="voice__photo shot">{hpic('v-panel',(1600,2400),alt="Panel at the Teaching Competence Competition for Tanzanian Teachers&rsquo; Digital Technology Application, University of Dar es Salaam, 28 August 2026.",sizes="(max-width:760px) 100vw, min(1200px, 88vw)")}</figure>
  <blockquote class="voice__q">
    <p class="voice__t" data-reveal>Where teaching skill meets the tools.</p>
    <p class="voice__who" data-reveal><b>Award ceremony</b>University of Dar es Salaam, 28 August 2026</p>
  </blockquote>
</section>'''


# Card photos (3 different teachers, cropped from school-visit / teaching footage):
#   tv-lab    — Rukia Butenge at a lab desk with Twiga on her phone (4K frame at 12.5s of twiga-shot-1.mp4, 18 Jul 2026, Kijitonyama).
#   tv-civics — teacher in a green circle-print dress using a phone beside a Civics Form One book (frame from SV-004 / PXL_20260522_083331204, 22 May 2026 workshop).
#   tv-board  — teacher in a brown print dress with a phone, chalkboard behind (crop from SV-002 / PXL_20260522_082501597-frame-0033, 22 May 2026 workshop).
# Quotes remain invented placeholders. Photo alts describe the shot, not the placeholder name.
# PLACEHOLDER teacher testimonials for layout review only.
# Invented quotes, no names (kept general on purpose). When the real quotes arrive, replace this list
# (2 or 3 entries) and set PLACEHOLDER_TEACHER_QUOTES=False.
# Do not merge to main until approved.
PLACEHOLDER_TEACHER_QUOTES=True
TEACHER_QUOTES=[
    dict(photo='tv-lab', pos='55% 80%',
         en=dict(quote='I asked Twiga to turn an English comprehension passage into a fun game. My students understood the passage while they played.',
                 role='English teacher, Form 1',
                 alt='A teacher using Twiga on a phone at a computer desk, with a textbook beside her'),
         sw=dict(quote='Nilimwomba Twiga ageuze kifungu cha ufahamu wa Kiingereza kuwa mchezo wa kufurahisha. Wanafunzi wangu walikielewa kifungu huku wakicheza.',
                 role='Mwalimu wa Kiingereza, Kidato cha 1',
                 alt='Mwalimu akitumia Twiga kwenye simu, kwenye meza ya kompyuta, kando ya kitabu')),
    dict(photo='tv-civics', pos='55% 35%',
         en=dict(quote='I asked for another way to explain a topic my class was stuck on. Twiga gave me a second approach I could take into the room.',
                 role='Mathematics teacher, Form 4',
                 alt='A teacher using a phone at a classroom desk, with a Civics Form One textbook on the chair'),
         sw=dict(quote='Niliomba njia nyingine ya kueleza mada ambayo darasa lilikuwa limekwama. Twiga alinipa njia ya pili nilioweza kuipeleka darasani.',
                 role='Mwalimu wa Hisabati, Kidato cha 4',
                 alt='Mwalimu akitumia simu mezani darasani, kando ya kitabu cha Civics cha Kidato cha 1')),
    dict(photo='tv-board', pos='28% 48%',
         en=dict(quote='I asked for a short class activity for the period. It was ready on WhatsApp before I left my desk.',
                 role='English teacher, Form 1',
                 alt='A teacher sitting at a classroom desk with a phone, a chalkboard behind her'),
         sw=dict(quote='Niliomba zoezi fupi la darasani kwa kipindi hicho. Lilikuwa tayari kwenye WhatsApp kabla sijaondoka mezani.',
                 role='Mwalimu wa Kiingereza, Kidato cha 1',
                 alt='Mwalimu ameketi mezani darasani na simu, ubaoni nyuma yake')),
]
TV_HEAD={'en':('Teachers, in their own words','From the people who <em>use&nbsp;it.</em>'),
         'sw':('Walimu, kwa maneno yao','Kutoka kwa walimu <em>wenyewe.</em>')}
TV_UND='<svg class="tv__und" viewBox="0 0 80 8" aria-hidden="true"><path d="M1.2 5.4c11.8-3.6 22.4 2.1 34.2.1 11.6-2 23.8 1.8 43.4-2.6"/></svg>'
def tvoices(lang='en'):
    if not TEACHER_QUOTES: return ''
    cards=[]
    for i,q in enumerate(TEACHER_QUOTES,1):
        t=q[lang]
        cards.append(
            f'<figure class="tv" data-reveal>'
            f'<div class="tv__card tv--{i}">'
            f'<span class="tv__tape" aria-hidden="true"></span>'
            f'<div class="tv__ph" style="--pos:{q["pos"]}">{pic(q["photo"],"",t["alt"])}</div>'
            f'<blockquote class="tv__b"><span class="tv__mark" aria-hidden="true">&ldquo;</span>'
            f'<p class="tv__q">{t["quote"]}</p></blockquote>'
            f'<figcaption class="tv__who"><b>{t["role"]}</b>{TV_UND}</figcaption>'
            f'</div></figure>')
    note='\n<!-- PLACEHOLDER teacher testimonials: invented for layout review. Replace with real quotes. Do not ship to main until approved. -->\n' if PLACEHOLDER_TEACHER_QUOTES else ''
    lbl,title=TV_HEAD[lang]
    html=(f'{note}<section class="tvoices" data-ch="3" data-tone="sand">'
          f'<div class="tvoices__head"><p class="lbl"><span class="lbl__t">{lbl}</span></p>'
          f'<h2 class="tvoices__t" data-reveal>{title}</h2></div>'
          f'<div class="tvoices__row">{"".join(cards)}</div></section>')
    return sw_media(html) if lang=='sw' else html

FAQ_EN=('Twiga, <em>in short.</em>',[
 ('What is Twiga?','Twiga is a free AI teaching assistant that works inside WhatsApp. It helps secondary school teachers in Tanzania prepare lessons from the TIE syllabus, explain hard ideas in new ways, and make practice questions and marking schemes for revision.'),
 ('Who is it for?',f'Teachers in Tanzanian secondary schools. Twiga is free for all Tanzanian teachers and is in beta.'),
 ('How do I start?',f'Send Hi to <a href="{WA}" target="_blank" rel="noopener">+255 743 464 912</a> on WhatsApp and answer three questions: your name, your school and the subjects you teach. Then ask Twiga anything, the way you would text a colleague. There is no new app to install.'),
 ('Is it always right?','No AI is. Twiga draws on the TIE textbooks and shows the sources it used, so you can check an answer before you take it into class.'),
 ('Who builds it?',f'Tanzania AI Community in Dar es Salaam, with KTH AI Society and open-source contributors. The code is open on <a href="{GH}" target="_blank" rel="noopener">GitHub</a>. Twiga won a Meta Llama Impact Grant in 2024.')])
FAQ_SW=('Twiga, <em>kwa ufupi.</em>',[
 ('Twiga ni nini?','Twiga ni msaidizi wa ufundishaji wa akili bandia (AI) anayepatikana bure kwenye WhatsApp. Anawasaidia walimu wa sekondari Tanzania kuandaa masomo kwa mtaala wa TET, kueleza mada ngumu kwa njia mpya, na kutunga maswali ya mazoezi na miongozo ya kusahihisha kwa ajili ya marudio.'),
 ('Ni kwa ajili ya nani?',f'Walimu wa shule za sekondari Tanzania. Twiga ni bure kwa walimu wote wa Tanzania, na kwa sasa yuko katika hatua ya majaribio (beta).'),
 ('Nianzeje?',f'Tuma ujumbe &ldquo;Hi&rdquo; kwenda <a href="{WA}" target="_blank" rel="noopener">+255 743 464 912</a> kwenye WhatsApp, kisha jibu maswali matatu: jina lako, shule yako na masomo unayofundisha. Baada ya hapo muulize Twiga chochote, kama unavyomtumia ujumbe mwalimu mwenzako. Hakuna programu mpya ya kusakinisha.'),
 ('Je, yuko sahihi kila wakati?','Hakuna AI iliyo sahihi kila wakati. Twiga anatumia vitabu vya kiada vya TET na anaonyesha vyanzo alivyotumia, ili uweze kuhakiki jibu kabla ya kulipeleka darasani.'),
 ('Nani anamjenga Twiga?',f'Tanzania AI Community ya Dar es Salaam, pamoja na KTH AI Society na wachangiaji wa programu huria. Msimbo wake uko wazi kwenye <a href="{GH}" target="_blank" rel="noopener">GitHub</a>. Twiga alishinda ruzuku ya Meta Llama Impact Grant mwaka 2024.')])
def faq(f, lbl='Questions teachers ask'):
    t,items=f
    li=''.join(f'<div class="faq__i"><h3 class="faq__q">{q}</h3><p class="faq__a">{a}</p></div>' for q,a in items)
    return f'''
<section class="faq" id="faq" data-ch="5">
  <div><p class="lbl"><span class="lbl__t">{lbl}</span></p><h2 class="faq__t">{t}</h2></div>
  <div class="faq__l">{li}</div>
</section>'''

quote=f'''
<section class="quote" id="ch05" data-ch="5">
  <blockquote class="quote__c">
    <p class="quote__t" aria-label="Support one teacher, and you reach every student they will ever teach.">
      <span class="ln"><span>Support one <em>teacher</em>,</span></span><span class="ln"><span>and you reach</span></span><span class="ln"><span>every <em>student</em></span></span><span class="ln"><span>they will ever teach.</span></span>
    </p>
  </blockquote>
</section>'''

joins=[('Teachers','Send Hi on WhatsApp',WA,'+255 743 464 912. No new app to install.',''),
('Partners and companies','Support Twiga',SITE,'Help more teachers get a companion.',ph('CONTACT','partnerships email or form')),
('Developers','Contribute on GitHub',GH,'Python, MIT licence. Issues welcome.',''),
('Schools and communities','Bring Twiga to your school',SITE,'Set your teachers up together.',ph('LINK','school sign-up page'))]
CREDITS=[('Partners',[('tie.png',451,553,'Tanzania Institute of Education','TIE, curriculum partner, MOU signed','https://www.tie.go.tz/'),
              ('tib-ink.png',580,189,'TIB, Leibniz Information Centre for Science and Technology','TIB, research partner, MOU signed','https://www.tib.eu/en/'),
              ('aaltoai-ink.png',760,170,'Aalto AI Society','Aalto AI Society, development partner','https://www.aaltoai.com/')]),
 ('Supported by',[('meta-ink.png',230,178,'Meta','Meta, Llama Impact Grant 2024','https://www.meta.com/'),
                  ('neon-ink.png',466,244,'Neon','Neon, database infrastructure','https://neon.com/')]),
 ('Twiga is built by',[('taic-ink.png',720,182,'Tanzania AI Community','Tanzania AI Community, Dar es Salaam','https://ai.or.tz/'),
                               ('kthais-ink.png',720,143,'KTH AI Society','KTH AI Society, Stockholm','https://kthais.com/')])]
def credits(labels=None, root='', head='', ch=5):
    labels=labels or [k for k,_ in CREDITS]
    h=f'<h2 class="credits__h" data-reveal>{head}</h2>' if head else ''
    return f'<section class="credits{" credits--band" if head else ""}" data-ch="{ch}">{h}'+''.join(f'''
  <div class="credits__grp"><p class="credits__k">{k}</p><div class="credits__logos">{''.join(f'<a href="{u}" target="_blank" rel="noopener"><figure><img src="{root}assets/logos/{f}" width="{w}" height="{h}" alt="{alt}" loading="lazy"><figcaption>{cap}</figcaption></figure></a>' for f,w,h,alt,cap,u in L)}</div></div>''' for k,(_,L) in zip(labels,CREDITS))+'</section>'
footer=f'''
<footer class="footwrap" data-tone="dark" data-ts="bottom 104%" data-te="bottom top" data-ch="5" id="join"><div class="foot">
  <div class="panel" aria-hidden="true"></div>
  <div class="foot__top">
    <div class="foot__intro">
      <h2 class="foot__t">Join <em>Twiga.</em></h2>
      <p>Whoever you are, there is a way to stand with Tanzania&rsquo;s teachers.</p>
      <div class="foot__qr"><img src="assets/logos/qr-whatsapp.svg" width="96" height="96" alt="QR code that opens a WhatsApp chat with Twiga"><span>Scan to send Hi<br>on WhatsApp</span></div>
    </div>
    <ul class="foot__l">{''.join(f"""<li><p class="foot__k">{k}</p><a href="{u}" target="_blank" rel="noopener">{a}</a><p class="foot__p">{p}</p>{x}</li>""" for k,a,u,p,x in joins)}</ul>
  </div>
  <div class="foot__bar">
    <svg class="foot__mark" aria-hidden="true"><use href="#twiga-mark"/></svg>
    <p>&copy; 2026 Twiga. Open source under the MIT licence.</p>
    <p><a href="{GH}" target="_blank" rel="noopener">GitHub</a> <a href="{SITE}" target="_blank" rel="noopener">twiga.ai.or.tz</a> <a href="sw/" hreflang="sw" lang="sw">Kiswahili</a></p>
    <a href="#top" class="foot__top-link">Back to top</a>
  </div>
</div></footer>'''

chrome=f'''
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{MARK}</svg>
<div class="grain" aria-hidden="true"></div>
<div class="loader" aria-hidden="true"></div>
<header class="top">
  <div class="top__bar">
    <nav class="top__side top__side--l" aria-label="Twiga community"><a href="https://ai.or.tz/" target="_blank" rel="noopener">Tanzania AI Community</a></nav>
    <a class="top__brand" href="#top" aria-label="Twiga, back to top"><svg class="top__mark" aria-hidden="true"><use href="#twiga-mark"/></svg><span>Twiga</span></a>
    <nav class="top__side top__side--r" aria-label="Join Twiga"><a href="{WA}" target="_blank" rel="noopener">Join on WhatsApp</a><a href="{GH}" target="_blank" rel="noopener">GitHub</a></nav>
  </div>
</header>
<nav class="rail" aria-label="Chapter progress">{''.join(f'<a href="#ch{n}" aria-label="Chapter {n}: {t}"><i></i></a>' for n,t in CH)}<ol class="rail__pop" aria-hidden="true">{''.join(f'<li><a href="#ch{n}" tabindex="-1"><span>[{n}]</span>{t}</a></li>' for n,t in CH)}</ol></nav>
<a class="wapill" href="{WA}" target="_blank" rel="noopener" aria-label="Send Hi to Twiga on WhatsApp"><span class="wapill__cta">Send Hi on WhatsApp</span></a>'''

DESC={'en':'A free AI teaching assistant on WhatsApp for Tanzania\'s secondary school teachers. Plan lessons from the TIE syllabus, in English or Kiswahili.',
      'sw':'Msaidizi wa ufundishaji wa AI, bure kwenye WhatsApp, kwa walimu wa sekondari Tanzania. Andaa masomo kwa mtaala wa TET, kwa Kiswahili au Kiingereza.'}
TITLE={'en':'Twiga: AI teaching assistant for Tanzanian teachers, on WhatsApp',
       'sw':'Twiga: msaidizi wa AI kwa walimu wa Tanzania, kwenye WhatsApp'}
URL={'en':SITE+'/','sw':SITE+'/sw/'}
OG_ALT='Every teacher deserves a companion. Twiga, a free AI teaching assistant for Tanzania\'s secondary school teachers, on WhatsApp.'
def jsonld(lang):
    org={'@type':'Organization','@id':SITE+'/#org','name':'Twiga','alternateName':['Twiga AI','Twiga Tanzania'],'url':SITE+'/',
         'logo':{'@type':'ImageObject','url':SITE+'/logo.png','width':512,'height':512},'image':SITE+'/og.jpg',
         'description':DESC['en'],'areaServed':{'@type':'Country','name':'Tanzania'},'knowsLanguage':['en','sw'],
         'parentOrganization':{'@type':'Organization','name':'Tanzania AI Community','url':'https://ai.or.tz/'},
         'funder':{'@type':'Organization','name':'Meta','url':'https://www.meta.com/'},'award':'Meta Llama Impact Grant 2024',
         'sameAs':[GH,'https://solve.mit.edu/solutions/95463','https://discord.com/invite/bCe2HfZY2C']}
    site={'@type':'WebSite','@id':SITE+'/#website','name':'Twiga','alternateName':'Twiga AI','url':SITE+'/','inLanguage':['en','sw'],'publisher':{'@id':SITE+'/#org'}}
    app={'@type':'SoftwareApplication','@id':SITE+'/#app','name':'Twiga','applicationCategory':'EducationalApplication','operatingSystem':'WhatsApp',
         'url':SITE+'/','description':DESC['en'],'isAccessibleForFree':True,'inLanguage':['en','sw'],
         'offers':{'@type':'Offer','price':'0','priceCurrency':'TZS'},'audience':{'@type':'EducationalAudience','educationalRole':'teacher'},
         'publisher':{'@id':SITE+'/#org'}}
    strip=lambda h:re.sub(r'<[^>]+>','',re.sub(r'<span class="ph".*?</span>','',h)).replace('&ldquo;','\u201c').replace('&rdquo;','\u201d').replace('&rsquo;','\u2019').strip()
    faqd={'@type':'FAQPage','@id':URL[lang]+'#faq','inLanguage':lang,'mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':strip(a)}} for q,a in (FAQ_EN if lang=='en' else FAQ_SW)[1]]}
    page={'@type':'WebPage','@id':URL[lang],'url':URL[lang],'name':TITLE[lang],'description':DESC[lang],'inLanguage':lang,'isPartOf':{'@id':SITE+'/#website'},'about':{'@id':SITE+'/#app'},'primaryImageOfPage':SITE+'/og.jpg'}
    g=[org,site,app,page,faqd] if lang=='en' else [page,faqd]
    return json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False).replace('</','<\\/')
def head(lang):
    return f'''<title>{TITLE[lang]}</title>
<meta name="description" content="{DESC[lang]}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{URL[lang]}">
<link rel="alternate" hreflang="en" href="{URL['en']}">
<link rel="alternate" hreflang="sw" href="{URL['sw']}">
<link rel="alternate" hreflang="x-default" href="{URL['en']}">
<meta name="theme-color" content="#FBF8F2">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Twiga">
<meta property="og:title" content="{TITLE[lang]}">
<meta property="og:description" content="{DESC[lang]}">
<meta property="og:url" content="{URL[lang]}">
<meta property="og:image" content="{SITE}/og.jpg">
<meta property="og:image:secure_url" content="{SITE}/og.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{OG_ALT}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE[lang]}">
<meta name="twitter:description" content="{DESC[lang]}">
<meta name="twitter:image" content="{SITE}/og.jpg">
<meta name="twitter:image:alt" content="{OG_ALT}">
<script type="application/ld+json">{jsonld(lang)}</script>
'''

page=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head("en")}
<link rel="preload" href="assets/fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
<script>(function(d){{d.className+=' js';if(/[?&]review=1/.test(location.search))d.className+=' review';try{{if(sessionStorage.getItem('tw-intro')||location.hash||matchMedia('(prefers-reduced-motion: reduce)').matches)return;sessionStorage.setItem('tw-intro','1')}}catch(e){{return}}d.className+=' intro';window.twSafe=setTimeout(function(){{if(d.classList.contains('intro')){{d.classList.remove('intro','intro-l');d.classList.add('loaded')}}}},4000)}})(document.documentElement);</script>
</head>
<body>
{chrome}
<main>
{hero}{gaps()}{facts}{scenes}{twiga}{tvoices()}{film}{voice}{credits(head='Working with Tanzania&rsquo;s curriculum institute, <em>backed by Meta.</em>',ch=4)}{faq(FAQ_EN)}{quote}
</main>
{footer}
<script src="assets/vendor/gsap.min.js" defer></script>
<script src="assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="assets/vendor/CustomEase.min.js" defer></script>
<script src="assets/js/site.js" defer></script>
</body>
</html>'''


# ---------- Swahili mirror of the same flow (static page: no scripts) ----------
def sw_media(h): return h.replace('assets/media/','../assets/media/')
def prow_sw(k,fact,help_,img,tagt,ann):
    return dict(img=sw_media(img),ann=ann,tag=tagt,txt=f'<p class="lbl"><span class="lbl__t">{k}</span></p><p class="row__t">{fact}{src_i(f'<a class="ul" href="{WB}" target="_blank" rel="noopener">World Bank, 2023</a>',"Chanzo")}</p><p class="row__p row__help">{help_}</p>')
sw_steps=[
 prow_sw('Walimu','Walimu wa hisabati na sayansi ndio <em>wachache zaidi.</em>','Mwenzako mfukoni, wakati hakuna mwingine wa kumuuliza.',st_img('st-room','Watu wazima wameketi kwenye madawati darasani, wakionekana kwa nyuma'),'Mwalimu 1',ring_net()),
 prow_sw('Vitabu','Hadi <em>wanafunzi 7</em> kwa kitabu kimoja.','Ingia kila kipindi ukiwa tayari, kwa maudhui ya vitabu vya TET.',st_img('st-board','Ubao wenye mada imeandikwa'),'Vitabu',ann_ring()),
 prow_sw('Mafunzo','Mtaala mpya, <em>muda mchache</em> wa kuujifunza.','Si mafunzo. Anamsaidia mwalimu kuandaa mada.','<picture><img src="assets/media/c-board.jpg" width="480" height="720" alt="Mwalimu akiandika ubaoni" loading="lazy"></picture>','Mtaala',ann_ring()),
 prow_sw('Lugha','Kiswahili hadi Kidato cha 1, <em>kisha Kiingereza.</em>','Twiga anaendana na jinsi kila mwalimu anavyozungumza, kwa mtindo na lugha yake.',st_img('t-handbag','Mwalimu ameshika simu mezani'),'Mtindo wako, lugha yako',ann_ring()),
 prow_sw('Mitihani','Asilimia <em>37 tu</em> walimaliza Kidato cha 4 kwa ufaulu mzuri.','Funga mzunguko kwa mazoezi ya mtindo wa NECTA na miongozo ya kusahihisha.',st_img('st-books','Mikono ikiandika kwenye daftari'),'Mitihani',ring_half()),
]
sw_rows=rows(sw_steps)
sw_gaps=f'''
<section class="gaps gaps--door" id="ch02">
  <div class="gaps__head"><h2 class="gaps__t">Mbali na mji, <em>mapengo yanakua.</em></h2>
  <p class="gaps__p">Siku ya mwalimu imejaa popote. Katika shule za vijijini na za umma, msaada unaomzunguka unapungua pia.</p></div>
</section>
<section class="facts">
  <h3 class="facts__k">Hiyo ni siku ya mwalimu mmoja. <em>Sasa izidishe.</em></h3>
  <ul class="facts__l"><li><p class="facts__n">128,696</p><p class="facts__p">walimu wa shule za sekondari wanaishi siku kama hii</p></li><li><p class="facts__n">3.3<small>milioni</small></p><p class="facts__p">wanafunzi wa Kidato cha 1 hadi 6 wanajifunza kutoka kwao</p></li><li><p class="facts__n">6,269</p><p class="facts__p">shule za sekondari Tanzania Bara</p></li></ul>
  <p class="facts__src">Tanzania Bara, 2024, takwimu za awali. Chanzo: Wizara ya Elimu, Sayansi na Teknolojia, katika NBS <a class="ul" href="{TIF}" target="_blank" rel="noopener">Tanzania in Figures 2024</a>.</p>
</section>'''

sw_proof='''
<section class="proofwrap"><div class="proof">
  <div class="proof__bg panel"><video muted loop playsinline autoplay preload="metadata" poster="../assets/media/hero-poster.jpg" aria-label="Mwalimu akiandika swali kwa Twiga kwenye WhatsApp darasani"><source media="(max-width:760px)" src="../assets/media/hero-1080.mp4" type="video/mp4"><source src="../assets/media/hero-1920.mp4" type="video/mp4"></video></div>
  <div class="proof__card">
    <p class="proof__t">Twiga anajibu kutoka kwenye maudhui ya vitabu vya <span class="hl">Taasisi ya Elimu Tanzania</span>.</p>
  </div>
</div></section>'''
sw_twiga=f'''
<section class="pair pair--flip" id="ch03">
  <figure class="pair__photo shot">{sw_media(hpic('h-chat',(1000,1600),'','Mazungumzo ya Twiga kwenye WhatsApp, kwenye simu ya mwalimu','(max-width:760px) 90vw, 40vw'))}{ann_box()}{tag('Mchezo wa darasani, kwa sekunde')}</figure>
  <div class="pair__txt">
    <p class="pair__t">Twiga anajibu kutoka kwenye maudhui ya vitabu vya <em>Taasisi ya Elimu Tanzania</em>.</p>
    <p class="pair__p">Twiga ni msaidizi wa ufundishaji wa AI anayeishi ndani ya WhatsApp, programu ambayo walimu tayari wanaitumia, kwa hiyo hakuna kitu kipya cha kusakinisha. Mwalimu anatuma Hi na kuuliza. Majibu yanatoka kwenye maudhui ya vitabu vya Taasisi ya Elimu Tanzania, katika mtaala mzima wa sekondari, Kidato cha 1 hadi 6.</p>
    <ul class="pair__l"><li>Ingia kila kipindi ukiwa <em>tayari.</em></li><li>Jozi ya pili ya <em>mikono.</em></li><li>Funga <em>mzunguko.</em></li></ul>
    <p>{wa_pill('Tuma Hi kwenye WhatsApp')}</p>
  </div>
</section>'''
sw_film='''
<section class="filmwrap" id="ch04"><div class="film">
  <div class="panel" aria-hidden="true"></div>
  <div class="film__head"><p class="lbl"><span class="lbl__t">Filamu</span></p><h2 class="film__t">Twiga kwa <em>dakika tatu.</em></h2>
  <p class="film__p">Hadithi ya ukurasa huu, kutoka darasani hadi kwenye msimbo, kwenye filamu moja fupi.</p></div>
  <figure class="film__frame"><video class="film__v" controls playsinline preload="none" poster="../assets/media/pitch-poster.jpg" aria-label="Filamu ya Twiga, dakika 3 na sekunde 4"><source media="(max-width:900px)" src="../assets/media/pitch-720.mp4" type="video/mp4"><source src="../assets/media/pitch-1080.mp4" type="video/mp4"></video></figure>
</div></section>'''
sw_voice=f'''
<section class="voice"><figure class="voice__photo shot">{sw_media(hpic('v-panel',(1600,2400),alt="Jopo kwenye Mashindano ya Umahiri wa Ufundishaji kwa Walimu wa Tanzania, Chuo Kikuu cha Dar es Salaam, 28 Agosti 2026.",sizes="(max-width:760px) 100vw, min(1200px, 88vw)"))}</figure>
  <blockquote class="voice__q"><p class="voice__t">Ambapo ujuzi wa kufundisha hukutana na zana.</p><p class="voice__who"><b>Hafla ya tuzo</b>Chuo Kikuu cha Dar es Salaam, 28 Agosti 2026</p></blockquote>
</section>'''
joins_sw=[('Walimu','Tuma Hi kwenye WhatsApp',WA,'+255 743 464 912. Hakuna programu mpya ya kusakinisha.'),
('Washirika na kampuni','Saidia Twiga',SITE,'Saidia walimu zaidi wapate msaidizi.'),
('Wasanidi programu','Changia kwenye GitHub',GH,'Python, leseni ya MIT. Maombi ya maboresho yanakaribishwa.'),
('Shule na jamii','Leta Twiga shuleni kwako',SITE,'Waandae walimu wako pamoja.')]
footer_sw=f'''
<footer class="footwrap" id="join"><div class="foot"><div class="foot__top"><div class="foot__intro">
  <h2 class="foot__t">Jiunge na <em>Twiga.</em></h2>
  <p>Msaidie mwalimu mmoja, nawe unawafikia kila mwanafunzi atakayewafundisha. Yeyote uliye, kuna njia ya kusimama na walimu wa Tanzania.</p>
  <div class="foot__qr"><img src="../assets/logos/qr-whatsapp.svg" width="96" height="96" alt="Msimbo wa QR unaofungua mazungumzo ya WhatsApp na Twiga"><span>Changanua kutuma Hi<br>kwenye WhatsApp</span></div></div>
  <ul class="foot__l">{''.join(f"""<li><p class="foot__k">{k}</p><a href="{u}" target="_blank" rel="noopener">{a}</a><p class="foot__p">{p}</p></li>""" for k,a,u,p in joins_sw)}</ul></div></div></footer>'''

sw_page=f'''<!doctype html>
<html lang="sw">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head("sw")}
<link rel="preload" href="../assets/fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/css/site.css">
</head>
<body class="sw">
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{MARK}</svg>
<header class="sw__top">
  <a class="sw__brand" href="./"><svg class="top__mark" aria-hidden="true"><use href="#twiga-mark"/></svg><span>Twiga</span></a>
  <a class="pill pill--line" href="../" hreflang="en" lang="en">English</a>
</header>
<main>
<section class="sw__hero">
  <p class="hero__q">Mwalimu anahitaji nini kando yake?</p>
  <h1 class="hero__t"><span class="ln"><span>Kila <em>mwalimu</em></span></span><span class="ln"><span>anastahili</span></span><span class="ln"><span>msaidizi</span></span></h1>
  <p class="hero__sub">Twiga ni msaidizi wa ufundishaji kwa walimu wa shule za sekondari Tanzania, kwenye WhatsApp. Ni bure.</p>
  <p>{wa_pill('Tuma Hi kwenye WhatsApp')}</p>
  <div class="sw__hero-vid"><video muted loop playsinline autoplay preload="metadata" poster="../assets/media/hero-teach-poster.jpg" aria-label="Mwalimu akifundisha na kuzungumza na wanafunzi darasani"><source media="(max-width:760px)" src="../assets/media/hero-teach-720.mp4" type="video/mp4"><source src="../assets/media/hero-teach-1280.mp4" type="video/mp4"></video></div>
</section>
{sw_gaps}{sw_rows}{sw_proof}{sw_twiga}{tvoices("sw")}{sw_film}{sw_voice}
{credits(['Washirika','Kwa msaada wa','Twiga anajengwa na'],'../',head='Tunafanya kazi na taasisi ya mtaala ya Tanzania, <em>tukiungwa mkono na Meta.</em>',ch=4)}
{faq(FAQ_SW,'Maswali ya walimu')}
{footer_sw}
</main>
<footer class="sw__foot"><p>&copy; 2026 Twiga. Programu huria chini ya leseni ya MIT.</p><p><a href="{GH}" target="_blank" rel="noopener">GitHub</a> <a href="../" hreflang="en" lang="en">English</a></p></footer>
</body>
</html>'''

root={'robots.txt':f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n',
 'sitemap.xml':'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+''.join(
   f'  <url><loc>{URL[l]}</loc><lastmod>{LASTMOD}</lastmod>'+''.join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{URL[a]}"/>' for a in ('en','sw'))+f'<xhtml:link rel="alternate" hreflang="x-default" href="{URL["en"]}"/></url>\n' for l in ('en','sw'))+
   ''.join(f'  <url><loc>{SITE}{p}</loc></url>\n' for p in ('/guide/teachers','/guide/developers'))+'</urlset>\n',
 'site.webmanifest':json.dumps({'name':'Twiga','short_name':'Twiga','description':DESC['en'],'start_url':'/','display':'browser','background_color':'#FBF8F2','theme_color':'#FBF8F2',
   'icons':[{'src':'/icon-192.png','sizes':'192x192','type':'image/png'},{'src':'/icon-512.png','sizes':'512x512','type':'image/png'}]},indent=1)+'\n'}

if __name__=='__main__':
    write(H+'/page.html',page)
    write(H+'/sw.html',sw_page)
    os.makedirs(H+'/root',exist_ok=True)
    for k,v in root.items(): write(H+'/root/'+k,v)
