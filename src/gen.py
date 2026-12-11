import json, os, re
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
LASTMOD='2026-12-11'
WB='https://documents1.worldbank.org/curated/en/099092523030514417/pdf/P1796070183df100c082d702966387de2ed.pdf'
TIF='https://www.nbs.go.tz/uploads/statistics/documents/en-1751295876-2024_Tanzania_in_Figure_Engl.pdf'
EXT='target="_blank" rel="noopener"'

# ---------- media ----------
def pic(n, alt='', eager=False):
    w,h=S[n]; ld='eager' if eager else 'lazy'
    return (f'<picture><source type="image/webp" srcset="assets/media/{n}.webp">'
            f'<img src="assets/media/{n}.jpg" width="{w}" height="{h}" alt="{alt}" loading="{ld}" decoding="async"></picture>')
def hpic(n, widths, alt='', sizes='100vw'):
    w,h=S[f'{n}-{widths[-1]}']
    ss=lambda ext: ', '.join(f'assets/media/{n}-{W}.{ext} {W}w' for W in widths)
    return (f'<picture><source type="image/webp" srcset="{ss("webp")}" sizes="{sizes}">'
            f'<img src="assets/media/{n}-{widths[0]}.jpg" srcset="{ss("jpg")}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></picture>')
def clip(n, alt): return f'<video muted loop playsinline preload="none" poster="assets/media/{n}.jpg" data-src="assets/media/{n}.mp4" aria-label="{alt}"></video>'
def ph(kind, text): return f'<span class="ph" data-ph="{kind}">[{kind}: {text}]</span>'
def btn(label, href=WA, kind='primary'): return f'<a class="btn btn--{kind}" href="{href}" {EXT}>{label}</a>'
def label(t): return f'<p class="label">{t}</p>'
def src_i(links, word):
    return f'<span class="srci"><button class="srci__b" type="button" aria-label="{word}">i</button><span class="srci__tip" role="tooltip">{word}: {links}</span></span>'
def wb(word): return src_i(f'<a href="{WB}" {EXT}>World Bank, 2023</a>', word)
def lines(ls): return ''.join(f'<span class="ln"><span>{l}</span></span>' for l in ls)

