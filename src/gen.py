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

def ph(kind, text):
    return f'<span class="ph" data-ph="{kind}">[{kind}: {text}]</span>'

def wa_pill(label='Send Hi on WhatsApp'):
    return f'<a class="pill pill--red" href="{WA}" target="_blank" rel="noopener">{label}</a>'

CH=[('01','The belief'),('02','The question'),('03','The work'),('04','What holds teachers back'),
    ('05','Before class'),('06','During class'),('07','After class'),('08','Meeting the moment')]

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
    <div class="hero__video"><video muted loop playsinline autoplay preload="auto" poster="assets/media/hero-poster.jpg" aria-label="A teacher typing a question to Twiga on WhatsApp in a classroom"><source media="(max-width:760px)" src="assets/media/hero-1080.mp4" type="video/mp4"><source src="assets/media/hero-1920.mp4" type="video/mp4"></video></div>
    <div class="hero__veil" aria-hidden="true"></div>
    <div class="hero__head">
      <h1 class="hero__t" aria-label="Every teacher deserves a companion">
        <span class="ln"><span><em>Every</em> teacher</span></span>
        <span class="ln"><span>deserves a</span></span>
        <span class="ln"><span>c<span class="hero__o">o</span>mpanion</span></span>
      </h1>
      <p class="hero__sub">Twiga is an open-source AI teaching companion for Tanzania&rsquo;s secondary school teachers, on WhatsApp.</p>
    </div>
    <div class="hero__belief">
      {label('01')}
      <h2 class="hero__bt">Teachers shape everything that comes after them.</h2>
      <p class="hero__bp">Twiga starts from a simple belief. A skilled teacher, given the right support at the right moment, can do extraordinary things for a classroom. So we built a companion that stays beside Tanzania&rsquo;s teachers before, during and after class.</p>
    </div>
  </div>
  <div class="hero__mark" id="ch01" data-ch="1" data-tone="dark"></div>
</section>
<section class="pair" data-ch="1">
  <figure class="pair__photo shot">{hpic('h-lab',(1000,1600),'','A teacher holding a phone with a Twiga chat open, at a computer desk','(max-width:760px) 90vw, 40vw')}{ann_ring()}{tag('On WhatsApp')}</figure>
  <div class="pair__txt"><p class="pair__t" data-reveal>Every classroom is different, and every teacher&rsquo;s day is full.</p><p class="pair__p" data-reveal>So we asked one question.</p></div>
</section>'''

question=f'''
<section class="question" id="ch02" data-ch="2">
  <div class="col col--c">
    {label('02')}
    <h2 class="question__t" data-reveal>What does a teacher <em>need</em> today?</h2>
    <p class="question__p" data-reveal>We visited classrooms in Dar es Salaam and listened to teachers talk about their day. <em>This is what they told us.</em></p>
    <p data-reveal><button class="pill pill--ink source__btn" aria-expanded="false" aria-controls="drawer">How we listened</button></p>
  </div>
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
    s='<svg class="ann ann--net" viewBox="0 0 400 400" aria-hidden="true">'
    pts=[(200+150*math.cos(a),200+150*math.sin(a)) for a in [i*2*math.pi/9-math.pi/2 for i in range(9)]]
    for x,y in pts: s+=f'<line class="viz__ln" pathLength="1" x1="200" y1="200" x2="{x:.1f}" y2="{y:.1f}"/>'
    for x,y in pts: s+=f'<circle class="viz__dot" cx="{x:.1f}" cy="{y:.1f}" r="6"/>'
    s+='<circle class="viz__hub" cx="200" cy="200" r="16"/></svg>'; return s
def ring_arc():
    return ('<svg class="ann" viewBox="0 0 400 400" aria-hidden="true"><circle class="viz__ring" cx="200" cy="200" r="150" pathLength="1"/>'
            '<circle class="viz__dot viz__mv" cx="200" cy="50" r="8"/></svg>')
def ring_half():
    return ('<svg class="ann" viewBox="0 0 400 400" aria-hidden="true"><path class="viz__ring" pathLength="1" d="M50 200 A150 150 0 0 1 350 200"/>'
            '<path class="viz__ring viz__ring--dim" pathLength="1" d="M350 200 A150 150 0 0 1 50 200"/>'
            '<circle class="viz__dot" cx="50" cy="200" r="8"/><circle class="viz__dot" cx="350" cy="200" r="8"/></svg>')

def slide(img, ann, t, cls=''):
    return f'<div class="slide {cls}">{img}{ann}{tag(t)}</div>'

