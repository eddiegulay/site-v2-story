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
LASTMOD='2026-12-01'
ON=' class="on"'

def pic(n, cls='', alt='', eager=False):
    w,h=S[n]; ld='eager' if eager else 'lazy'
    return (f'<picture class="{cls}"><source type="image/webp" srcset="assets/media/{n}.webp">'
            f'<img src="assets/media/{n}.jpg" width="{w}" height="{h}" alt="{alt}" loading="{ld}" decoding="async"></picture>')

def ph(kind, text):
    return f'<span class="ph" data-ph="{kind}">[{kind}: {text}]</span>'

def wa_pill(label='Send Hi on WhatsApp'):
    return f'<a class="pill pill--red" href="{WA}" target="_blank" rel="noopener">{label}</a>'

CH=[('01','The belief'),('02','A teacher&rsquo;s day'),('03','What Twiga is'),('04','Before, during, after'),('05','Meeting the moment')]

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
    <div class="hero__video"><video muted loop playsinline preload="none" poster="assets/media/hero-poster.jpg" aria-label="A teacher typing a question to Twiga on WhatsApp in a classroom"><source media="(max-width:760px)" data-src="assets/media/hero-1080.mp4" type="video/mp4"><source data-src="assets/media/hero-1920.mp4" type="video/mp4"></video></div>
    <div class="hero__peep" aria-hidden="true">{"".join(f'<img src="assets/media/o-{n}.jpg" width="240" height="320" alt=""{ON if i==0 else ""} decoding="async">' for i,n in enumerate([6,1,3,5,4,2]))}</div>
    <div class="hero__veil" aria-hidden="true"></div>
    <div class="hero__head">
      <h1 class="hero__t" aria-label="Every teacher deserves a companion">
        <span class="ln"><span><em>Every</em> teacher</span></span>
        <span class="ln"><span>deserves a</span></span>
        <span class="ln"><span>c<span class="hero__o">o</span>mpanion</span></span>
      </h1>
      <p class="hero__sub">Twiga is a teaching companion for Tanzania&rsquo;s secondary school teachers, on WhatsApp.</p>
    </div>
    <div class="hero__belief">
      {label('01')}
      <h2 class="hero__bt">Teachers shape everything that comes after them.</h2>
      <p class="hero__bp">Twiga starts from a simple belief. A skilled teacher, given the right support at the right moment, can do extraordinary things for a classroom. So we built a companion that stays beside Tanzania&rsquo;s teachers before, during and after class.</p>
    </div>
  </div>
  <div class="hero__mark" id="ch01" data-ch="1" data-tone="dark"></div>
</section>
<section class="pair pair--q" id="ch02" data-ch="2">
  <figure class="pair__photo shot">{hpic('h-lab',(1000,1600),'','A teacher holding a phone with a Twiga chat open, at a computer desk','(max-width:760px) 90vw, 40vw')}{ann_ring()}{tag('On WhatsApp')}</figure>
  <div class="pair__txt"><p class="pair__t" data-reveal>Every classroom is different, and every teacher&rsquo;s day is full.</p><p class="pair__p" data-reveal>So we asked one question.</p>
    <div class="pair__q">
      {label('02')}
      <h2 class="question__t" data-reveal>What does a teacher <em>need</em> today?</h2>
      <p class="question__p" data-reveal>We visited classrooms in Dar es Salaam and listened to teachers talk about their day. <em>This is what they told us.</em></p>
      <p data-reveal><button class="pill pill--ink source__btn" aria-expanded="false" aria-controls="drawer">How we listened</button></p>
    </div></div>
</section>'''

drawer=f'''
<aside class="drawer" id="drawer" aria-hidden="true" aria-label="How we listened">
  <button class="pill pill--light drawer__x">Close</button>
  <h3>How we listened</h3>
  <p>The Twiga team visits schools, such as Kijitonyama Secondary in Dar es Salaam, and talks with teachers about what fills their day, what gets in the way, and what would help.</p>
  <p>Teachers keep shaping Twiga after that. They test it in real lessons, tell us what works, and tell us what doesn&rsquo;t.</p>
  <p>{ph('SOURCE','number of teachers and schools, dates and method of the listening sessions')}</p>