# ---------- copy, both languages ----------
T={
'en':dict(
  lang='en', root='', other=('sw/','sw','Kiswahili'), source='Source',
  chapters=['The belief','The gaps','What Twiga is','The film','Join'],
  community='Tanzania AI Community', join_wa='Join on WhatsApp', top='Back to top',
  brand_aria='Twiga, back to top', rail_aria='Chapter progress', chapter='Chapter',
  hero_t=['A teaching','companion for','every teacher'], hero_aria='A teaching companion for every teacher',
  hero_sub='Twiga is a teaching companion for Tanzania&rsquo;s secondary school teachers, on WhatsApp.',
  watch='Watch what Twiga is',
  hero_alt='A teacher teaching and talking with students in a Tanzanian secondary classroom',
  belief_t='A skilled teacher, given the right support at the right moment, can do extraordinary things for a classroom.',
  gaps_t='The conditions teachers work in',
  gaps_p='Twiga changes none of these. It helps the teacher already there prepare lessons, find answers and set practice.',
  gaps_l=['Maths and science teachers are the scarcest, so many plan without a subject colleague.','Up to 7 students share one textbook, so teachers carry more of each lesson.','A new curriculum left little time to learn it, so teachers learn while teaching.','Lessons switch from Kiswahili to English in Form 1, so teachers explain in both.','37 percent left Form 4 with a good pass, so teachers practise NECTA questions.'],
  gaps_more='See the data and its sources', gp_t='The conditions, with sources', gp_title='The conditions Tanzania&rsquo;s secondary teachers work in, with sources',
  facts_t='That is one teacher&rsquo;s day. Now multiply it.',
  facts=[('128,696','secondary school teachers live a day like this'),('3.3<small>million</small>','students in Forms 1 to 6 learn from them'),('6,269','secondary schools across Tanzania Mainland')],
  facts_src=f'Tanzania Mainland, 2024, provisional. Source: Ministry of Education, Science and Technology, in NBS <a href="{TIF}" {EXT}>Tanzania in Figures 2024</a>.',
  rows=[
   ('Teachers','Maths and science teachers are scarcest.','A colleague in the pocket, for when there is no one else to ask.','Adults seated at desks in a classroom, seen from behind'),
   ('Books','Up to 7 students per book.','Walk into every lesson ready, from TIE textbook content.','A chalkboard with a topic written on it'),
   ('Training','A new curriculum, little time to learn it.','It is not training. It helps a teacher prepare a topic.','A teacher writing on a chalkboard'),
   ('Language','Kiswahili until Form 1, then English.','Twiga adapts to how each teacher talks, in their style and their language.','A teacher holding a phone at a wooden desk'),
   ('Exams','Only 37 percent left Form 4 with a good pass.','Close the loop with NECTA-style practice and marking schemes.','Hands writing in an exercise book')],
  proof='Twiga answers from <span class="hl">Tanzania Institute of Education textbook content</span>.',
  proof_alt='A teacher typing a question to Twiga on WhatsApp in a classroom',
  chat_alt='A Twiga WhatsApp chat on a teacher&rsquo;s phone with a classroom game for practising word stress',
  chat_cap='A class game, ready in seconds',
  pair_p='Twiga is an AI teaching companion that lives inside WhatsApp, the app teachers already use, so there is nothing new to install. A teacher sends Hi and asks. Answers come from Tanzania Institute of Education textbook content, across the full secondary curriculum, Forms 1 to 6.',
  pair_l=['Walk into every lesson ready.','A second pair of hands.','Close the loop.'],
  send_hi='Send Hi on WhatsApp',
  tv_k='Teachers, in their own words', tv_t='From the people who use&nbsp;it.',
  film_k='The film', film_t='Twiga in three minutes.', film_p='The story on this page, from the classroom to the code, in one short film.',
  film_aria='Twiga film, 3 minutes 4 seconds', film_play='Play the film', film_play_aria='Play the film, 3 minutes 4 seconds',
  fc=dict(play='Play',pause='Pause',seek='Seek',speed='Playback speed',mute='Mute',unmute='Unmute',fs='Full screen'),
  voice_alt='Panel at the Teaching Competence Competition for Tanzanian Teachers&rsquo; Digital Technology Application, University of Dar es Salaam, 28 August 2026.',
  voice_t='Where teaching skill meets the tools.', voice_k='Award ceremony', voice_w='University of Dar es Salaam, 28 August 2026',
  credits_t='Working with Tanzania&rsquo;s curriculum institute, backed by Meta.', credits_k=['Partners','Supported by','Twiga is built by'],
  faq_k='Questions teachers ask', faq_t='Twiga, in short.',
  faq=[
   ('What is Twiga?','Twiga is a free AI teaching assistant that works inside WhatsApp. It helps secondary school teachers in Tanzania prepare lessons from the TIE syllabus, explain hard ideas in new ways, and make practice questions and marking schemes for revision.'),
   ('Who is it for?','Teachers in Tanzanian secondary schools. Twiga is free for all Tanzanian teachers and is in beta.'),
   ('How do I start?',f'Send Hi to <a href="{WA}" {EXT}>+255 743 464 912</a> on WhatsApp and answer three questions: your name, your school and the subjects you teach. Then ask Twiga anything, the way you would text a colleague. There is no new app to install.'),
   ('Is it always right?','No AI is. Twiga draws on the TIE textbooks and shows the sources it used, so you can check an answer before you take it into class.'),
   ('Who builds it?',f'Tanzania AI Community in Dar es Salaam, with KTH AI Society and open-source contributors. The code is open on <a href="{GH}" {EXT}>GitHub</a>. Twiga won a Meta Llama Impact Grant in 2024.')],
  quote=['Support one teacher,','and you reach','every student','they will ever teach.'],
  quote_aria='Support one teacher, and you reach every student they will ever teach.',
  join_t='Join Twiga.', join_p='Whoever you are, there is a way to stand with Tanzania&rsquo;s teachers.',
  qr_alt='QR code that opens a WhatsApp chat with Twiga', qr_t='Scan to send Hi<br>on WhatsApp',
  joins=[('Teachers','Send Hi on WhatsApp',WA,'+255 743 464 912. No new app to install.',''),
   ('Partners and companies','Support Twiga',SITE,'Help more teachers get a companion.',ph('CONTACT','partnerships email or form')),
   ('Developers','Contribute on GitHub',GH,'Python, MIT licence. Issues welcome.',''),
   ('Schools and communities','Bring Twiga to your school',SITE,'Set your teachers up together.',ph('LINK','school sign-up page'))],
  copy='&copy; 2026 Twiga. Open source under the MIT licence.'),
'sw':dict(
  lang='sw', root='../', other=('../','en','English'), source='Chanzo',
  chapters=['Imani','Mapengo','Twiga ni nini','Filamu','Jiunge'],
  community='Tanzania AI Community', join_wa='Jiunge kwenye WhatsApp', top='Rudi juu',
  brand_aria='Twiga, rudi juu', rail_aria='Sura', chapter='Sura',
  hero_t=['Msaidizi wa','ufundishaji kwa','kila mwalimu'], hero_aria='Msaidizi wa ufundishaji kwa kila mwalimu',
  hero_sub='Twiga ni msaidizi wa ufundishaji kwa walimu wa shule za sekondari Tanzania, kwenye WhatsApp. Ni bure.',
  watch='Tazama filamu',
  hero_alt='Mwalimu akifundisha na kuzungumza na wanafunzi darasani',
  belief_t='Mwalimu mahiri, akipata msaada sahihi kwa wakati sahihi, anaweza kufanya mambo makubwa kwa darasa.',
  gaps_t='Mbali na mji, mapengo yanakua.',
  gaps_p='Siku ya mwalimu imejaa popote. Katika shule za vijijini na za umma, msaada unaomzunguka unapungua pia.',
  gaps_l=None, gaps_more='Ona jinsi Twiga anavyosaidia kwa kila pengo', gp_t='Twiga anashughulikia nini', gp_title='Twiga anashughulikia nini: mapengo yanayowazunguka walimu wa sekondari Tanzania',
  facts_t='Hiyo ni siku ya mwalimu mmoja. Sasa izidishe.',
  facts=[('128,696','walimu wa shule za sekondari wanaishi siku kama hii'),('3.3<small>milioni</small>','wanafunzi wa Kidato cha 1 hadi 6 wanajifunza kutoka kwao'),('6,269','shule za sekondari Tanzania Bara')],
  facts_src=f'Tanzania Bara, 2024, takwimu za awali. Chanzo: Wizara ya Elimu, Sayansi na Teknolojia, katika NBS <a href="{TIF}" {EXT}>Tanzania in Figures 2024</a>.',
  rows=[
   ('Walimu','Walimu wa hisabati na sayansi ndio wachache zaidi.','Mwenzako mfukoni, wakati hakuna mwingine wa kumuuliza.','Watu wazima wameketi kwenye madawati darasani, wakionekana kwa nyuma'),
   ('Vitabu','Hadi wanafunzi 7 kwa kitabu kimoja.','Ingia kila kipindi ukiwa tayari, kwa maudhui ya vitabu vya TET.','Ubao wenye mada imeandikwa'),
   ('Mafunzo','Mtaala mpya, muda mchache wa kuujifunza.','Si mafunzo. Anamsaidia mwalimu kuandaa mada.','Mwalimu akiandika ubaoni'),
   ('Lugha','Kiswahili hadi Kidato cha 1, kisha Kiingereza.','Twiga anaendana na jinsi kila mwalimu anavyozungumza, kwa mtindo na lugha yake.','Mwalimu ameshika simu mezani'),
   ('Mitihani','Asilimia 37 tu walimaliza Kidato cha 4 kwa ufaulu mzuri.','Funga mzunguko kwa mazoezi ya mtindo wa NECTA na miongozo ya kusahihisha.','Mikono ikiandika kwenye daftari')],
  proof='Twiga anajibu kutoka kwenye maudhui ya vitabu vya <span class="hl">Taasisi ya Elimu Tanzania</span>.',
  proof_alt='Mwalimu akiandika swali kwa Twiga kwenye WhatsApp darasani',
  chat_alt='Mazungumzo ya Twiga kwenye WhatsApp, kwenye simu ya mwalimu',
  chat_cap='Mchezo wa darasani, kwa sekunde',
  pair_p='Twiga ni msaidizi wa ufundishaji wa AI anayeishi ndani ya WhatsApp, programu ambayo walimu tayari wanaitumia, kwa hiyo hakuna kitu kipya cha kusakinisha. Mwalimu anatuma Hi na kuuliza. Majibu yanatoka kwenye maudhui ya vitabu vya Taasisi ya Elimu Tanzania, katika mtaala mzima wa sekondari, Kidato cha 1 hadi 6.',
  pair_l=['Ingia kila kipindi ukiwa tayari.','Jozi ya pili ya mikono.','Funga mzunguko.'],
  send_hi='Tuma Hi kwenye WhatsApp',
  tv_k='Walimu, kwa maneno yao', tv_t='Kutoka kwa walimu wenyewe.',
  film_k='Filamu', film_t='Twiga kwa dakika tatu.', film_p='Hadithi ya ukurasa huu, kutoka darasani hadi kwenye msimbo, kwenye filamu moja fupi.',
  film_aria='Filamu ya Twiga, dakika 3 na sekunde 4', film_play='Tazama filamu', film_play_aria='Tazama filamu, dakika 3 na sekunde 4',
  fc=dict(play='Cheza',pause='Sitisha',seek='Sogeza',speed='Kasi',mute='Zima sauti',unmute='Washa sauti',fs='Skrini nzima'),
  voice_alt='Jopo kwenye Mashindano ya Umahiri wa Ufundishaji kwa Walimu wa Tanzania, Chuo Kikuu cha Dar es Salaam, 28 Agosti 2026.',
  voice_t='Ambapo ujuzi wa kufundisha hukutana na zana.', voice_k='Hafla ya tuzo', voice_w='Chuo Kikuu cha Dar es Salaam, 28 Agosti 2026',
  credits_t='Tunafanya kazi na taasisi ya mtaala ya Tanzania, tukiungwa mkono na Meta.', credits_k=['Washirika','Kwa msaada wa','Twiga anajengwa na'],
  faq_k='Maswali ya walimu', faq_t='Twiga, kwa ufupi.',
  faq=[
   ('Twiga ni nini?','Twiga ni msaidizi wa ufundishaji wa akili bandia (AI) anayepatikana bure kwenye WhatsApp. Anawasaidia walimu wa sekondari Tanzania kuandaa masomo kwa mtaala wa TET, kueleza mada ngumu kwa njia mpya, na kutunga maswali ya mazoezi na miongozo ya kusahihisha kwa ajili ya marudio.'),
   ('Ni kwa ajili ya nani?','Walimu wa shule za sekondari Tanzania. Twiga ni bure kwa walimu wote wa Tanzania, na kwa sasa yuko katika hatua ya majaribio (beta).'),
   ('Nianzeje?',f'Tuma ujumbe &ldquo;Hi&rdquo; kwenda <a href="{WA}" {EXT}>+255 743 464 912</a> kwenye WhatsApp, kisha jibu maswali matatu: jina lako, shule yako na masomo unayofundisha. Baada ya hapo muulize Twiga chochote, kama unavyomtumia ujumbe mwalimu mwenzako. Hakuna programu mpya ya kusakinisha.'),
   ('Je, yuko sahihi kila wakati?','Hakuna AI iliyo sahihi kila wakati. Twiga anatumia vitabu vya kiada vya TET na anaonyesha vyanzo alivyotumia, ili uweze kuhakiki jibu kabla ya kulipeleka darasani.'),
   ('Nani anamjenga Twiga?',f'Tanzania AI Community ya Dar es Salaam, pamoja na KTH AI Society na wachangiaji wa programu huria. Msimbo wake uko wazi kwenye <a href="{GH}" {EXT}>GitHub</a>. Twiga alishinda ruzuku ya Meta Llama Impact Grant mwaka 2024.')],
  quote=['Msaidie mwalimu mmoja,','nawe unawafikia','kila mwanafunzi','atakayewafundisha.'],
  quote_aria='Msaidie mwalimu mmoja, nawe unawafikia kila mwanafunzi atakayewafundisha.',
  join_t='Jiunge na Twiga.', join_p='Yeyote uliye, kuna njia ya kusimama na walimu wa Tanzania.',
  qr_alt='Msimbo wa QR unaofungua mazungumzo ya WhatsApp na Twiga', qr_t='Changanua kutuma Hi<br>kwenye WhatsApp',
  joins=[('Walimu','Tuma Hi kwenye WhatsApp',WA,'+255 743 464 912. Hakuna programu mpya ya kusakinisha.',''),
   ('Washirika na kampuni','Saidia Twiga',SITE,'Saidia walimu zaidi wapate msaidizi.',''),
   ('Wasanidi programu','Changia kwenye GitHub',GH,'Python, leseni ya MIT. Maombi ya maboresho yanakaribishwa.',''),
   ('Shule na jamii','Leta Twiga shuleni kwako',SITE,'Waandae walimu wako pamoja.','')],
  copy='&copy; 2026 Twiga. Programu huria chini ya leseni ya MIT.'),
}
ROW_MEDIA=[lambda a:pic('st-room',a),lambda a:pic('st-board',a),lambda a:clip('c-board',a),lambda a:pic('t-handbag',a),lambda a:pic('st-books',a)]