def story(sid, ch, steps, dark=False, split=False, cap=''):
    tone=' data-tone="dark"' if dark else ''
    cls='story'+(' story--dark' if dark else '')+(' story--split' if split else ' story--center')
    slides=''.join(slide(st['img'],st['ann'],st['tag'],st.get('cls','')) for st in steps)
    txts=''.join(f'<div class="story__txt{" story__txt--r" if (not split and i%2) else ""}">{st["txt"]}</div>' for i,st in enumerate(steps))
    idattr=f' id="{sid}"' if sid else ''
    return f'''
<section class="{cls}"{idattr} data-ch="{ch}"{tone} style="--n:{len(steps)}">
  <div class="story__stage">
    <div class="story__txts">{txts}</div>
    <figure class="story__frame shot">{slides}</figure>
  </div>
</section>'''

def st_img(n, alt): return pic(n,'',alt)
scene_steps=[
 dict(img=st_img('st-room','Adults seated at desks in a classroom, seen from behind'),ann=ring_net(),tag='1 teacher',txt=f'<p class="story__t">One teacher, <em>a full room.</em></p><p class="story__p">Many subjects, many students, one person at the front holding it all together.</p>'),
 dict(img=st_img('st-board','A chalkboard with a topic written on it'),ann=ring_arc(),tag='The board',txt=f'<p class="story__t">Often, the teacher <em>is the textbook.</em></p><p class="story__p">When there aren&rsquo;t enough books, every explanation starts at the board.</p>'),
 dict(img=st_img('st-books','Hands writing in an exercise book'),ann=ring_half(),tag='Marking',txt=f'<p class="story__t">Then come <em>the exercise books.</em></p><p class="story__p">Questions to write, work to check, feedback for every student who is trying to keep up.</p>'),
 dict(img=st_img('st-desk','A desk with a computer monitor and notebooks'),ann=ann_box(),tag='After hours',txt=f'<p class="story__t">And tomorrow&rsquo;s class <em>still needs preparing.</em></p><p class="story__p">The day doesn&rsquo;t end when the bell rings.</p>'),
]
scenes=story('', 2, scene_steps)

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

work=f'''
<section class="work" id="ch03" data-ch="3" data-tone="dark">
  <div class="work__row">
    <div class="work__txt">
      {label('03')}
      <h2 class="work__t" data-reveal>Teaching is <em>skilled</em> work.</h2>
      <p class="work__p" data-reveal>Explaining one idea three ways, reading a room, answering the question nobody planned for.</p>
      {ph('STAT','a figure that shows the range of what teachers do in a day')}
    </div>
    <figure class="work__clip shot">
      <video muted loop playsinline preload="none" poster="assets/media/c-board.jpg" data-src="assets/media/c-board.mp4" aria-label="A teacher writing on a chalkboard"></video>
      {ann_ring()}{tag('The board')}
    </figure>
  </div>
  <div class="work__row work__row--flip">
    <figure class="work__clip shot">
      <video muted loop playsinline preload="none" poster="assets/media/c-hands.jpg" data-src="assets/media/c-hands.mp4" aria-label="A hand on an open exercise book"></video>
      {ann_box()}{tag('Marking')}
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
  <div class="col">
    {label('04')}
    <h2 class="limits__t" data-reveal>What holds teachers <em>back?</em></h2>
    <ul class="limits__l">{''.join(f"""<li data-reveal><p class="limits__k">{k}</p><p class="limits__big">{b}</p><p class="limits__p">{p}</p>{st}</li>""" for k,b,p,st in limits_items)}</ul>
  </div>
</section>
<section class="proof" data-ch="4" data-tone="dark">
  <div class="proof__bg">{hpic('h-classroom',(1600,2400),'','A teacher&rsquo;s phone on a classroom desk with a Twiga chat open about map reading')}</div>
  <div class="proof__card" data-reveal>
    <p class="proof__t">Twiga answers from <span class="hl">Tanzania Institute of Education textbook content</span>, in English or Kiswahili.</p>
    {ph('EVIDENCE','a measured result from teachers using Twiga, with its source')}
  </div>
</section>
<section class="pair pair--flip" data-ch="4">
  <figure class="pair__photo shot">{hpic('h-chat',(1000,1600),'','A Twiga WhatsApp chat on a teacher&rsquo;s phone with a classroom game for practising word stress','(max-width:760px) 90vw, 40vw')}{ann_box()}{tag('English or Kiswahili')}</figure>
  <div class="pair__txt">
    <p class="pair__p" data-reveal>Twiga is an AI teaching companion that lives inside WhatsApp, the app teachers already use, so there is nothing new to install. A teacher sends Hi and asks in English or Kiswahili. Answers come from Tanzania Institute of Education textbook content, across the full secondary curriculum, Forms 1 to 6.</p>
    <p class="pair__p" data-reveal><em>Here&rsquo;s how Twiga puts that into practice, through a teacher&rsquo;s day.</em></p>
  </div>
</section>'''