</aside>
<div class="drawer__veil" aria-hidden="true"></div>'''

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
HB='<p class="lbl"><span class="lbl__t">What holds teachers back</span></p>'
scene_steps=[
 dict(img=st_vid('c-board','A teacher writing on a chalkboard'),ann=ann_ring(),tag='Skilled work',txt=f'<p class="row__t">Teaching is <em>skilled</em> work.</p><p class="row__p">Explaining one idea three ways, reading a room, answering the question nobody planned for. All of it done while stretched thin.</p>{ph("STAT","a figure that shows the range of what teachers do in a day")}'),
 dict(img=st_img('st-room','Adults seated at desks in a classroom, seen from behind'),ann=ring_net(),tag='1 teacher',txt=f'{HB}<p class="row__t">One teacher, <em>a full room.</em></p><p class="row__p">Many subjects, many students, one person at the front holding it all together.</p>'),
 dict(img=st_img('st-board','A chalkboard with a topic written on it'),ann=ann_ring(),tag='Books',txt=f'{HB}<p class="row__t">Often, the teacher <em>is the textbook.</em></p><p class="row__p">When there aren&rsquo;t enough books to go round, every explanation starts at the board. In lower secondary, seven students share each civics textbook.</p><p class="row__src">World Bank, <a class="ul" href="{WB}" target="_blank" rel="noopener">Strengthening Basic Education in Tanzania</a>, 2023</p>'),
 dict(img=st_img('st-books','Hands writing in an exercise book'),ann=ring_half(),tag='Marking',txt=f'{HB}<p class="row__t">Then come <em>the exercise books.</em></p><p class="row__p">Exercise books, tests and revision papers, a stack for every class, every week.</p>{ph("STAT","marking load per teacher, with source")}'),
 dict(img=st_img('st-desk','A desk with a computer monitor and notebooks'),ann=ann_box(),tag='After hours',txt=f'{HB}<p class="row__t">And tomorrow&rsquo;s class <em>still needs preparing.</em></p><p class="row__p">The day doesn&rsquo;t end when the bell rings.</p>{ph("STAT","preparation hours per week, with source")}'),
 dict(img=st_img('t-handbag','A teacher holding a phone at a wooden desk'),ann=ann_ring(),tag='Support',txt=f'{HB}<p class="row__t">And few people <em>to ask.</em></p><p class="row__p">In a remote school there may be no other teacher of the subject, no teacher&rsquo;s guide on the shelf and no training for years. When a hard question comes up mid-lesson, there is rarely anyone to turn to.</p>'),
]
scenes=rows(scene_steps)

GAPS=[
 ('Books','Up to <em>7 students</em> per book','In lower secondary, seven students share each civics textbook and four share each Kiswahili one. The national target is one each.',[('World Bank, 2023',WB)]),
 ('Labs','<em>4 in 10</em> schools lack a lab','Four in ten secondary schools lack the minimum laboratory space for practical science, so many practicals are described on the board instead of done.',[('The Citizen, 2026','https://www.thecitizen.co.tz/tanzania/news/national/lab-crisis-hits-40-percent-of-secondary-schools-threatening-science-drive-5368628')]),
 ('Subject teachers','Maths and science teachers are <em>scarcest</em>','The shortage of mathematics and science teachers is most acute, and many schools, especially in rural areas, rely on volunteer teachers.',[('World Bank, 2023',WB)]),
 ('Training','<em>8 in 10</em> teachers, no training in five years','The government&rsquo;s own finding before MEWAKA, the national in-service programme, began in 2021. By 2024 it reached more than half of Tanzania&rsquo;s 184 districts.',[('World Bank, 2023','https://www.worldbank.org/en/news/feature/2023/01/24/continuous-teacher-training-goes-nationwide-in-tanzania'),('2024','https://blogs.worldbank.org/en/education/standing-together-for-teachers')]),
 ('Language','Kiswahili until Form 1, <em>then English</em>','Secondary lessons switch to English, often before students are ready for it. Teachers bridge the gap by explaining in both languages.',[('Research summary','https://www.researchgate.net/publication/370161238')]),
 ('Curriculum','A new curriculum, <em>little time</em> to learn it','The competence-based curriculum asks for new ways to teach and assess, and teachers in several regions report little training for it.',[('Cogent Education, 2025','https://www.tandfonline.com/doi/full/10.1080/2331186X.2025.2563711')]),
]
def gaps():
    li=''.join(f'<li data-reveal><p class="limits__k">{k}</p><p class="gaps__big">{b}</p><p class="limits__p">{t}</p><p class="gaps__src">Source: '+', '.join(f'<a class="ul" href="{u}" target="_blank" rel="noopener">{n}</a>' for n,u in src)+'</p></li>' for k,b,t,src in GAPS)
    return f'''