# Card photos (3 different teachers, cropped from school-visit / teaching footage):
#   tv-lab: Rukia Butenge at a lab desk with Twiga on her phone (4K frame at 12.5s of twiga-shot-1.mp4, 18 Jul 2026, Kijitonyama).
#   tv-civics: teacher in a green circle-print dress using a phone beside a Civics Form One book (SV-004, 22 May 2026 workshop).
#   tv-board: teacher in a brown print dress with a phone, chalkboard behind (SV-002 frame 0033, 22 May 2026 workshop).
# PLACEHOLDER teacher testimonials for layout review only: invented quotes, no names (kept general on purpose).
# When the real quotes arrive, replace this list (2 or 3 entries) and set PLACEHOLDER_TEACHER_QUOTES=False.
PLACEHOLDER_TEACHER_QUOTES=True
TEACHER_QUOTES=[
    dict(photo='tv-lab', pos='55% 80%',
         en=dict(quote='I asked Twiga to turn an English comprehension passage into a fun game. My students understood the passage while they played.',
                 role='English teacher, Form 1', alt='A teacher using Twiga on a phone at a computer desk, with a textbook beside her'),
         sw=dict(quote='Nilimwomba Twiga ageuze kifungu cha ufahamu wa Kiingereza kuwa mchezo wa kufurahisha. Wanafunzi wangu walikielewa kifungu huku wakicheza.',
                 role='Mwalimu wa Kiingereza, Kidato cha 1', alt='Mwalimu akitumia Twiga kwenye simu, kwenye meza ya kompyuta, kando ya kitabu')),
    dict(photo='tv-civics', pos='55% 35%',
         en=dict(quote='I asked for another way to explain a topic my class was stuck on. Twiga gave me a second approach I could take into the room.',
                 role='Mathematics teacher, Form 4', alt='A teacher using a phone at a classroom desk, with a Civics Form One textbook on the chair'),
         sw=dict(quote='Niliomba njia nyingine ya kueleza mada ambayo darasa lilikuwa limekwama. Twiga alinipa njia ya pili nilioweza kuipeleka darasani.',
                 role='Mwalimu wa Hisabati, Kidato cha 4', alt='Mwalimu akitumia simu mezani darasani, kando ya kitabu cha Civics cha Kidato cha 1')),
    dict(photo='tv-board', pos='28% 48%',
         en=dict(quote='I asked for a short class activity for the period. It was ready on WhatsApp before I left my desk.',
                 role='English teacher, Form 1', alt='A teacher sitting at a classroom desk with a phone, a chalkboard behind her'),
         sw=dict(quote='Niliomba zoezi fupi la darasani kwa kipindi hicho. Lilikuwa tayari kwenye WhatsApp kabla sijaondoka mezani.',
                 role='Mwalimu wa Kiingereza, Kidato cha 1', alt='Mwalimu ameketi mezani darasani na simu, ubaoni nyuma yake')),
]
CREDITS=[[('tie.png',451,553,'Tanzania Institute of Education','TIE, curriculum partner, MOU signed','https://www.tie.go.tz/'),
          ('tib-ink.png',580,189,'TIB, Leibniz Information Centre for Science and Technology','TIB, research partner, MOU signed','https://www.tib.eu/en/'),
          ('aaltoai-ink.png',760,170,'Aalto AI Society','Aalto AI Society, development partner','https://www.aaltoai.com/')],
         [('meta-ink.png',230,178,'Meta','Meta, Llama Impact Grant 2024','https://www.meta.com/'),
          ('neon-ink.png',466,244,'Neon','Neon, database infrastructure','https://neon.com/')],
         [('taic-ink.png',720,182,'Tanzania AI Community','Tanzania AI Community, Dar es Salaam','https://ai.or.tz/'),
          ('kthais-ink.png',720,143,'KTH AI Society','KTH AI Society, Stockholm','https://kthais.com/')]]