chapters=[
 dict(n='05',id='ch05',k='Before class',t='Walk into every lesson <em>ready.</em>',p='Ask about a topic, a difficult question or a new way to explain an idea, and get a clear answer grounded in the curriculum.',
      photo='pn-before',chat='chat-difficult-questions-01',subj='Form 2 Civics',
      body='Teachers bring the questions they expect students to ask. Twiga helps them think through the answer before the lesson starts, in the language they will teach in.',
      intro='Before class, teachers use Twiga to:',items=[('Prepare a topic','see what the TIE syllabus covers and how it fits together.'),('Anticipate questions','think through the hard ones before a student asks.'),('Find another way in','for the idea that didn&rsquo;t land last time.')]),
 dict(n='06',id='ch06',k='During class',t='A second pair of <em>hands.</em>',p='When a student asks something unexpected, get a quick, real-life way to explain it, in English or Kiswahili.',
      photo='pn-during',chat='chat-how-not-what-02',subj='Form 1 Mathematics',
      body='A lesson rarely goes exactly to plan. Twiga is there in the moment, with an example from everyday life that a class will recognise.',
      intro='During class, teachers use Twiga for:',items=[('Quick explanations','in plain words, while the class waits.'),('Real-life examples','that connect the topic to students&rsquo; lives.'),('Both languages','English or Kiswahili, whichever the class needs.')]),
 dict(n='07',id='ch07',k='After class',t='Close the <em>loop.</em>',p='Practice papers and marking schemes for revision, so the next class starts where this one ended.',
      photo='pn-after',chat='chat-marking-schemes-02',subj='Form 4 Geography',
      body='After the bell, the work continues. Twiga helps turn today&rsquo;s lesson into practice and feedback, so students can keep up.',
      intro='After class, teachers use Twiga to:',items=[('Make practice questions','in the NECTA style students will meet.'),('Draft marking schemes','clear answers to mark against.'),('Plan what to revisit','so the next lesson builds on this one.')]),
]
def chapter(c):
    items=''.join(f'<li><p class="dark__k">{a}</p><p class="dark__v">{b}</p></li>' for a,b in c['items'])
    cw,chh=S[c['chat']]
    chat=(f'<picture><source type="image/webp" srcset="assets/media/{c["chat"]}.webp"><img src="assets/media/{c["chat"]}.jpg" width="{cw}" height="{chh}" alt="A real Twiga WhatsApp chat about {c["subj"]}" loading="lazy" decoding="async"></picture>'
          f'<span class="slide__cap">Real Twiga chat, {c["subj"]}. From the Twiga teacher guide.</span>')
    t1=(f'<p class="lbl"><span class="lbl__n">[{c["n"]}]</span><span class="lbl__t">{c["k"]}</span></p>'
        f'<h2 class="chap__t">{c["t"]}</h2><p class="chap__p">{c["p"]}</p><p class="chap__body">{c["body"]}</p>')
    t2=f'<p class="dark__intro">{c["intro"]}</p><ul class="dark__l">{items}</ul>{wa_pill()}'
    steps=[dict(img=pic(c['photo'],'',''),ann=ann_ring(),tag=c['k'],txt=t1),
           dict(img=chat,ann='',tag=c['subj'],txt=t2,cls='slide--chat')]
    return story(c['id'], int(c['n']), steps, dark=True, split=True)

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
  <figure class="meeting__team shot">{hpic('h-team',(1600,2400),'','Twiga team members and teachers standing together in a school computer lab','90vw')}{tag('Pamoja tunajenga')}</figure>
</section>'''

film=f'''
<section class="film" data-ch="8" data-tone="dark">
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
</section>'''

voice=f'''
<section class="voice" data-ch="8" data-tone="sand">
  <figure class="voice__photo shot"><span class="voice__ph">Teacher photo, with consent</span>{tag('Teacher')}</figure>
  <blockquote class="voice__q">
    <p class="voice__t" data-reveal>&ldquo;A teacher&rsquo;s own words about Twiga will go here.&rdquo;</p>
    <p class="voice__who" data-reveal><b>Teacher&rsquo;s name</b>Subject, school, region</p>
    {ph('QUOTE','a teacher&rsquo;s own words, with consent, plus their name, subject, school and photo')}
  </blockquote>
</section>'''

quote=f'''
<section class="quote" data-ch="8">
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
<canvas class="grain" aria-hidden="true"></canvas>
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
{hero}{question}{scenes}{facts}{work}{limits}{''.join(chapter(c) for c in chapters)}{meeting}{film}{voice}{quote}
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
