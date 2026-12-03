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

CH=[('01','Home'),('02','The gaps'),('03','What Twiga is'),('04','The film'),('05','Partners'),('06','Questions'),('07','Join')]

def label(n, text=''):
    t=f'<span class="lbl__t">{text}</span>' if text else ''
    return f'<p class="lbl"><span class="lbl__n">[{n}]</span>{t}</p>'

def hpic(n, widths, cls='', alt='', sizes='100vw', eager=False):
    w,h=S[f'{n}-{widths[-1]}']; ld='eager' if eager else 'lazy'
    ss=lambda ext: ', '.join(f'assets/media/{n}-{W}.{ext} {W}w' for W in widths)
    return (f'<picture class="{cls}"><source type="image/webp" srcset="{ss("webp")}" sizes="{sizes}">'
            f'<img src="assets/media/{n}-{widths[0]}.jpg" srcset="{ss("jpg")}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" loading="{ld}" decoding="async"></picture>')



# ---------- sections ----------
WB='https://documents1.worldbank.org/curated/en/099092523030514417/pdf/P1796070183df100c082d702966387de2ed.pdf'
CIT_LAB='https://www.thecitizen.co.tz/tanzania/news/national/lab-crisis-hits-40-percent-of-secondary-schools-threatening-science-drive-5368628'
CIT_T='https://www.thecitizen.co.tz/tanzania/news/national/tanzania-s-education-budget-rises-to-sh2-4-trillion-amid-teacher-shortage-concerns-5040672'
WB_FEAT='https://www.worldbank.org/en/news/feature/2023/01/24/continuous-teacher-training-goes-nationwide-in-tanzania'
WB_BLOG='https://blogs.worldbank.org/en/education/standing-together-for-teachers'
COG_CBC='https://www.tandfonline.com/doi/full/10.1080/2331186X.2025.2563711'
COG_PAY='https://www.tandfonline.com/doi/full/10.1080/2331186X.2025.2561422'
DN_KAL='https://dailynews.co.tz/kalambo-dc-owes-civil-servants-2bn/'
RESP='https://www.therespondents.co.tz/2025/02/government-steps-up-efforts-to-address.html'
TIF='https://www.nbs.go.tz/uploads/statistics/documents/en-1751295876-2024_Tanzania_in_Figure_Engl.pdf'

# Teacher voices are built but off. Set SHOW_TEACHER_VOICES=True once both entries are filled in
# with real quotes: dict(quote=..., name=..., role=..., place=..., photo='assets/media/<file>.jpg' or None).
SHOW_TEACHER_VOICES=False
TEACHER_QUOTES=[None,None]

def a_(u,t): return f'<a class="ul" href="{u}" target="_blank" rel="noopener">{t}</a>'

def hero_en():
    return f'''
<section class="hero" id="top" data-ch="1">
  <div class="hero__stage">
    <div class="hero__video"><video muted loop playsinline preload="none" poster="assets/media/hero-poster.jpg" aria-label="A teacher typing a question to Twiga on WhatsApp in a classroom"><source media="(max-width:760px)" data-src="assets/media/hero-1080.mp4" type="video/mp4"><source data-src="assets/media/hero-1920.mp4" type="video/mp4"></video></div>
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
      <p class="hero__cta">{wa_pill()}</p>
    </div>
    <div class="hero__belief">
      <p class="lbl"><span class="lbl__t">What we believe</span></p>
      <h2 class="hero__bt">Teachers shape everything that comes after them.</h2>
      <p class="hero__bp">A skilled teacher, given the right support at the right moment, can do extraordinary things for a classroom. So we built a companion that stays beside Tanzania&rsquo;s teachers.</p>
    </div>
  </div>
  <div class="hero__mark" data-ch="1" data-tone="dark"></div>
</section>'''

def doorway(lang):
    t=dict(
      en=dict(h='Further from town, <em>the gaps grow.</em>',p='A teacher&rsquo;s day is full anywhere. In rural and public schools, the support around it thins out too.',lead='That is the scale of the work.',
              n=[('128,696','secondary school teachers'),('3.3<small>million</small>','students in Forms 1 to 6 learn from them'),('6,269','secondary schools across Tanzania Mainland')],
              src=f'Tanzania Mainland, 2024, provisional. Source: Ministry of Education, Science, Technology and Vocational Training, in NBS {a_(TIF,"Tanzania in Figures 2024")}.'),
      sw=dict(h='Mbali na mji, <em>mapengo yanakua.</em>',p='Siku ya mwalimu imejaa popote. Katika shule za vijijini na za umma, msaada unaomzunguka unapungua pia.',lead='Hiki ndicho kipimo cha kazi hii.',
              n=[('128,696','walimu wa shule za sekondari'),('3.3<small>milioni</small>','wanafunzi wa Kidato cha 1 hadi 6 wanafundishwa nao'),('6,269','shule za sekondari Tanzania Bara')],
              src=f'Tanzania Bara, 2024, takwimu za awali. Chanzo: Wizara ya Elimu, Sayansi, Teknolojia na Ufundi, katika NBS {a_(TIF,"Tanzania in Figures 2024")}.'))[lang]
    li=''.join(f'<li data-reveal><p class="facts__n">{n}</p><p class="facts__p">{x}</p></li>' for n,x in t['n'])
    return f'''
<section class="door" id="ch02" data-ch="2" data-tone="sand">
  <div class="door__head"><h2 class="door__t" data-reveal>{t['h']}</h2><p class="door__p" data-reveal>{t['p']}</p></div>
  <p class="door__lead" data-reveal>{t['lead']}</p>
  <ul class="facts__l">{li}</ul>
  <p class="facts__src" data-reveal>{t['src']}</p>
</section>'''

