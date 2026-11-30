import json, os
H=os.path.dirname(__file__)
S=json.load(open(H+'/sizes.json'))
WA='https://wa.me/255743464912?text=Hi'
GH='https://github.com/Tanzania-AI-Community/twiga'
SITE='https://twiga.ai.or.tz'
MARK=open(H+'/../shared/logos/mark-symbol.svgfrag').read()

def pic(n, cls='', alt='', eager=False, sizes=None):
    w,h=S[n]; ld='eager' if eager else 'lazy'
    return (f'<picture class="{cls}"><source type="image/webp" srcset="assets/media/{n}.webp">'
            f'<img src="assets/media/{n}.jpg" width="{w}" height="{h}" alt="{alt}" loading="{ld}" decoding="async"></picture>')

def scene_pic(n, alt):
    return (f'<picture class="scene__media"><source media="(max-width:760px)" type="image/webp" srcset="assets/media/{n}-m.webp">'
            f'<source media="(max-width:760px)" srcset="assets/media/{n}-m.jpg"><source type="image/webp" srcset="assets/media/{n}.webp">'
            f'<img src="assets/media/{n}.jpg" width="1600" height="900" alt="{alt}" loading="lazy" decoding="async"></picture>')

def ph(kind, text):
    return f'<span class="ph" data-ph="{kind}">[{kind}: {text}]</span>'

def chip(cls): return f'<i class="chip {cls}" aria-hidden="true"></i>'

def wa_pill(label='Send Hi on WhatsApp'):
    return f'<a class="pill pill--red" href="{WA}" target="_blank" rel="noopener">{label}</a>'

CH=[('01','The belief'),('02','The question'),('03','The work'),('04','What holds teachers back'),
    ('05','Before class'),('06','During class'),('07','After class'),('08','Meeting the moment')]

def label(n, text=''):
    t=f'<span class="lbl__t">{text}</span>' if text else ''
    return f'<p class="lbl"><span class="lbl__n">[{n}]</span>{t}</p>'

# ---------- sections ----------
hero=f'''
<section class="hero" id="top" data-ch="0">
  <h1 class="hero__t" aria-label="Every teacher deserves a companion">
    <span class="ln"><span>Every</span></span>
    <span class="ln"><span>teacher</span></span>
    <span class="ln"><span>deserves a</span></span>
    <span class="ln"><span><em>companion</em></span></span>
  </h1>
  <p class="hero__sub">Twiga is an open-source AI teaching companion for Tanzania&rsquo;s secondary school teachers, on WhatsApp.</p>
  <p class="hero__cue" aria-hidden="true">Scroll</p>
  {chip('chip--tan hero__c1')}{chip('chip--slate hero__c2')}
</section>'''

belief=f'''
<section class="belief" id="ch01" data-ch="1">
  <span class="belief__line" aria-hidden="true"></span>
  <div class="belief__col">
    {label('01')}
    <h2 class="belief__t" data-reveal>Teachers shape everything that comes after them.</h2>
    <p class="belief__p" data-reveal>Twiga starts from a simple belief. A skilled teacher, given the right support at the right moment, can do extraordinary things for a classroom. So we built a companion that stays beside Tanzania&rsquo;s teachers before, during and after class.</p>
  </div>
  {pic('t-phonehands','belief__img','A teacher holding a phone with a Twiga chat open, at a computer desk')}
</section>'''

collage_tiles=[('t-boardclose','c1',.35),('t-room','c2',.75),('t-books','c3',.5),('t-handbag','c4',1.0),('t-desk','c5',.6),('t-teacherlab','c6',.85),('t-boardwide','c7',.45),('t-crowd','c8',.7),('t-after','c9',1.1),('t-before','c10',.55),('t-podium','c11',.9),('t-during','c12',.3)]
collage=f'''
<section class="collage" data-ch="1">
  <div class="collage__field" aria-hidden="true">
    {''.join(pic(n,f'ctile ctile--{c}','') .replace('<picture ',f'<picture data-speed="{s}" ') for n,c,s in collage_tiles)}
    {chip('chip--red cchip cc1')}{chip('chip--olive cchip cc2')}{chip('chip--tan cchip cc3')}{chip('chip--slate cchip cc4')}{chip('chip--olive cchip cc5')}
  </div>
  <div class="collage__sticky"><p class="collage__t" data-reveal>Every classroom is different, and every teacher&rsquo;s day is full.<br>So we asked one question.</p></div>
</section>'''