# ---------- sections: each builds the same markup for either language ----------
def header(t):
    return f'''<svg width="0" height="0" style="position:absolute" aria-hidden="true">{MARK}</svg>
<div class="grain" aria-hidden="true"></div>
<header class="top"><div class="top__bar">
  <nav class="top__side top__side--l" aria-label="Twiga"><a href="https://ai.or.tz/" {EXT}>{t['community']}</a></nav>
  <a class="top__brand" href="#top" aria-label="{t['brand_aria']}"><svg class="top__mark" aria-hidden="true"><use href="#twiga-mark"/></svg><span>Twiga</span></a>
  <nav class="top__side top__side--r" aria-label="Twiga"><a href="{WA}" {EXT}>{t['join_wa']}</a><a href="{GH}" {EXT}>GitHub</a></nav>
</div></header>
<nav class="rail" aria-label="{t['rail_aria']}">{''.join(f'<a href="#ch0{i}" aria-label="{t["chapter"]} {i}: {c}"><i></i></a>' for i,c in enumerate(t['chapters'],1))}<ol class="rail__pop" aria-hidden="true">{''.join(f'<li><a href="#ch0{i}" tabindex="-1"><span>0{i}</span>{c}</a></li>' for i,c in enumerate(t['chapters'],1))}</ol></nav>'''