# (key label, fact html, fold-in or '', help line, help kind, sources[(name,url)])
PROBLEMS={
'en':dict(
 k='The gaps',h='Six things that make the work <em>harder.</em>',p='Each fact has a source. The full figures and quotes are on the facts page.',
 helpk='Where Twiga helps',nohelp='Where Twiga can&rsquo;t help',srck='Source',
 items=[
 ('Teachers','Maths and science teachers are <em>scarcest.</em>','And few people to ask.','A second pair of hands: a colleague in the pocket.',1,[('World Bank, 2023',WB)]),
 ('Books','Up to <em>7 students</em> per book.','Often, the teacher is the textbook.','Walk into every lesson ready, from TIE textbook content.',1,[('World Bank, 2023',WB)]),
 ('Labs','<em>4 in 10</em> schools lack a lab.','','Twiga cannot build a laboratory.',0,[('The Citizen, 2026',CIT_LAB)]),
 ('Training','A new curriculum, <em>little time</em> to learn it.','','It is not training. It helps a teacher prepare a topic.',1,[('World Bank, 2023',WB)]),
 ('Language','Kiswahili until Form 1, <em>then English.</em>','','Ask in English or Kiswahili; the answer comes back that way.',1,[('World Bank, 2023',WB)]),
 ('Exams','Only <em>37 percent</em> left Form 4 with a good pass.','','Close the loop with NECTA-style practice and marking schemes.',1,[('World Bank, 2023',WB)]),
 ],
 end='Twiga cannot pay a salary, clear arrears, or build a house. It can only stand next to the teaching work itself.',
 more='See all the facts'),
'sw':dict(
 k='Mapengo',h='Mambo sita yanayofanya kazi kuwa <em>ngumu zaidi.</em>',p='Kila ukweli una chanzo. Takwimu kamili na nukuu ziko kwenye ukurasa wa ukweli.',
 helpk='Twiga anavyosaidia',nohelp='Twiga asipoweza kusaidia',srck='Chanzo',
 items=[
 ('Walimu','Walimu wa hisabati na sayansi ndio <em>wachache zaidi.</em>','Na watu wachache wa kuuliza.','Jozi ya pili ya mikono: mwenzako mfukoni.',1,[('World Bank, 2023',WB)]),
 ('Vitabu','Hadi <em>wanafunzi 7</em> kwa kitabu kimoja.','Mara nyingi, mwalimu ndiye kitabu.','Ingia kila kipindi ukiwa tayari, kwa maudhui ya vitabu vya TET.',1,[('World Bank, 2023',WB)]),
 ('Maabara','Shule <em>4 kati ya 10</em> hazina maabara.','','Twiga hawezi kujenga maabara.',0,[('The Citizen, 2026',CIT_LAB)]),
 ('Mafunzo','Mtaala mpya, <em>muda mchache</em> wa kuujifunza.','','Si mafunzo. Anamsaidia mwalimu kuandaa mada.',1,[('World Bank, 2023',WB)]),
 ('Lugha','Kiswahili hadi Kidato cha 1, <em>kisha Kiingereza.</em>','','Uliza kwa Kiingereza au Kiswahili; jibu linarudi hivyo.',1,[('World Bank, 2023',WB)]),
 ('Mitihani','Asilimia <em>37 tu</em> walimaliza Kidato cha 4 kwa ufaulu mzuri.','','Funga mzunguko kwa mazoezi ya mtindo wa NECTA na miongozo ya kusahihisha.',1,[('World Bank, 2023',WB)]),
 ],
 end='Twiga hawezi kulipa mshahara, kumaliza malimbikizo, wala kujenga nyumba. Anasimama tu kando ya kazi ya kufundisha yenyewe.',
 more='Tazama ukweli wote (kwa Kiingereza)')}