q_tiles=['t-books','t-boardclose','t-phonehands','t-room','t-desk','t-teacherlab','t-handbag','t-boardwide','t-crowd','t-during','t-after','t-before']
question=f'''
<section class="question" id="ch02" data-ch="2">
  <div class="question__stage">
    <div class="question__field" aria-hidden="true">
      {''.join(pic(n,'qtile','') for n in q_tiles)}
      {''.join(chip('qchip chip--'+c) for c in ['red','tan','olive','slate','tan','olive'])}
    </div>
    <div class="question__c">
      {label('02')}
      <h2 class="question__t">What does a teacher <em>need</em> today?</h2>
    </div>
  </div>
</section>'''

source=f'''
<section class="source" data-ch="2">
  <div class="source__c">
    <p class="source__t" data-reveal>We visited classrooms in Dar es Salaam and listened to teachers talk about their day <button class="pill pill--ink source__btn" aria-expanded="false" aria-controls="drawer">How we listened</button> <em>This is what they told us.</em></p>
  </div>
  {pic('t-teacherlab','source__img s1','')}
  {pic('t-boardwide','source__img s2','')}
  {chip('chip--slate source__ch1')}{chip('chip--tan source__ch2')}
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
    import math
    s='<svg class="viz viz--net" viewBox="0 0 400 400" aria-hidden="true">'
    pts=[(200+150*math.cos(a),200+150*math.sin(a)) for a in [i*2*math.pi/9-math.pi/2 for i in range(9)]]
    for x,y in pts: s+=f'<line class="viz__ln" x1="200" y1="200" x2="{x:.1f}" y2="{y:.1f}"/>'
    for x,y in pts: s+=f'<circle class="viz__dot" cx="{x:.1f}" cy="{y:.1f}" r="7"/>'
    s+='<circle class="viz__hub" cx="200" cy="200" r="20"/></svg>'; return s
def ring_arc():
    return ('<svg class="viz viz--arc" viewBox="0 0 400 400" aria-hidden="true"><circle class="viz__ring" cx="200" cy="200" r="160" pathLength="1"/>'
            '<circle class="viz__dot viz__mv" cx="200" cy="40" r="9"/><circle class="viz__hub" cx="200" cy="200" r="20"/></svg>')
def ring_half():
    return ('<svg class="viz viz--half" viewBox="0 0 400 400" aria-hidden="true"><path class="viz__ring" pathLength="1" d="M40 200 A160 160 0 0 1 360 200"/>'
            '<path class="viz__ring viz__ring--dim" pathLength="1" d="M360 200 A160 160 0 0 1 40 200"/>'
            '<circle class="viz__dot" cx="40" cy="200" r="9"/><circle class="viz__dot" cx="360" cy="200" r="9"/><circle class="viz__hub" cx="200" cy="200" r="20"/></svg>')
def ring_row():
    s='<svg class="viz viz--row" viewBox="0 0 520 200" aria-hidden="true">'
    for i in range(5): s+=f'<circle class="viz__ring" pathLength="1" cx="{100+80*i}" cy="100" r="70"/>'
    s+='<circle class="viz__hub" cx="420" cy="100" r="20"/></svg>'; return s

scenes=[('st-room','Adults seated at desks in a classroom, seen from behind',ring_net(),'One teacher, <em>a full room.</em>','Many subjects, many students, one person at the front holding it all together.',ph('STAT','average number of students per teacher')),
('st-board','A chalkboard with a topic written on it',ring_arc(),'Often, the teacher <em>is the textbook.</em>','When there aren&rsquo;t enough books, every explanation starts at the board.',ph('STAT','textbook-to-student ratio')),
('st-books','Hands writing in an exercise book',ring_half(),'Then come <em>the exercise books.</em>','Questions to write, work to check, feedback for every student who is trying to keep up.',ph('STAT','exercise books marked per teacher each week')),
('st-desk','A desk with a computer monitor and notebooks',ring_row(),'And tomorrow&rsquo;s class <em>still needs preparing.</em>','The day doesn&rsquo;t end when the bell rings.',ph('STAT','hours teachers spend preparing outside class each week'))]
stats='<section class="scenes" data-ch="2" data-tone="dark"><div class="scenes__stage">'+''.join(f'''
  <article class="scene scene--{i}">
    {scene_pic(n,alt)}
    <div class="scene__shade" aria-hidden="true"></div>
    <div class="scene__viz">{viz}</div>
    <div class="scene__txt"><p class="scene__t">{t}</p><p class="scene__p">{p}</p>{st}</div>
    <p class="scene__n" aria-hidden="true">0{i+1} / 04</p>
  </article>''' for i,(n,alt,viz,t,p,st) in enumerate(scenes))+'</div></section>'

breather='<section class="breather" data-ch="2"><p data-reveal>Let&rsquo;s look closer.</p></section>'

work=f'''
<section class="work" id="ch03" data-ch="3">
  <div class="work__row">
    <div class="work__txt">
      {label('03')}
      <h2 class="work__t" data-reveal>Teaching is <em>skilled</em> work.</h2>
      <p class="work__p" data-reveal>Explaining one idea three ways, reading a room, answering the question nobody planned for.</p>
      {ph('STAT','a figure that shows the range of what teachers do in a day')}
    </div>
    <figure class="work__clip">
      <span class="tape" aria-hidden="true"></span>
      <video muted loop playsinline preload="none" poster="assets/media/c-board.jpg" data-src="assets/media/c-board.mp4" aria-label="A teacher writing on a chalkboard"></video>
      <svg class="viz viz--clip" viewBox="0 0 400 400" aria-hidden="true"><circle class="viz__ring" pathLength="1" cx="200" cy="200" r="150"/><circle class="viz__dot" cx="50" cy="200" r="9"/><circle class="viz__dot" cx="350" cy="200" r="9"/></svg>
    </figure>
  </div>
  <div class="work__row work__row--flip">
    <figure class="work__clip">
      <span class="tape" aria-hidden="true"></span>
      <video muted loop playsinline preload="none" poster="assets/media/c-hands.jpg" data-src="assets/media/c-hands.mp4" aria-label="A hand on an open exercise book"></video>
      <svg class="viz viz--clip" viewBox="0 0 400 400" aria-hidden="true"><circle class="viz__ring" pathLength="1" cx="200" cy="200" r="150"/><circle class="viz__ring viz__ring--in" pathLength="1" cx="200" cy="200" r="100"/></svg>
    </figure>
    <div class="work__txt">
      <h2 class="work__t" data-reveal>Done while <em>stretched</em> thin.</h2>
      <p class="work__p" data-reveal>Full rooms, too few books, and marking that follows teachers home.</p>
      {ph('STAT','a figure on teacher workload, with its source')}
    </div>
  </div>