def hero(t):
    return f'''
<section class="hero" id="top" data-ch="0">
  <div class="hero__stage">
    <div class="hero__video"><video muted loop playsinline preload="none" poster="assets/media/hero-teach-poster.jpg" aria-label="{t['hero_alt']}"><source media="(max-width:760px)" data-src="assets/media/hero-teach-720.mp4" type="video/mp4"><source data-src="assets/media/hero-teach-1280.mp4" type="video/mp4"></video><i class="hero__shade" aria-hidden="true"></i></div>
    <div class="hero__head">
      <h1 class="hero__t" aria-label="{t['hero_aria']}">{lines(t['hero_t'])}</h1>
    </div>
    <div class="hero__cta"><svg class="hero__line" aria-hidden="true"><path/></svg><a class="btn btn--primary hero__watch" href="#ch04"><span class="hero__play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 6.5v11l9-5.5z"/></svg></span><span class="hero__wl">{t['watch']}</span></a><a class="btn btn--secondary" href="{WA}" {EXT}>{t['send_hi']}</a></div>
    <div class="hero__belief">
      <blockquote class="hero__bq"><p class="hero__bt">&ldquo;{t['belief_t']}&rdquo;</p></blockquote>
    </div>
  </div>
  <div class="hero__mark" id="ch01" data-ch="1" data-tone="dark"></div>
</section>'''