def problems(lang, facts_href):
    t=PROBLEMS[lang]
    cards=''
    for k,fact,fold,help_,ok,src in t['items']:
        s=', '.join(a_(u,n) for n,u in src)
        cards+=(f'<li class="pc{"" if ok else " pc--no"}" data-reveal><p class="pc__k">{k}</p><h3 class="pc__fact">{fact}</h3>'
                +(f'<p class="pc__fold">{fold}</p>' if fold else '')
                +f'<p class="pc__help"><b>{t["helpk"] if ok else t["nohelp"]}</b>{help_}</p><p class="pc__src">{t["srck"]}: {s}</p></li>')
    return f'''
<section class="problems" id="problems" data-ch="2">
  <div class="problems__head"><p class="lbl" data-reveal><span class="lbl__t">{t['k']}</span></p><h2 class="problems__t" data-reveal>{t['h']}</h2><p class="problems__p" data-reveal>{t['p']}</p></div>
  <ul class="problems__l">{cards}</ul>
  <p class="problems__end" data-reveal>{t['end']}</p>
  <p class="problems__more" data-reveal><a class="ul" href="{facts_href}">{t['more']} &rarr;</a></p>
</section>'''

def what(lang, root=''):
    t=dict(
     en=dict(k='What Twiga is',h='Twiga answers from <em>Tanzania Institute of Education</em> textbook content, in English or Kiswahili.',
       p='Twiga is an AI teaching companion that lives inside WhatsApp, the app teachers already use, so there is nothing new to install. A teacher sends Hi and asks in English or Kiswahili. Answers come from Tanzania Institute of Education textbook content, across the full secondary curriculum, Forms 1 to 6.',
       beats=[('Walk into every lesson <em>ready.</em>','Ask about a topic, a hard question or a new way to explain an idea.'),
              ('A second pair of <em>hands.</em>','When a student asks something unexpected, get a clear explanation, in English or Kiswahili.'),
              ('Close the <em>loop.</em>','Practice questions, a practice paper and a marking scheme, as drafts for the teacher to check.')],
       btn='Send Hi on WhatsApp',alt='A Twiga WhatsApp chat on a teacher&rsquo;s phone with a classroom game for practising word stress'),
     sw=dict(k='Twiga ni nini',h='Twiga anajibu kutoka kwenye maudhui ya vitabu vya <em>Taasisi ya Elimu Tanzania</em>, kwa Kiingereza au Kiswahili.',
       p='Twiga ni msaidizi wa ufundishaji wa AI anayeishi ndani ya WhatsApp, programu ambayo walimu tayari wanaitumia, kwa hiyo hakuna kitu kipya cha kusakinisha. Mwalimu anatuma Hi na kuuliza kwa Kiingereza au Kiswahili. Majibu yanatoka kwenye maudhui ya vitabu vya Taasisi ya Elimu Tanzania, katika mtaala mzima wa sekondari, Kidato cha 1 hadi 6.',
       beats=[('Ingia kila kipindi ukiwa <em>tayari.</em>','Uliza kuhusu mada, swali gumu au njia mpya ya kueleza wazo.'),
              ('Jozi ya pili ya <em>mikono.</em>','Mwanafunzi akiuliza kitu kisichotarajiwa, pata maelezo wazi, kwa Kiingereza au Kiswahili.'),
              ('Funga <em>mzunguko.</em>','Maswali ya mazoezi, karatasi ya mazoezi na mwongozo wa kusahihisha, kama rasimu ambazo mwalimu anazihakiki.')],
       btn='Tuma Hi kwenye WhatsApp',alt='Mazungumzo ya Twiga kwenye WhatsApp, kwenye simu ya mwalimu'))[lang]
    beats=''.join(f'<li data-reveal><p class="what__bt">{h}</p><p class="what__bp">{p}</p></li>' for h,p in t['beats'])
    return f'''
<section class="what" id="ch03" data-ch="3">
  <div class="what__txt"><p class="lbl" data-reveal><span class="lbl__t">{t['k']}</span></p>
    <h2 class="what__t" data-reveal>{t['h']}</h2>
    <p class="what__p" data-reveal>{t['p']}</p>
    <ul class="what__l">{beats}</ul>
    <p data-reveal>{wa_pill(t['btn'])}</p></div>
  <figure class="what__img" data-reveal>{hpic('h-chat',(1000,1600),'',t['alt'],'(max-width:760px) 90vw, 40vw').replace('assets/media/', root+'assets/media/')}</figure>
</section>'''