</section>'''

limits_items=[('Books','Too few to <em>go round</em>','In many classrooms students share textbooks, so the teacher becomes the textbook.',ph('STAT','textbook-to-student ratio, with source')),
('Time','Preparing <em>after hours</em>','Getting ready for tomorrow happens before and after the school day.',ph('STAT','preparation hours per week, with source')),
('Marking','A stack for <em>every class</em>','Exercise books, tests and revision papers, every week.',ph('STAT','marking load per teacher, with source')),
('Support','Few people <em>to ask</em>','When a hard question comes up in the middle of a lesson, there is rarely anyone to turn to.','')]
limits=f'''
<section class="limits" id="ch04" data-ch="4">
  <div class="limits__c">
    {label('04')}
    <h2 class="limits__t" data-reveal>What holds teachers <em>back?</em></h2>
    <ul class="limits__l">{''.join(f"""<li data-reveal><p class="limits__k">{k}</p><p class="limits__big">{b}</p><p class="limits__p">{p}</p>{st}</li>""" for k,b,p,st in limits_items)}</ul>
  </div>
  {pic('t-books','limits__img l1','')}{pic('t-boardclose','limits__img l2','')}
  {chip('chip--slate limits__ch1')}{chip('chip--tan limits__ch2')}{chip('chip--red limits__ch3')}
</section>'''

practice=f'''
<section class="practice" data-ch="4">
  <div class="practice__col">
    {pic('t-during','practice__img p1','A teacher pointing to a chalkboard during a lesson')}
    {pic('t-phonehands','practice__img p2','')}
    {pic('t-handbag','practice__img p3','')}
    {chip('chip--olive practice__ch1')}
  </div>
  <div class="practice__txt">
    <p data-reveal>Twiga is an AI teaching companion that lives inside WhatsApp, the app teachers already use, so there is nothing new to install. A teacher sends Hi and asks in English or Kiswahili. Answers come from Tanzania Institute of Education textbook content, across the full secondary curriculum, Forms 1 to 6.</p>
    <p data-reveal><em>Here&rsquo;s how Twiga puts that into practice, through a teacher&rsquo;s day.</em></p>
  </div>