def gaps(t):
    items=t['gaps_l'] or [r[1] for r in t['rows']]
    li=''.join(f'<li data-reveal><p class="gaps__s">{x}{wb(t["source"])}</p></li>' for x in items)
    return f'''
<section class="gaps" id="ch02" data-ch="2">
  <div class="gaps__head">
    <h2 class="gaps__t" data-reveal>{t['gaps_t']}</h2>
    <p class="gaps__p" data-reveal>{t['gaps_p']}</p>
    <p class="gaps__more" data-reveal><a class="btn btn--text" href="gaps/">{t['gaps_more']}</a></p>
  </div>
  <ul class="gaps__row">{li}</ul>
</section>'''

def facts(t):
    li=''.join(f'<li data-reveal><p class="facts__n">{n}</p><p class="facts__p">{p}</p></li>' for n,p in t['facts'])
    return f'''
<section class="facts" data-tone="tint">
  <h3 class="facts__t" data-reveal>{t['facts_t']}</h3>
  <ul class="facts__l">{li}</ul>
  <p class="facts__src" data-reveal>{t['facts_src']}</p>
</section>'''

def rows(t):
    out=''
    for i,((k,fact,help_,alt),media) in enumerate(zip(t['rows'],ROW_MEDIA)):
        out+=(f'<div class="row{" row--flip" if i%2 else ""}">'
              f'<figure class="row__photo" data-reveal>{media(alt)}</figure>'
              f'<div class="row__txt" data-reveal>{label(k)}<p class="row__t">{fact}{wb(t["source"])}</p><p class="row__p">{help_}</p></div></div>')
    return f'\n<section class="rows" data-ch="2">{out}</section>'

def proof(t):
    return f'''
<section class="proof" id="ch03" data-ch="3">
  <div class="proof__bg"><video class="js-bgvid" muted loop playsinline preload="none" poster="assets/media/hero-poster.jpg" aria-label="{t['proof_alt']}"><source media="(max-width:760px)" data-src="assets/media/hero-1080.mp4" type="video/mp4"><source data-src="assets/media/hero-1920.mp4" type="video/mp4"></video></div>
  <div class="proof__card" data-reveal><p class="proof__t">{t['proof']}</p></div>
</section>
<section class="pair" data-ch="3">
  <figure class="pair__photo" data-reveal>{hpic('h-chat',(1000,1600),t['chat_alt'],'(max-width:760px) 90vw, 40vw')}<figcaption>{t['chat_cap']}</figcaption></figure>
  <div class="pair__txt">
    <p class="pair__p" data-reveal>{t['pair_p']}</p>
    <ul class="pair__l" data-reveal>{''.join(f'<li>{x}</li>' for x in t['pair_l'])}</ul>
    <p data-reveal>{btn(t['send_hi'])}</p>
  </div>
</section>'''

def tvoices(t):
    if not TEACHER_QUOTES: return ''
    cards=''.join(
        f'<figure class="tv" data-reveal><div class="tv__card">'
        f'<div class="tv__ph" style="--pos:{q["pos"]}">{pic(q["photo"],q[t["lang"]]["alt"])}</div>'
        f'<blockquote class="tv__q"><p>{q[t["lang"]]["quote"]}</p></blockquote>'
        f'<figcaption class="tv__who">{q[t["lang"]]["role"]}</figcaption></div></figure>' for q in TEACHER_QUOTES)
    note='\n<!-- PLACEHOLDER teacher testimonials: invented for layout review. Replace with real quotes. -->' if PLACEHOLDER_TEACHER_QUOTES else ''
    return f'''{note}
<section class="tvoices" data-ch="3" data-tone="tint">
  <div class="tvoices__head">{label(t['tv_k'])}<h2 class="tvoices__t" data-reveal>{t['tv_t']}</h2></div>
  <div class="tvoices__row">{cards}</div>
</section>'''