def tvoices():
    if not SHOW_TEACHER_VOICES: return ''
    assert all(q and all(q.get(k) for k in ('quote','name','role','place')) for q in TEACHER_QUOTES), 'fill both teacher quotes first'
    figs=''.join(f'<figure class="tv" data-reveal>'+(f'<div class="tv__ph"><img src="{q["photo"]}" alt="{q["name"]}, {q["role"]}" loading="lazy"></div>' if q.get('photo') else '')
                 +f'<blockquote class="tv__q">&ldquo;{q["quote"]}&rdquo;</blockquote><figcaption class="tv__who"><b>{q["name"]}</b>{q["role"]}, {q["place"]}</figcaption></figure>' for q in TEACHER_QUOTES)
    return f'''
<section class="tvoices" data-ch="3" data-tone="sand"><p class="lbl" data-reveal><span class="lbl__t">Teachers, in their own words</span></p><h2 class="tvoices__t" data-reveal>From the people who use it.</h2><div class="tvoices__g">{figs}</div></section>'''

film_en='''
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

film_sw='''
<section class="filmwrap" id="ch04"><div class="film">
  <div class="panel" aria-hidden="true"></div>
  <div class="film__head">
    <p class="lbl"><span class="lbl__t">Filamu</span></p>
    <h2 class="film__t">Twiga kwa <em>dakika tatu.</em></h2>
    <p class="film__p">Hadithi ya ukurasa huu, kutoka darasani hadi kwenye msimbo, kwenye filamu moja fupi.</p>
  </div>
  <figure class="film__frame"><video class="film__v" controls playsinline preload="none" poster="../assets/media/pitch-poster.jpg" aria-label="Filamu ya Twiga, dakika 3 na sekunde 4"><source media="(max-width:900px)" src="../assets/media/pitch-720.mp4" type="video/mp4"><source src="../assets/media/pitch-1080.mp4" type="video/mp4"></video></figure>
</div></section>'''

def award(lang, root=''):
    t=dict(en=('Where teaching skill meets the tools.','Award ceremony','University of Dar es Salaam, 28 August 2026',"Panel at the Teaching Competence Competition for Tanzanian Teachers&rsquo; Digital Technology Application, University of Dar es Salaam, 28 August 2026."),
           sw=('Ambapo ujuzi wa kufundisha hukutana na zana.','Hafla ya tuzo','Chuo Kikuu cha Dar es Salaam, 28 Agosti 2026',"Jopo kwenye Mashindano ya Umahiri wa Ufundishaji kwa Walimu wa Tanzania (matumizi ya teknolojia ya kidijitali), Chuo Kikuu cha Dar es Salaam, 28 Agosti 2026."))[lang]
    ph_=hpic('v-panel',(1600,2400),alt=t[3],sizes="(max-width:760px) 100vw, min(1200px, 88vw)").replace('assets/media/',root+'assets/media/')
    return f'''
<section class="voice" data-ch="4" data-tone="sand">
  <figure class="voice__photo shot">{ph_}</figure>
  <blockquote class="voice__q">
    <p class="voice__t" data-reveal>{t[0]}</p>
    <p class="voice__who" data-reveal><b>{t[1]}</b>{t[2]}</p>
  </blockquote>