</section>'''

chapters=[
 dict(n='05',id='ch05',k='Before class',t='Walk into every lesson <em>ready.</em>',p='Ask about a topic, a difficult question or a new way to explain an idea, and get a clear answer grounded in the curriculum.',
      photo='pn-before',ring='photo',chat='chat-difficult-questions-01',subj='Form 2 Civics',
      body='Teachers bring the questions they expect students to ask. Twiga helps them think through the answer before the lesson starts, in the language they will teach in.',
      intro='Before class, teachers use Twiga to:',items=[('Prepare a topic','see what the TIE syllabus covers and how it fits together.'),('Anticipate questions','think through the hard ones before a student asks.'),('Find another way in','for the idea that didn&rsquo;t land last time.')],
      col=['t-before','t-teacherlab','t-boardclose','t-phonehands']),
 dict(n='06',id='ch06',k='During class',t='A second pair of <em>hands.</em>',p='When a student asks something unexpected, get a quick, real-life way to explain it, in English or Kiswahili.',
      photo='pn-during',ring='photo',chat='chat-how-not-what-02',subj='Form 1 Mathematics',
      body='A lesson rarely goes exactly to plan. Twiga is there in the moment, with an example from everyday life that a class will recognise.',
      intro='During class, teachers use Twiga for:',items=[('Quick explanations','in plain words, while the class waits.'),('Real-life examples','that connect the topic to students&rsquo; lives.'),('Both languages','English or Kiswahili, whichever the class needs.')],
      col=['t-during','t-boardwide','t-room','t-handbag']),
 dict(n='07',id='ch07',k='After class',t='Close the <em>loop.</em>',p='Practice papers and marking schemes for revision, so the next class starts where this one ended.',
      photo='pn-after',ring='photo',chat='chat-marking-schemes-02',subj='Form 4 Geography',
      body='After the bell, the work continues. Twiga helps turn today&rsquo;s lesson into practice and feedback, so students can keep up.',
      intro='After class, teachers use Twiga to:',items=[('Make practice questions','in the NECTA style students will meet.'),('Draft marking schemes','clear answers to mark against.'),('Plan what to revisit','so the next lesson builds on this one.')],
      col=['t-after','t-books','t-desk','t-boardclose']),
]
def chapter(c):
    items=''.join(f'<li><p class="dark__k">{a}</p><p class="dark__v">{b}</p></li>' for a,b in c['items'])
    col=''.join(pic(n,f'dark__img d{i+1}','') for i,n in enumerate(c['col']))
    cw,chh=S[c['chat']]
    return f'''
<section class="chap" id="{c['id']}" data-ch="{int(c['n'])}">
  <header class="chap__head">
    <p class="lbl"><span class="lbl__n">[{c['n']}]</span><span class="lbl__t">{c['k']}</span></p>
    <h2 class="chap__t" data-reveal>{c['t']}</h2>
    <p class="chap__p" data-reveal>{c['p']}</p>
  </header>
  <div class="chap__media">
    <figure class="chap__photo">{pic(c['photo'],'','')}<svg class="viz viz--photo" viewBox="0 0 400 400" aria-hidden="true"><circle class="viz__ring" pathLength="1" cx="200" cy="200" r="150"/><circle class="viz__dot viz__mv" cx="200" cy="50" r="9"/></svg></figure>
    <figure class="chap__chat">
      <picture><source type="image/webp" srcset="assets/media/{c['chat']}.webp"><img src="assets/media/{c['chat']}.jpg" width="{cw}" height="{chh}" alt="A real Twiga WhatsApp chat about {c['subj']}" loading="lazy" decoding="async"></picture>
      <figcaption>Real Twiga chat, {c['subj']}. From the Twiga teacher guide.</figcaption>
    </figure>
    <p class="chap__body" data-reveal>{c['body']}</p>
  </div>
</section>
<section class="dark" data-ch="{int(c['n'])}" data-tone="dark">
  <div class="dark__txt">
    <p class="dark__intro">{c['intro']}</p>
    <ul class="dark__l">{items}</ul>
    {wa_pill()}
  </div>
  <div class="dark__col">{col}</div>
</section>'''

meeting=f'''
<section class="meeting" id="ch08" data-ch="8">
  <div class="meeting__head">
    {label('08','Meeting the moment')}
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
    </figure>
  </div>
  <div class="meeting__strip" aria-hidden="true">{pic('t-team','ms1','')}{pic('t-crowd','ms2','')}{pic('t-podium','ms3','')}{chip('chip--red ms4')}{chip('chip--slate ms5')}</div>
</section>'''

quote=f'''
<section class="quote" data-ch="8">
  <div class="quote__photos" aria-hidden="true">{pic('t-teacherlab','qp1','')}{pic('t-boardwide','qp2','')}{pic('t-handbag','qp3','')}{pic('t-crowd','qp4','')}{chip('chip--tan qp5')}{chip('chip--olive qp6')}</div>
  <blockquote class="quote__c">
    {ph('QUOTE','a teacher&rsquo;s own words, with consent, to replace the line below')}
    <p class="quote__t" aria-label="Support one teacher, and you reach every student they will ever teach.">
      <span class="ln"><span>Support</span></span><span class="ln"><span>one <em>teacher</em>,</span></span><span class="ln"><span>and you</span></span><span class="ln"><span>reach every</span></span><span class="ln"><span><em>student</em></span></span><span class="ln"><span>they will</span></span><span class="ln"><span>ever teach.</span></span>
    </p>
  </blockquote>