def film(t):
    f=t['fc']
    data=' '.join(f'data-l-{k}="{v}"' for k,v in f.items())
    return f'''
<section class="film" id="ch04" data-ch="4" data-tone="dark" data-ts="top 8%" data-te="bottom 92%" {data}>
  <div class="film__head">{label(t['film_k'])}<h2 class="film__t" data-reveal>{t['film_t']}</h2><p class="film__p" data-reveal>{t['film_p']}</p></div>
  <figure class="film__frame" tabindex="-1">
    <video class="film__v" controls playsinline preload="none" poster="assets/media/pitch-poster.jpg" aria-label="{t['film_aria']}"><source media="(max-width:900px)" src="assets/media/pitch-720.mp4" type="video/mp4"><source src="assets/media/pitch-1080.mp4" type="video/mp4"></video>
    <button class="film__play" aria-label="{t['film_play_aria']}"><span class="btn btn--onDark"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg>{t['film_play']}&ensp;3:04</span></button>
    <div class="fc"><button class="fc__pp" aria-label="{f['pause']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-play" d="M8 5.5v13l10.5-6.5z"/><path class="i-pause" d="M8 5.5v13M16 5.5v13"/></svg></button><span class="fc__t">0:00</span><div class="fc__bar" role="slider" tabindex="0" aria-label="{f['seek']}" aria-valuemin="0" aria-valuemax="184" aria-valuenow="0"><i class="fc__buf"></i><i class="fc__fill"></i></div><span class="fc__d">3:04</span><button class="fc__sp" aria-label="{f['speed']}">1&times;</button><button class="fc__mute" aria-label="{f['mute']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-snd" d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z"/><path class="i-on" d="M15.5 9.5a3.5 3.5 0 0 1 0 5M18 7a7 7 0 0 1 0 10"/><path class="i-off" d="M16 9.5l5 5M21 9.5l-5 5"/></svg></button><button class="fc__fs" aria-label="{f['fs']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg></button></div>
  </figure>
</section>'''

def voice(t):
    return f'''
<section class="voice" data-ch="4">
  <figure class="voice__photo" data-reveal>{hpic('v-panel',(1600,2400),t['voice_alt'],'(max-width:760px) 100vw, min(1200px, 88vw)')}</figure>
  <blockquote class="voice__q"><p class="voice__t" data-reveal>{t['voice_t']}</p><p class="voice__who" data-reveal><b>{t['voice_k']}</b>{t['voice_w']}</p></blockquote>
</section>'''

def credits(t):
    grp=''.join(f'<div class="credits__grp">{label(k)}<div class="credits__logos">'+''.join(
        f'<a href="{u}" {EXT}><figure><img src="assets/logos/{f}" width="{w}" height="{h}" alt="{alt}" loading="lazy"><figcaption>{cap}</figcaption></figure></a>' for f,w,h,alt,cap,u in L)+'</div></div>'
        for k,L in zip(t['credits_k'],CREDITS))
    return f'''
<section class="credits" data-ch="4"><h2 class="credits__t" data-reveal>{t['credits_t']}</h2>{grp}</section>'''

def faq(t):
    li=''.join(f'<div class="faq__i"><h3 class="faq__q">{q}</h3><p class="faq__a">{a}</p></div>' for q,a in t['faq'])
    return f'''
<section class="faq" id="faq" data-ch="5">
  <div class="faq__head">{label(t['faq_k'])}<h2 class="faq__t">{t['faq_t']}</h2></div>
  <div class="faq__l">{li}</div>
</section>'''

def quote(t):
    return f'''
<section class="quote" id="ch05" data-ch="5">
  <blockquote><p class="quote__t" aria-label="{t['quote_aria']}">{lines(t['quote'])}</p></blockquote>
</section>'''

def footer(t):
    o_href,o_lang,o_name=t['other']
    joins=''.join(f'<li><p class="label">{k}</p><a href="{u}" {EXT}>{a}</a><p class="foot__p">{p}</p>{x}</li>' for k,a,u,p,x in t['joins'])
    return f'''
<footer class="foot" id="join" data-ch="5" data-tone="dark" data-ts="bottom 104%" data-te="bottom top">
  <div class="foot__top">
    <div class="foot__intro">
      <h2 class="foot__t">{t['join_t']}</h2>
      <p class="foot__lead">{t['join_p']}</p>
      <div class="foot__qr"><img src="assets/logos/qr-whatsapp.svg" width="96" height="96" alt="{t['qr_alt']}"><span>{t['qr_t']}</span></div>
    </div>
    <ul class="foot__l">{joins}</ul>
  </div>
  <div class="foot__bar">
    <svg class="foot__mark" aria-hidden="true"><use href="#twiga-mark"/></svg>
    <p>{t['copy']}</p>
    <p class="foot__links"><a href="{GH}" {EXT}>GitHub</a><a href="{SITE}" {EXT}>twiga.ai.or.tz</a><a href="{o_href}" hreflang="{o_lang}" lang="{o_lang}">{o_name}</a></p>
    <a href="#top" class="foot__toplink">{t['top']}</a>
  </div>
</footer>'''