</section>'''

NEXT={
'en':dict(k='Where next',h='Go <em>further.</em>',cards=[
   ('Facts','The full sourced picture, with every figure and link.','facts/','Read the facts',False),
   ('For teachers','Send Hi on WhatsApp and start asking. No new app to install.',WA,'Send Hi on WhatsApp',True),
   ('For partners','Help more teachers get a companion.','#join','Join Twiga',False)]),
'sw':dict(k='Hatua inayofuata',h='Endelea <em>zaidi.</em>',cards=[
   ('Ukweli','Picha kamili yenye vyanzo, na kila takwimu na kiungo (kwa Kiingereza).','../facts/','Soma ukweli',False),
   ('Kwa walimu','Tuma Hi kwenye WhatsApp uanze kuuliza. Hakuna programu mpya ya kusakinisha.',WA,'Tuma Hi kwenye WhatsApp',True),
   ('Kwa washirika','Saidia walimu zaidi wapate msaidizi.','#join','Jiunge na Twiga',False)])}
EXT=' target="_blank" rel="noopener"'
def nextcards(lang):
    t=NEXT[lang]
    li=''.join(f'<li data-reveal><a class="nx" href="{u}"{EXT if ext else ""}><span class="nx__k">{k}</span><span class="nx__p">{p}</span><span class="nx__a">{a} &rarr;</span></a></li>' for k,p,u,a,ext in t['cards'])
    return f'<section class="next" data-ch="6"><div class="next__head"><p class="lbl"><span class="lbl__t">{t["k"]}</span></p><h2 class="next__t" data-reveal>{t["h"]}</h2></div><ul class="next__l">{li}</ul></section>'

FAQ_EN=('Twiga, <em>in short.</em>',[
 ('What is Twiga?','Twiga is a free AI teaching assistant that works inside WhatsApp. It helps secondary school teachers in Tanzania prepare lessons from the TIE syllabus, explain hard ideas in new ways, and make practice questions and marking schemes for revision.'),
 ('Who is it for?',f'Teachers in Tanzanian secondary schools. Twiga is free for all Tanzanian teachers and is in beta.'),
 ('How do I start?',f'Send Hi to <a href="{WA}" target="_blank" rel="noopener">+255 743 464 912</a> on WhatsApp and answer three questions: your name, your school and the subjects you teach. Then ask Twiga anything, the way you would text a colleague. There is no new app to install.'),
 ('English or Kiswahili?','Both. Ask in the language your class needs.'),
 ('Is it always right?','No AI is. Twiga draws on the TIE textbooks and shows the sources it used, so you can check an answer before you take it into class.'),
 ('Who builds it?',f'Tanzania AI Community in Dar es Salaam, with KTH AI Society and open-source contributors. The code is open on <a href="{GH}" target="_blank" rel="noopener">GitHub</a>. Twiga won a Meta Llama Impact Grant in 2024.')])
FAQ_SW=('Twiga, <em>kwa ufupi.</em>',[
 ('Twiga ni nini?','Twiga ni msaidizi wa ufundishaji wa akili bandia (AI) anayepatikana bure kwenye WhatsApp. Anawasaidia walimu wa sekondari Tanzania kuandaa masomo kwa mtaala wa TET, kueleza mada ngumu kwa njia mpya, na kutunga maswali ya mazoezi na miongozo ya kusahihisha kwa ajili ya marudio.'),
 ('Ni kwa ajili ya nani?',f'Walimu wa shule za sekondari Tanzania. Twiga ni bure kwa walimu wote wa Tanzania, na kwa sasa yuko katika hatua ya majaribio (beta).'),
 ('Nianzeje?',f'Tuma ujumbe &ldquo;Hi&rdquo; kwenda <a href="{WA}" target="_blank" rel="noopener">+255 743 464 912</a> kwenye WhatsApp, kisha jibu maswali matatu: jina lako, shule yako na masomo unayofundisha. Baada ya hapo muulize Twiga chochote, kama unavyomtumia ujumbe mwalimu mwenzako. Hakuna programu mpya ya kusakinisha.'),
 ('Kiingereza au Kiswahili?','Vyote viwili. Uliza kwa lugha ambayo darasa lako linahitaji.'),
 ('Je, yuko sahihi kila wakati?','Hakuna AI iliyo sahihi kila wakati. Twiga anatumia vitabu vya kiada vya TET na anaonyesha vyanzo alivyotumia, ili uweze kuhakiki jibu kabla ya kulipeleka darasani.'),
 ('Nani anamjenga Twiga?',f'Tanzania AI Community ya Dar es Salaam, pamoja na KTH AI Society na wachangiaji wa programu huria. Msimbo wake uko wazi kwenye <a href="{GH}" target="_blank" rel="noopener">GitHub</a>. Twiga alishinda ruzuku ya Meta Llama Impact Grant mwaka 2024.')])
def faq(f, lbl='Questions teachers ask'):
    t,items=f
    li=''.join(f'<div class="faq__i"><h3 class="faq__q">{q}</h3><p class="faq__a">{a}</p></div>' for q,a in items)
    return f'''
<section class="faq" id="faq" data-ch="6">
  <div><p class="lbl"><span class="lbl__t">{lbl}</span></p><h2 class="faq__t">{t}</h2></div>
  <div class="faq__l">{li}</div>
</section>'''

quote=f'''
<section class="quote" id="ch07" data-ch="7">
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
    return f'<section class="credits{" credits--band" if head else ""}"{f" id=\"ch0{ch}\"" if head else ""} data-ch="{ch}">{h}'+''.join(f'''
  <div class="credits__grp"><p class="credits__k">{k}</p><div class="credits__logos">{''.join(f'<a href="{u}" target="_blank" rel="noopener"><figure><img src="{root}assets/logos/{f}" width="{w}" height="{h}" alt="{alt}" loading="lazy"><figcaption>{cap}</figcaption></figure></a>' for f,w,h,alt,cap,u in L)}</div></div>''' for k,(_,L) in zip(labels,CREDITS))+'</section>'