<section class="gaps" data-ch="2">
  <div class="gaps__head"><h2 class="gaps__t" data-reveal>Further from town, <em>the gaps grow.</em></h2>
  <p class="gaps__p" data-reveal>A teacher&rsquo;s day is full anywhere. In rural and remote schools, the support around it thins out too.</p></div>
  <ul class="gaps__l">{li}</ul>
  <p class="gaps__end" data-reveal>Twiga can&rsquo;t build a lab or print a book. It can put a knowledgeable colleague in every teacher&rsquo;s pocket, in English and Kiswahili.</p>
</section>'''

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
  <div class="proof__bg panel">{hpic('h-classroom',(1600,2400),'','A teacher&rsquo;s phone on a classroom desk with a Twiga chat open about map reading')}</div>
  <div class="proof__card" data-reveal>
    <p class="proof__t">Twiga answers from <span class="hl">Tanzania Institute of Education textbook content</span>, in English or Kiswahili.</p>
    {ph('EVIDENCE','a measured result from teachers using Twiga, with its source')}
  </div>
</div></section>
<section class="pair pair--flip" data-ch="3">
  <figure class="pair__photo shot">{hpic('h-chat',(1000,1600),'','A Twiga WhatsApp chat on a teacher&rsquo;s phone with a classroom game for practising word stress','(max-width:760px) 90vw, 40vw')}{ann_box()}{tag('English or Kiswahili')}</figure>
  <div class="pair__txt">
    <p class="pair__p" data-reveal>Twiga is an AI teaching companion that lives inside WhatsApp, the app teachers already use, so there is nothing new to install. A teacher sends Hi and asks in English or Kiswahili. Answers come from Tanzania Institute of Education textbook content, across the full secondary curriculum, Forms 1 to 6.</p>
    <p class="pair__p" data-reveal><em>Here&rsquo;s how Twiga puts that into practice, through a teacher&rsquo;s day.</em></p>
  </div>
</section>'''

day_items=[
 dict(k='Before class',t='Walk into every lesson <em>ready.</em>',p='Ask about a topic, a difficult question or a new way to explain an idea, and get a clear answer grounded in the curriculum.',
      photo='pn-before',chat='chat-difficult-questions-01',subj='Form 2 Civics',
      items=[('Prepare a topic','see what the TIE syllabus covers and how it fits together.'),('Anticipate questions','think through the hard ones before a student asks.'),('Find another way in','for the idea that didn&rsquo;t land last time.')]),
 dict(k='During class',t='A second pair of <em>hands.</em>',p='When a student asks something unexpected, get a quick, real-life way to explain it, in English or Kiswahili.',
      photo='pn-during',chat='chat-how-not-what-02',subj='Form 1 Mathematics',
      items=[('Quick explanations','in plain words, while the class waits.'),('Real-life examples','that connect the topic to students&rsquo; lives.'),('Both languages','English or Kiswahili, whichever the class needs.')]),
 dict(k='After class',t='Close the <em>loop.</em>',p='Practice papers and marking schemes for revision, so the next class starts where this one ended.',
      photo='pn-after',chat='chat-marking-schemes-02',subj='Form 4 Geography',
      items=[('Make practice questions','in the NECTA style students will meet.'),('Draft marking schemes','clear answers to mark against.'),('Plan what to revisit','so the next lesson builds on this one.')]),
]
def day_story():
    tabs=''.join(f'<button class="days__tab" role="tab" id="day-t{i}" aria-controls="day-p{i}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=\"-1\""}>{c["k"]}</button>' for i,c in enumerate(day_items))
    panels=''
    for i,c in enumerate(day_items):
        items=''.join(f'<li><p class="dark__k">{a}</p><p class="dark__v">{b}</p></li>' for a,b in c['items'])
        cw,chh=S[c['chat']]
        panels+=(f'<div class="days__panel{" on" if i==0 else ""}" role="tabpanel" id="day-p{i}" aria-labelledby="day-t{i}">'
                 f'<div class="days__txt"><p class="days__k">{c["k"]}</p><h2 class="chap__t">{c["t"]}</h2><p class="chap__p">{c["p"]}</p><ul class="dark__l">{items}</ul>{wa_pill()}</div>'
                 f'<div class="days__media"><figure class="days__photo shot">{pic(c["photo"],"","")}{tag(c["k"])}</figure>'
                 f'<figure class="days__chat"><picture><source type="image/webp" srcset="assets/media/{c["chat"]}.webp"><img src="assets/media/{c["chat"]}.jpg" width="{cw}" height="{chh}" alt="A real Twiga WhatsApp chat about {c["subj"]}" loading="lazy" decoding="async"></picture>'
                 f'<figcaption>Real Twiga chat, {c["subj"]}. From the Twiga teacher guide.</figcaption></figure></div></div>')
    return f'''
<section class="days" id="ch04" data-ch="4" data-tone="dark">
  <div class="days__head">{label("04","A teacher&rsquo;s day with Twiga")}<div class="days__tabs" role="tablist" aria-label="Before, during and after class">{tabs}</div></div>
  {panels}
</section>'''