# ---------- head and SEO ----------
DESC={'en':'A free AI teaching assistant on WhatsApp for Tanzania\'s secondary school teachers. Plan lessons from the TIE syllabus, in English or Kiswahili.',
      'sw':'Msaidizi wa ufundishaji wa AI, bure kwenye WhatsApp, kwa walimu wa sekondari Tanzania. Andaa masomo kwa mtaala wa TET, kwa Kiswahili au Kiingereza.'}
TITLE={'en':'Twiga: AI teaching assistant for Tanzanian teachers, on WhatsApp',
       'sw':'Twiga: msaidizi wa AI kwa walimu wa Tanzania, kwenye WhatsApp'}
URL={'en':SITE+'/','sw':SITE+'/sw/'}
OG_ALT='Every teacher deserves a companion. Twiga, a free AI teaching assistant for Tanzania\'s secondary school teachers, on WhatsApp.'
SKY='#F4F8FB'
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
    strip=lambda h:re.sub(r'<[^>]+>','',h).replace('&ldquo;','“').replace('&rdquo;','”').replace('&rsquo;','’').strip()
    faqd={'@type':'FAQPage','@id':URL[lang]+'#faq','inLanguage':lang,'mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':strip(a)}} for q,a in T[lang]['faq']]}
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
<meta name="theme-color" content="{SKY}">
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
<script type="application/ld+json">{jsonld(lang)}</script>'''

def build(lang, page='home'):
    t=T[lang]
    if page=='gaps':
        body=(f'\n<section class="gp" id="top"><h1 class="gaps__t" data-reveal>{t["gp_t"]}</h1><p class="gaps__p" data-reveal>{t["gaps_p"]}</p></section>'
              +rows(t).replace('data-ch="2"','')+facts(t)+f'\n<section class="gp__cta" data-reveal>{btn(t["send_hi"])}</section>')
    else:
        body=hero(t)+gaps(t)+proof(t)+tvoices(t)+film(t)+voice(t)+credits(t)+faq(t)+quote(t)
    html=f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head(lang)}
<link rel="preload" href="assets/fonts/lexend.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
<script>document.documentElement.className+=' js'+(/[?&]review=1/.test(location.search)?' review':'');</script>
</head>
<body>
{header(t)}
<main>{body}
</main>
{footer(t)}
<script src="assets/vendor/gsap.min.js" defer></script>
<script src="assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="assets/js/site.js" defer></script>
</body>
</html>'''
    pre=t['root']
    if page=='gaps':
        pre='../'+pre
        html=re.sub(r'<nav class="rail".*?</nav>','',html,flags=re.S).replace('href="#top"','href="../"')
        html=re.sub(r'<title>.*?</title>',f'<title>{t["gp_title"]}</title>',html)
        html=html.replace(f'href="{URL[lang]}"',f'href="{URL[lang]}gaps/"').replace(f'content="{URL[lang]}"',f'content="{URL[lang]}gaps/"')
    return re.sub(r'(?<=["\s,])assets/', pre+'assets/', html) if pre else html

root={'robots.txt':f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n',
 'sitemap.xml':'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+''.join(
   f'  <url><loc>{URL[l]}</loc><lastmod>{LASTMOD}</lastmod>'+''.join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{URL[a]}"/>' for a in ('en','sw'))+f'<xhtml:link rel="alternate" hreflang="x-default" href="{URL["en"]}"/></url>\n' for l in ('en','sw'))+
   ''.join(f'  <url><loc>{SITE}{p}</loc></url>\n' for p in ('/gaps/','/sw/gaps/','/guide/teachers','/guide/developers'))+'</urlset>\n',
 'site.webmanifest':json.dumps({'name':'Twiga','short_name':'Twiga','description':DESC['en'],'start_url':'/','display':'browser','background_color':SKY,'theme_color':SKY,
   'icons':[{'src':'/icon-192.png','sizes':'192x192','type':'image/png'},{'src':'/icon-512.png','sizes':'512x512','type':'image/png'}]},indent=1)+'\n'}

if __name__=='__main__':
    write(H+'/page.html',build('en'))
    write(H+'/sw.html',build('sw'))
    write(H+'/gaps.html',build('en','gaps'))
    write(H+'/sw-gaps.html',build('sw','gaps'))
    os.makedirs(H+'/root',exist_ok=True)
    for k,v in root.items(): write(H+'/root/'+k,v)