footer=f'''
<footer class="footwrap" data-tone="dark" data-ts="bottom 104%" data-te="bottom top" data-ch="7" id="join"><div class="foot">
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


joins_sw=[('Walimu','Tuma Hi kwenye WhatsApp',WA,'+255 743 464 912. Hakuna programu mpya ya kusakinisha.'),
('Washirika na kampuni','Saidia Twiga',SITE,'Saidia walimu zaidi wapate msaidizi.'),
('Wasanidi programu','Changia kwenye GitHub',GH,'Python, leseni ya MIT. Maombi ya maboresho yanakaribishwa.'),
('Shule na jamii','Leta Twiga shuleni kwako',SITE,'Waandae walimu wako pamoja.')]
footer_sw=f'''
<footer class="footwrap" id="join"><div class="foot">
  <div class="foot__top">
    <div class="foot__intro">
      <h2 class="foot__t">Jiunge na <em>Twiga.</em></h2>
      <p>Msaidie mwalimu mmoja, nawe unawafikia kila mwanafunzi atakayewafundisha. Yeyote uliye, kuna njia ya kusimama na walimu wa Tanzania.</p>
      <div class="foot__qr"><img src="../assets/logos/qr-whatsapp.svg" width="96" height="96" alt="Msimbo wa QR unaofungua mazungumzo ya WhatsApp na Twiga"><span>Changanua kutuma Hi<br>kwenye WhatsApp</span></div>
    </div>
    <ul class="foot__l">{''.join(f"""<li><p class="foot__k">{k}</p><a href="{u}" target="_blank" rel="noopener">{a}</a><p class="foot__p">{p}</p></li>""" for k,a,u,p in joins_sw)}</ul>
  </div>
</div></footer>'''

H_=lambda n: '#top' if n=='01' else f'#ch{n}'
menu_items=''.join(f'<li><a href="{H_(n)}"><span>[{n}]</span>{t}</a></li>' for n,t in CH)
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
<nav class="rail" aria-label="Chapter progress">{''.join(f'<a href="{H_(n)}" aria-label="{t}"><i></i></a>' for n,t in CH)}</nav>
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
<script>document.documentElement.className+=' js';if(/[?&]review=1/.test(location.search))document.documentElement.className+=' review';</script>
</head>
<body>
{chrome}
<main>
{hero_en()}{doorway('en')}{problems('en','facts/')}{what('en')}{tvoices()}{film_en}{award('en')}{credits(head='Working with Tanzania&rsquo;s curriculum institute, <em>backed by Meta.</em>',ch=5)}<div id="ch06">{faq(FAQ_EN)}{nextcards('en')}</div>{quote}
</main>
{footer}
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
  <p class="hero__q">Mwalimu anahitaji nini kando yake?</p>
  <h1 class="hero__t"><span class="ln"><span>Kila <em>mwalimu</em></span></span><span class="ln"><span>anastahili</span></span><span class="ln"><span>msaidizi</span></span></h1>
  <p class="hero__sub">Twiga ni msaidizi wa ufundishaji kwa walimu wa shule za sekondari Tanzania, kwenye WhatsApp. Ni bure.</p>
  <p class="hero__cta">{wa_pill('Tuma Hi kwenye WhatsApp')}</p>
</section>
{doorway('sw')}{problems('sw','../facts/')}{what('sw','../')}{film_sw}{award('sw','../')}
{credits(['Washirika','Kwa msaada wa','Twiga anajengwa na'],'../',head='Tunafanya kazi na taasisi ya mtaala ya Tanzania, <em>tukiungwa mkono na Meta.</em>',ch=5)}
<div id="ch06">{faq(FAQ_SW,'Maswali ya walimu')}{nextcards('sw')}</div>
{footer_sw}
</main>
<footer class="sw__foot"><p>&copy; 2026 Twiga. Programu huria chini ya leseni ya MIT.</p><p><a href="{GH}" target="_blank" rel="noopener">GitHub</a> <a href="../" hreflang="en" lang="en">English</a></p></footer>
</body>
</html>'''