meeting=f'''
<section class="meeting" id="ch05" data-ch="5">
  <div class="meeting__head">
    {label('05','Meeting the moment')}
    <h2 class="meeting__t" data-reveal>Teachers can&rsquo;t carry this alone. <em>They shouldn&rsquo;t have to.</em></h2>
  </div>
  <div class="meeting__grid">
    <ul class="meeting__l">
      <li data-reveal><p class="limits__k">Grounded</p><p class="limits__big">In what teachers <em>teach</em></p><p class="limits__p">Answers come from Tanzania Institute of Education textbook content, and Twiga names the books it draws on.</p>{ph('CONFIRM','exact wording for the TIE content claim')}</li>
      <li data-reveal><p class="limits__k">Open source</p><p class="limits__big">Built <em>in the open</em></p><p class="limits__p">Tanzania-AI-Community/twiga on GitHub. Python, MIT licence, 26 contributors (GitHub, November 2026), developed since 2024. <a class="ul" href="{GH}" target="_blank" rel="noopener">Read the code</a></p></li>
      <li data-reveal><p class="limits__k">Together</p><p class="limits__big">Pamoja <em>tunajenga</em></p><p class="limits__p">Together, we build. Volunteers from Tanzania AI Community in Dar es Salaam and KTH AI Society in Stockholm build Twiga, and Tanzanian teachers shape what it becomes.</p></li>
    </ul>
    <figure class="meeting__chat">
      <div class="meeting__chatwrap">{pic('chat-what-to-teach-02','','A real Twiga chat listing Form One mathematics topics and the textbooks it used as sources')}
      <svg class="meeting__ring" viewBox="0 0 760 807" aria-hidden="true"><ellipse class="viz__ring" pathLength="1" cx="88" cy="624" rx="74" ry="30"/></svg></div>
      <figcaption>Real Twiga chat, Form 1 Mathematics. The sources are the textbooks it drew on.</figcaption>
      <div class="meeting__team shot">{hpic('h-team',(1600,2400),'','Twiga team members and teachers standing together in a school computer lab','(max-width:760px) 90vw, 440px')}{tag('Pamoja tunajenga')}</div>
    </figure>
  </div>
</section>'''

film=f'''
<section class="filmwrap" data-ch="5" data-tone="dark" data-ts="top 8%" data-te="bottom 92%"><div class="film">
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
<section class="voice" data-ch="5" data-tone="sand">
  <figure class="voice__photo shot">{hpic('v-panel',(1600,2400),alt="Panel at the Teaching Competence Competition for Tanzanian Teachers&rsquo; Digital Technology Application, University of Dar es Salaam, 28 August 2026.",sizes="(max-width:760px) 100vw, min(1200px, 88vw)")}</figure>
  <blockquote class="voice__q">
    <p class="voice__t" data-reveal>Where teaching skill meets the tools.</p>
    <p class="voice__who" data-reveal><b>Award ceremony</b>University of Dar es Salaam, 28 August 2026</p>
  </blockquote>
</section>'''

FAQ_EN=('Twiga, <em>in short.</em>',[
 ('What is Twiga?','Twiga is a free AI teaching assistant that works inside WhatsApp. It helps secondary school teachers in Tanzania prepare lessons from the TIE syllabus, explain hard ideas in new ways, and make practice questions and marking schemes for revision.'),
 ('Who is it for?',f'Teachers in Tanzanian secondary schools. Twiga is free for all Tanzanian teachers and is in beta. {ph("SCOPE","the forms and subjects Twiga covers today")}'),
 ('How do I start?',f'Send Hi to <a href="{WA}" target="_blank" rel="noopener">+255 743 464 912</a> on WhatsApp and answer three questions: your name, your school and the subjects you teach. Then ask Twiga anything, the way you would text a colleague. There is no new app to install.'),
 ('English or Kiswahili?','Both. Ask in the language your class needs.'),
 ('Is it always right?','No AI is. Twiga draws on the TIE textbooks and shows the sources it used, so you can check an answer before you take it into class.'),
 ('Who builds it?',f'Tanzania AI Community in Dar es Salaam, with KTH AI Society and open-source contributors. The code is open on <a href="{GH}" target="_blank" rel="noopener">GitHub</a>. Twiga won a Meta Llama Impact Grant in 2024.')])