</section>'''

joins=[('Teachers','Send Hi on WhatsApp',WA,'+255 743 464 912. No new app to install.',''),
('Partners and companies','Support Twiga',SITE,'Help more teachers get a companion.',ph('CONTACT','partnerships email or form')),
('Developers','Contribute on GitHub',GH,'Python, MIT licence. Issues welcome.',''),
('Schools and communities','Bring Twiga to your school',SITE,'Set your teachers up together.',ph('LINK','school sign-up page'))]
footer=f'''
<footer class="foot" data-tone="dark" data-ch="8" id="join">
  <div class="foot__top">
    <div class="foot__intro">
      <h2 class="foot__t">Join <em>Twiga.</em></h2>
      <p>Whoever you are, there is a way to stand with Tanzania&rsquo;s teachers.</p>
      <div class="foot__qr"><img src="assets/logos/qr-whatsapp.svg" width="96" height="96" alt="QR code that opens a WhatsApp chat with Twiga"><span>Scan to send Hi<br>on WhatsApp</span></div>
    </div>
    <ul class="foot__l">{''.join(f"""<li><p class="foot__k">{k}</p><a href="{u}" target="_blank" rel="noopener">{a}</a><p class="foot__p">{p}</p>{x}</li>""" for k,a,u,p,x in joins)}</ul>
  </div>
  <div class="foot__credit">
    <p class="foot__k">Twiga is built by</p>
    <div class="foot__logos">
      <figure><img src="assets/logos/taic-white.png" width="720" height="182" alt="Tanzania AI Community" loading="lazy"><figcaption>Tanzania AI Community, Dar es Salaam</figcaption></figure>
      <figure><img src="assets/logos/kthais-white.png" width="720" height="143" alt="KTH AI Society" loading="lazy"><figcaption>KTH AI Society, Stockholm</figcaption></figure>
    </div>
    {ph('CONFIRM','supporter and funder logos, if any')}
  </div>
  <div class="foot__bar">
    <svg class="foot__mark" aria-hidden="true"><use href="#twiga-mark"/></svg>
    <p>&copy; 2026 Twiga. Open source under the MIT licence.</p>
    <p><a href="{GH}" target="_blank" rel="noopener">GitHub</a> <a href="{SITE}" target="_blank" rel="noopener">twiga.ai.or.tz</a> {ph('SW','Kiswahili version of this page')}</p>
    <a href="#top" class="foot__top-link">Back to top</a>
  </div>
</footer>'''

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
    <p class="menu__foot"><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a href="{GH}" target="_blank" rel="noopener">GitHub</a><a href="#join">Join</a></p>
  </nav>
</header>
<nav class="rail" aria-label="Chapter progress">{''.join(f'<a href="#ch{n}" aria-label="Chapter {n}: {t}"><i></i></a>' for n,t in CH)}</nav>
<a class="wapill" href="{WA}" target="_blank" rel="noopener" aria-label="Send Hi to Twiga on WhatsApp"><span class="wapill__n"><b>01</b>&thinsp;/&thinsp;08</span><span class="wapill__cta">Send Hi on WhatsApp</span></a>'''

page=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Twiga: every teacher deserves a companion</title>
<meta name="description" content="Twiga is an open-source AI teaching companion for Tanzania's secondary school teachers, on WhatsApp, before, during and after class.">
<meta name="theme-color" content="#F3EEE4">
<link rel="icon" href="assets/logos/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/libre-caslon-condensed.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/libre-caslon-condensed-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
<script>document.documentElement.className+=' js';if(/[?&]review=1/.test(location.search))document.documentElement.className+=' review';</script>
</head>
<body>
{chrome}
<main>
{hero}{belief}{collage}{question}{source}{stats}{breather}{work}{limits}{practice}{''.join(chapter(c) for c in chapters)}{meeting}{quote}
</main>
{footer}
{drawer}
<script src="assets/vendor/lenis.min.js" defer></script>
<script src="assets/vendor/gsap.min.js" defer></script>
<script src="assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="assets/vendor/CustomEase.min.js" defer></script>
<script src="assets/js/site.js" defer></script>
</body>
</html>'''
open(H+'/page.html','w').write(page)
print(len(page))