# ---------- facts page: the sourced detail the homepage points to ----------
def q_(t): return f'<blockquote class="fx__q">&ldquo;{t}&rdquo;</blockquote>'
def srcs_(*l): return '<p class="fx__src">Source: '+' &middot; '.join(a_(u,n) for n,u in l)+'</p>'
FACTS_BLOCKS=[
 ('Teachers','Maths and science teachers are <em>scarcest.</em>',
  q_('The shortage of mathematics and science teachers is particularly acute in primary and secondary education. Many schools, especially in rural areas, rely on volunteer teachers.')
  +srcs_(('World Bank, <i>Strengthening Basic Education System and Improving Learning Outcomes in Tanzania</i>, 31 August 2023',WB))
  +f'<p class="fx__p">A separate, official pair of numbers, reported in <i>The Citizen</i> in 2025 and attributed there to a 2024 PO-RALG report cited in Parliament: secondary schools have &ldquo;a need for 177,436 teachers, of which only 82,517 are present.&rdquo;</p>'
  +srcs_(('The Citizen, 2025, citing a 2024 PO-RALG report',CIT_T))
  +'<p class="fx__p fx__note">These numbers are not the same series as the 128,696 secondary teachers in the national statistics on the homepage, so we do not combine them into a ratio.</p>',
  'Twiga does not hire teachers. For the teacher who is already there, it is a knowledgeable colleague in the pocket: TIE-curriculum answers, explanations and lesson plans on WhatsApp, in English or Kiswahili.'),
 ('Books','Up to <em>7 students</em> per book.',
  q_('In lower secondary schools, the PBR is higher, with civics showing a PBR of 7:1, Kiswahili at 4:1, and English, basic mathematics, and physics at 2:1.')
  +'<p class="fx__p">The same note says only 28 percent of the lower secondary textbook budget was utilized in FY2021/22. (PBR is the pupil-book ratio, citing BEMIS 2021.)</p>'
  +srcs_(('World Bank, 31 August 2023',WB)),
  'Twiga cannot print a book. It answers from Tanzania Institute of Education textbook content and names the books it draws on, so a teacher can prepare and explain from the syllabus when books do not go round.'),
 ('Labs','<em>4 in 10</em> schools lack a lab.',
  q_('Four out of every ten secondary schools in Tanzania lack the minimum laboratory infrastructure required to deliver practical science education.')
  +'<p class="fx__p">The report cites the PMO-RALG 2025/26 budget estimates: a 40.68 percent laboratory deficit. In 2024/25, 4,894 secondary schools required 14,682 laboratories; 8,710 were available, a deficit of 5,972.</p>'
  +srcs_(('The Citizen, 23 February 2026',CIT_LAB)),
  'It does not. Twiga cannot build a laboratory. At most, when a practical has to be described on the board instead of done, it can help a teacher find a clear explanation. That is not a lab.'),
 ('Training','A new curriculum, <em>little time</em> to learn it.',
  q_('...leaving most teachers of upper primary and secondary schools not yet been fully trained in the new curriculum and textbooks, let alone continuous professional development.')
  +'<p class="fx__p">This is the World Bank&rsquo;s description of the focus on early-grade teachers since the 2015 curriculum reform. It adds that in 2021 the Controller and Auditor General reported that &ldquo;more than 80 percent of Tanzania&rsquo;s teachers have not had any professional training in the past 3&ndash;5 years.&rdquo; That figure covers teachers at all levels, not secondary only.</p>'
  +srcs_(('World Bank, 31 August 2023',WB),('World Bank feature, 24 January 2023',WB_FEAT))
  +'<p class="fx__p">Progress: the national in-service programme, MEWAKA, is now &ldquo;implemented in more than half of Tanzania&rsquo;s 184 districts.&rdquo;</p>'
  +srcs_(('World Bank blog, 3 October 2024',WB_BLOG))
  +'<p class="fx__p">In Njombe Region, a study of 24 teachers found &ldquo;many teachers lack adequate training and support to implement CBC.&rdquo; One region, interviews only; it is colour, not a national rate.</p>'
  +srcs_(('Kasuga and Kalolo, <i>Cogent Education</i>, 2025',COG_CBC)),
  'Twiga is not a training programme. It can help a teacher prepare a topic from the TIE syllabus, see how it fits together, and find another way to explain an idea.'),
 ('Language','Kiswahili until Form 1, <em>then English.</em>',
  q_('The switch from Kiswahili to English as the language of instruction in secondary school, without successful transition programs, negatively impacts learning outcomes due to inadequate English language proficiency on the part of students as well as&hellip;')
  +'<p class="fx__p">The same note says failure rates in English, mathematics and science &ldquo;are high across all national examinations.&rdquo;</p>'
  +srcs_(('World Bank, 31 August 2023',WB)),
  'Ask in English or Kiswahili, and the answer comes back in the language the class needs.'),
 ('Exams','Only <em>37 percent</em> left Form 4 with a good pass.',
  q_('Of the 522,217 students (54 percent girls) who sat for the national examination at Form 4 in 2022, only 37 percent demonstrated either excellent (passed in Division 1), high (passed in Division 2), or good (passed in Division 3).')
  +'<p class="fx__p">The note adds that 20 percent still continue to fail the exam, and that three out of five students showed poor mastery (Division 4) or failed. It cites NECTA 2023.</p>'
  +srcs_(('World Bank, 31 August 2023',WB)),
  'Twiga cannot change NECTA or a national pass rate. It can write NECTA-style practice questions, a practice paper and a marking scheme, as drafts for the teacher to check and adapt.'),
]
def facts_page():
    blocks=''
    for i,(k,h,body,help_) in enumerate(FACTS_BLOCKS):
        no=k=='Labs'
        blocks+=f"""<section class="fx"><p class="lbl"><span class="lbl__t">{k}</span></p><h2 class="fx__t">{h}</h2>{body}<p class="fx__help{' fx__help--no' if no else ''}"><b>{'Where Twiga can&rsquo;t help' if no else 'Where Twiga helps'}</b>{help_}</p></section>"""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The facts behind Twiga: what holds Tanzanian secondary teachers back</title>