FAQ_SW=('Twiga, <em>kwa ufupi.</em>',[
 ('Twiga ni nini?','Twiga ni msaidizi wa ufundishaji wa akili bandia (AI) anayepatikana bure kwenye WhatsApp. Anawasaidia walimu wa sekondari Tanzania kuandaa masomo kwa mtaala wa TET, kueleza mada ngumu kwa njia mpya, na kutunga maswali ya mazoezi na miongozo ya kusahihisha kwa ajili ya marudio.'),
 ('Ni kwa ajili ya nani?',f'Walimu wa shule za sekondari Tanzania. Twiga ni bure kwa walimu wote wa Tanzania, na kwa sasa yuko katika hatua ya majaribio (beta). {ph("SCOPE","vidato na masomo ambayo Twiga anashughulikia sasa")}'),
 ('Nianzeje?',f'Tuma ujumbe &ldquo;Hi&rdquo; kwenda <a href="{WA}" target="_blank" rel="noopener">+255 743 464 912</a> kwenye WhatsApp, kisha jibu maswali matatu: jina lako, shule yako na masomo unayofundisha. Baada ya hapo muulize Twiga chochote, kama unavyomtumia ujumbe mwalimu mwenzako. Hakuna programu mpya ya kusakinisha.'),
 ('Kiingereza au Kiswahili?','Vyote viwili. Uliza kwa lugha ambayo darasa lako linahitaji.'),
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
<section class="quote" data-ch="5">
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

menu_items=''.join(f'<li><a href="#ch{n}"><span>[{n}]</span>{t}</a></li>' for n,t in CH)
chrome=f'''
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{MARK}</svg>
<div class="grain" aria-hidden="true"></div>
<div class="loader" aria-hidden="true"><svg class="loader__mark"><use href="#twiga-mark"/></svg></div>
<header class="top">
  <a class="top__brand" href="#top" aria-label="Twiga, back to top"><svg class="top__mark" aria-hidden="true"><use href="#twiga-mark"/></svg><span>Twiga</span></a>
  <button class="pill pill--line top__menu" aria-expanded="false" aria-controls="menu">Menu</button>
  <nav class="menu" id="menu" aria-label="Chapters">
    <ol>{menu_items}</ol>
    <p class="menu__foot"><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a href="{GH}" target="_blank" rel="noopener">GitHub</a><a href="#join">Join</a><a href="sw/" hreflang="sw" lang="sw">Kiswahili</a></p>
  </nav>
</header>
<nav class="rail" aria-label="Chapter progress">{''.join(f'<a href="#ch{n}" aria-label="Chapter {n}: {t}"><i></i></a>' for n,t in CH)}</nav>
<a class="wapill" href="{WA}" target="_blank" rel="noopener" aria-label="Send Hi to Twiga on WhatsApp"><span class="wapill__n"><b>01</b>&thinsp;/&thinsp;{len(CH):02d}</span><span class="wapill__cta">Send Hi on WhatsApp</span></a>'''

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
<script>document.documentElement.className+=' js';if(/[?&]review=1/.test(location.search))document.documentElement.className+=' review';</script>
</head>
<body>
{chrome}
<main>
{hero}{scenes}{gaps()}{facts}{twiga}{credits(head='Working with Tanzania&rsquo;s curriculum institute, <em>backed by Meta.</em>',ch=3)}{day_story()}{meeting}{film}{voice}{faq(FAQ_EN)}{quote}
</main>
{footer}
{drawer}
<script src="assets/vendor/gsap.min.js" defer></script>
<script src="assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="assets/vendor/CustomEase.min.js" defer></script>
<script src="assets/js/site.js" defer></script>
</body>
</html>'''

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
  <h1 class="hero__t"><span class="ln"><span><em>Kila</em> mwalimu</span></span><span class="ln"><span>anastahili</span></span><span class="ln"><span>msaidizi</span></span></h1>
  <p class="hero__sub">Twiga ni msaidizi wa ufundishaji kwa walimu wa shule za sekondari Tanzania, kwenye WhatsApp. Ni bure.</p>
  <p>{wa_pill('Tuma Hi kwenye WhatsApp')}</p>
</section>
{faq(FAQ_SW,'Maswali ya walimu')}
{credits(['Washirika','Kwa msaada wa','Twiga anajengwa na'],'../')}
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