<meta name="description" content="Six gaps Tanzanian secondary school teachers face, each with its source, and where Twiga does and does not help.">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{SITE}/facts/">
<meta name="theme-color" content="#FBF8F2">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="../assets/fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/css/site.css">
</head>
<body class="sw facts-pg">
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{MARK}</svg>
<header class="sw__top">
  <a class="sw__brand" href="../"><svg class="top__mark" aria-hidden="true"><use href="#twiga-mark"/></svg><span>Twiga</span></a>
  <a class="pill pill--line" href="../">Back to Twiga</a>
</header>
<main>
<section class="fx fx--head"><p class="lbl"><span class="lbl__t">The facts</span></p><h1 class="fx__h1">What holds teachers back, <em>with sources.</em></h1>
<p class="fx__p fx__lead">Each figure below comes from a source we opened, with its date and link. Where a figure is about all teachers, or about one region, it says so. Twiga does not solve every gap, and this page says where it does not.</p></section>
{blocks}
<section class="fx"><p class="lbl"><span class="lbl__t">Pay, arrears and housing</span></p><h2 class="fx__t">The life around the work is <em>hard too.</em></h2>
<p class="fx__p">In Kalambo District, teachers are owed &ldquo;more than 714.02m/- in unsettled salary arrears and 402.1m/- in non-salary arrears.&rdquo; The same report cites a &ldquo;40 per cent shortfall&rdquo; in secondary teachers and says rural areas are &ldquo;underserved as many teachers tend to move to urban centres.&rdquo;</p>
{srcs_(('Daily News, 3 April 2025',DN_KAL))}
<p class="fx__p">The government said it had paid &ldquo;salary arrears for over 5,000 primary and secondary school teachers, totaling 4.75 billion Tanzanian Shillings.&rdquo;</p>
{srcs_(('The Respondents, 26 February 2025',RESP))}
<p class="fx__p">Secondary teachers in Arumeru: &ldquo;our salaries have remained stagnant since 2016.&rdquo; And: &ldquo;With no school-provided housing available, the majority of us rent homes in the village.&rdquo;</p>
{srcs_(('Mussa and Boniface, <i>Cogent Education</i>, 2025',COG_PAY))}
<p class="fx__help fx__help--no"><b>Where Twiga can&rsquo;t help</b>Twiga cannot pay a salary or build a house. It can only stand next to the teaching work itself.</p></section>
<section class="fx"><p class="lbl"><span class="lbl__t">The scale</span></p><h2 class="fx__t">One teacher&rsquo;s day, <em>multiplied.</em></h2>
<p class="fx__p">In 2024 there were 128,696 secondary school teachers and about 3.3 million students (3,314,198) in Forms 1 to 6 in 6,269 secondary schools across Tanzania Mainland. Provisional figures from the Ministry of Education, Science, Technology and Vocational Training.</p>
{srcs_(('NBS, Tanzania in Figures 2024',TIF))}</section>
<section class="fx fx--end"><p class="fx__p">Want to try Twiga?</p><p>{wa_pill()}</p></section>
</main>
<footer class="sw__foot"><p>&copy; 2026 Twiga. Open source under the MIT licence.</p><p><a href="{GH}" target="_blank" rel="noopener">GitHub</a> <a href="../">Home</a></p></footer>
</body>
</html>"""

root={'robots.txt':f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n',
 'sitemap.xml':'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+''.join(
   f'  <url><loc>{URL[l]}</loc><lastmod>{LASTMOD}</lastmod>'+''.join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{URL[a]}"/>' for a in ('en','sw'))+f'<xhtml:link rel="alternate" hreflang="x-default" href="{URL["en"]}"/></url>\n' for l in ('en','sw'))+
   ''.join(f'  <url><loc>{SITE}{p}</loc></url>\n' for p in ('/facts/','/guide/teachers','/guide/developers'))+'</urlset>\n',
 'site.webmanifest':json.dumps({'name':'Twiga','short_name':'Twiga','description':DESC['en'],'start_url':'/','display':'browser','background_color':'#FBF8F2','theme_color':'#FBF8F2',
   'icons':[{'src':'/icon-192.png','sizes':'192x192','type':'image/png'},{'src':'/icon-512.png','sizes':'512x512','type':'image/png'}]},indent=1)+'\n'}

if __name__=='__main__':
    write(H+'/page.html',page)
    write(H+'/sw.html',sw_page)
    write(H+'/facts.html',facts_page())
    os.makedirs(H+'/root',exist_ok=True)
    for k,v in root.items(): write(H+'/root/'+k,v)
