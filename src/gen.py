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
  chapters=['The belief','The gaps','The film','What Twiga is','Join'],
  community='Tanzania AI Community', join_wa='Join on WhatsApp', top='Back to top',
  brand_aria='Twiga, back to top', rail_aria='Chapter progress', chapter='Chapter',
  hero_t=['An AI assistant','for every teacher','in Tanzania.'], hero_aria='An AI assistant for every teacher in Tanzania.',
  hero_sub='Twiga is a teaching companion for Tanzania&rsquo;s secondary school teachers, on WhatsApp.',
  watch='Watch what Twiga is',
  hero_alt='A teacher teaching and talking with students in a Tanzanian secondary classroom',
  belief_t='A skilled teacher, given the right support at the right moment, can do extraordinary things for a classroom.',
  gaps_t='The conditions teachers work in',
  gaps_p='For most Tanzanian secondary teachers, this is a normal&nbsp;week.',
  gaps_l=['Maths and science teachers are hard to find, so many teach more than two classes on their own.','Books are few, so teachers find simpler ways to explain each idea with what the class has.','The new curriculum asks for a new way of teaching, and teachers are expected to adapt as they go.','Teachers often explain every lesson twice because students switch from Kiswahili to English in Form 1.','Only 37 percent pass Form 4 well. Teachers set past questions and mark them, week after week.'],
  gaps_more='See the data and its sources', gp_t='The conditions, with sources', gp_title='The conditions Tanzania&rsquo;s secondary teachers work in, with sources',
  facts_t='That is one teacher&rsquo;s day. Now multiply it.',
  facts=[('128,696','secondary school teachers live a day like this'),('3.3<small>million</small>','students in Forms 1 to 6 learn from them'),('695','teachers have already asked Twiga for help')],
  facts_src=f'Tanzania Mainland, 2024, provisional. Source: Ministry of Education, Science and Technology, in NBS <a href="{TIF}" {EXT}>Tanzania in Figures 2024</a>. Teachers using Twiga: Twiga usage data, December 2026.',
  gaps_tw={0:'Among teachers using Twiga, 45% teach three or more classes and one in four teach five or more.',1:'Textbook search is what teachers ask Twiga for most: 2,183 times, about four times any other request.',3:'Before Twiga answered in Kiswahili, teachers wrote to it in Kiswahili or by voice note more than 190 times.'}, gaps_tw_src='Twiga usage data, December 2026',
  rows=[
   ('Teachers','Maths and science teachers are scarcest.','A colleague in the pocket, for when there is no one else to ask.','Adults seated at desks in a classroom, seen from behind'),
   ('Books','Up to 7 students per book.','Walk into every lesson ready, from TIE textbook content.','A chalkboard with a topic written on it'),
   ('Training','A new curriculum, little time to learn it.','It is not training. It helps a teacher prepare a topic.','A teacher writing on a chalkboard'),
   ('Language','Kiswahili until Form 1, then English.','Twiga adapts to how each teacher talks, in their style and their language.','A teacher holding a phone at a wooden desk'),
   ('Exams','Only 37 percent left Form 4 with a good pass.','Close the loop with NECTA-style practice and marking schemes.','Hands writing in an exercise book')],
  send_hi='Send Hi on WhatsApp',
  ft=dict(t='How Twiga helps you teach.',
    slides=[{'slug': 'twiga-what-to-teach', 'poster': 1, 'name': 'Preparing a scheme of work', 'title': 'Twiga lists the syllabus topics in order, ready for your scheme of work.'}, {'slug': 'twiga-requesting-lesson-plan', 'poster': 1, 'name': 'Writing a lesson plan', 'title': 'Twiga writes your lesson plan for the time and materials you have.'}, {'slug': 'twiga-how-not-what', 'poster': 3, 'name': 'Bringing a topic to life', 'title': 'Twiga suggests everyday examples that bring a topic to life for your students.'}, {'slug': 'twiga-activities-and-games', 'poster': 3, 'name': 'Planning a class activity', 'title': 'Twiga gives you class activities that work even without materials.'}, {'slug': 'twiga-difficult-questions', 'poster': 1, 'name': 'Preparing for a sensitive question', 'title': 'Twiga helps you prepare a balanced answer to sensitive questions your students may ask.'}, {'slug': 'twiga-mock-exams', 'poster': 5, 'name': 'Making a practice exam', 'title': 'Twiga prepares NECTA-style practice exams with a marking scheme.'}],
    facts=['Every answer shows its source.', 'You can send voice notes.', 'Nothing to install. It is on WhatsApp.', 'Free. You pay only your usual data.', 'For secondary school, Forms 1 to 6.'],
    prev='Previous',next='Next',play='Play',pause='Pause',seek='Seek'),
  tv_k='Teachers, in their own words', tv_t='From the people who use&nbsp;it.',
  film_k='The film', film_t='Meet Twiga.', film_p='A three-minute story, from the classroom to the code.',
  film_aria='Twiga film, 3 minutes 4 seconds', film_play='Play the film', film_play_aria='Play the film, 3 minutes 4 seconds',
  fc=dict(play='Play',pause='Pause',seek='Seek',speed='Playback speed',mute='Mute',unmute='Unmute',fs='Full screen',resume='Resume the film',ccon='Subtitles on',ccoff='Subtitles off'),
  voice_alt='Panel at the Teaching Competence Competition for Tanzanian Teachers&rsquo; Digital Technology Application, University of Dar es Salaam, 28 August 2026.',
  voice_t='Where teaching skill meets the tools.', voice_k='Award ceremony', voice_w='University of Dar es Salaam, 28 August 2026',
  stories_t='Stories', stories=[
    ('v-panel',(1600,2400),'Award ceremony','University of Dar es Salaam, 28 August 2026','Where teaching skill meets the tools.','The Teaching Competence Competition for Tanzanian teachers&rsquo; use of digital technology.','',''),
    ('st-indabax',(800,1280),'Deep Learning IndabaX Tanzania 2026','UN House, Dar es Salaam, 8 December 2026','Twiga at the largest AI event in Tanzania.','The panel, the UN&rsquo;s offer and the five teams that won.','https://www.linkedin.com/pulse/twiga-ai-largest-event-tanzania-inside-deep-learning-indabax-n1qne/','Read the story')],
  stories_alt2='Speakers and organisers at the Tanzania AI Forum side event of Deep Learning IndabaX Tanzania 2026, UN House, Dar es Salaam.',
  credits_t='Partners', team_t='The team', team_r=dict(lead='Founder and lead developer',fund='Tanzania AI Community Director',comms='Communications and programs lead',eng='Engineer',engd='Engineer and design',engdata='Engineer and data',techlead='Engineer, KTH AI Society',backend='Backend developer',fullstack='Full-stack developer',engaudio='Engineer and audio',web='Engineering Nexus'), team_gh='GitHub profile of', team_li='LinkedIn profile of', team_all='Show more',team_less='Show less', credits_k=['Partners','Supported by','Twiga is built by'],
  faq_k='Questions teachers ask', faq_t='Twiga, in short.',
  faq=[
   ('What is Twiga?','Twiga is a free AI teaching assistant that works inside WhatsApp. It helps secondary school teachers in Tanzania prepare lessons from the TIE syllabus, explain hard ideas in new ways, and make practice questions and marking schemes for revision.'),
   ('Who is it for?','Teachers in Tanzanian secondary schools. Twiga is free for all Tanzanian teachers and is in beta.'),
   ('How do I start?',f'Send Hi to <a href="{WA}" {EXT}>+255 743 464 912</a> on WhatsApp and answer three questions: your name, your school and the subjects you teach. Then ask Twiga anything, the way you would text a colleague. There is no new app to install.'),
   ('Is it always right?','No AI is. Twiga draws on the TIE textbooks and shows the sources it used, so you can check an answer before you take it into class.'),
   ('Who builds it?',f'Tanzania AI Community in Dar es Salaam, with KTH AI Society and open-source contributors. The code is open on <a href="{GH}" {EXT}>GitHub</a>. Twiga won a Meta Llama Impact Grant in 2024.')],
  quote=['Support one teacher,','reach every student.'],
  quote_aria='Support one teacher, reach every student.',
  sup=dict(kind='How would you like to partner?',kinds=[
   ('Funding partner','Grants or sponsorship for Twiga\u2019s growth.'),
   ('Implementation partner','NGOs and programs that help roll Twiga out to teachers.'),
   ('School partner','Schools that pilot Twiga and give teacher feedback.'),
   ('Government and curriculum partner','Education offices and curriculum bodies that guide content and reach.'),
   ('Research partner','Labs and universities that study Twiga\u2019s impact on teaching and learning.'),
   ('Individual researcher','Academics who want to collaborate on studies or papers.'),
   ('Technology partner','Companies offering cloud, AI models, data or connectivity.'),
   ('Content partner','Publishers and educators who contribute verified learning materials.'),
   ('Community and events partner','Groups that co-host teacher trainings, hackathons and AI events.')],
  school_msg='We would like to bring Twiga to our school.&#10;&#10;School name: &#10;Region: &#10;Number of teachers: ',email='Your email',email_ex='name@organisation.org',msg_ex='For example: We run teacher trainings in Mwanza and would like to introduce Twiga to 200 teachers next term. Or: Our university wants to study how Twiga changes lesson planning. Or: Reach out to ZXY Organization, they are providing funding.',msg='How would you like to support Twiga?',send='Send',note='This opens your email app with your message ready to send.',subject='Supporting Twiga'),
  join_t='Join Twiga.', join_p='Whoever you are, there is a way to stand with Tanzania&rsquo;s teachers.',
  qr_alt='QR code that opens a WhatsApp chat with Twiga', qr_t='Scan to send Hi<br>on WhatsApp',
  joins=[('Teachers','Send Hi on WhatsApp',WA,'+255 743 464 912. No new app to install.',''),
   ('Partners and companies','Visit Tanzania AI Community','https://ai.or.tz/','The open-source community leading Twiga.',''),
   ('Developers','Contribute on GitHub',GH,'Python, MIT licence. Issues welcome.',''),
   ('Schools and communities','Bring Twiga to your school','#support','Set your teachers up together.','')],
  copy='&copy; 2026 Twiga. Open source under the MIT licence.'),
'sw':dict(
  lang='sw', root='../', other=('../','en','English'), source='Chanzo',
  chapters=['Imani','Mapengo','Filamu','Twiga ni nini','Jiunge'],
  community='Tanzania AI Community', join_wa='Jiunge kwenye WhatsApp', top='Rudi juu',
  brand_aria='Twiga, rudi juu', rail_aria='Sura', chapter='Sura',
  hero_t=['Msaidizi wa AI','kwa kila mwalimu','nchini Tanzania.'], hero_aria='Msaidizi wa AI kwa kila mwalimu nchini Tanzania.',
  hero_sub='Twiga ni msaidizi wa ufundishaji kwa walimu wa shule za sekondari Tanzania, kwenye WhatsApp. Ni bure.',
  watch='Tazama filamu',
  hero_alt='Mwalimu akifundisha na kuzungumza na wanafunzi darasani',
  belief_t='Mwalimu mahiri, akipata msaada sahihi kwa wakati sahihi, anaweza kufanya mambo makubwa kwa darasa.',
  gaps_t='Mbali na mji, mapengo yanakua.',
  gaps_p='Kwa walimu wengi wa sekondari Tanzania, hii ndiyo wiki ya&nbsp;kawaida.',
  gaps_l=['Walimu wa hisabati na sayansi ni wachache, hivyo wengi hufundisha zaidi ya madarasa mawili peke yao.','Vitabu ni vichache, hivyo walimu hutafuta njia rahisi za kueleza kila wazo kwa kile darasa lilicho nacho.','Mtaala mpya unadai njia mpya ya kufundisha, na walimu wanatarajiwa kuizoea huku wakiendelea kufundisha.','Walimu mara nyingi hueleza kila somo mara mbili kwa sababu wanafunzi huhamia kutoka Kiswahili kwenda Kiingereza katika Kidato cha 1.','Asilimia 37 tu hufaulu vizuri Kidato cha 4. Walimu hutoa maswali ya mitihani iliyopita na kuyasahihisha, wiki baada ya wiki.'], gaps_more='Ona jinsi Twiga anavyosaidia kwa kila pengo', gp_t='Twiga anashughulikia nini', gp_title='Twiga anashughulikia nini: mapengo yanayowazunguka walimu wa sekondari Tanzania',
  facts_t='Hiyo ni siku ya mwalimu mmoja. Sasa izidishe.',
  facts=[('128,696','walimu wa shule za sekondari wanaishi siku kama hii'),('3.3<small>milioni</small>','wanafunzi wa Kidato cha 1 hadi 6 wanajifunza kutoka kwao'),('695','walimu tayari wamemwomba Twiga msaada')],
  facts_src=f'Tanzania Bara, 2024, takwimu za awali. Chanzo: Wizara ya Elimu, Sayansi na Teknolojia, katika NBS <a href="{TIF}" {EXT}>Tanzania in Figures 2024</a>. Walimu wanaotumia Twiga: takwimu za matumizi ya Twiga, Desemba 2026.',
  gaps_tw={0:'Kati ya walimu wanaotumia Twiga, asilimia 45 hufundisha madarasa matatu au zaidi, na mmoja kati ya wanne hufundisha matano au zaidi.',1:'Kutafuta kwenye vitabu vya kiada ndicho walimu humwomba Twiga zaidi: mara 2,183, karibu mara nne ya ombi lingine lolote.',3:'Kabla Twiga hajaanza kujibu kwa Kiswahili, walimu walimwandikia kwa Kiswahili au kwa ujumbe wa sauti zaidi ya mara 190.'}, gaps_tw_src='Takwimu za matumizi ya Twiga, Desemba 2026',
  rows=[
   ('Walimu','Walimu wa hisabati na sayansi ndio wachache zaidi.','Mwenzako mfukoni, wakati hakuna mwingine wa kumuuliza.','Watu wazima wameketi kwenye madawati darasani, wakionekana kwa nyuma'),
   ('Vitabu','Hadi wanafunzi 7 kwa kitabu kimoja.','Ingia kila kipindi ukiwa tayari, kwa maudhui ya vitabu vya TET.','Ubao wenye mada imeandikwa'),
   ('Mafunzo','Mtaala mpya, muda mchache wa kuujifunza.','Si mafunzo. Anamsaidia mwalimu kuandaa mada.','Mwalimu akiandika ubaoni'),
   ('Lugha','Kiswahili hadi Kidato cha 1, kisha Kiingereza.','Twiga anaendana na jinsi kila mwalimu anavyozungumza, kwa mtindo na lugha yake.','Mwalimu ameshika simu mezani'),
   ('Mitihani','Asilimia 37 tu walimaliza Kidato cha 4 kwa ufaulu mzuri.','Funga mzunguko kwa mazoezi ya mtindo wa NECTA na miongozo ya kusahihisha.','Mikono ikiandika kwenye daftari')],
  send_hi='Tuma Hi kwenye WhatsApp',
  ft=dict(t='Jinsi Twiga anavyokusaidia kufundisha.',
    slides=[{'slug': 'twiga-what-to-teach', 'poster': 1, 'name': 'Kuandaa azimio la kazi', 'title': 'Twiga anaorodhesha mada za muhtasari kwa mpangilio, tayari kwa azimio lako la kazi.'}, {'slug': 'twiga-requesting-lesson-plan', 'poster': 1, 'name': 'Kuandika andalio la somo', 'title': 'Twiga anaandika andalio lako la somo kulingana na muda na vifaa ulivyonavyo.'}, {'slug': 'twiga-how-not-what', 'poster': 3, 'name': 'Kuifanya mada ieleweke', 'title': 'Twiga anapendekeza mifano ya kila siku inayoifanya mada ieleweke kwa wanafunzi wako.'}, {'slug': 'twiga-activities-and-games', 'poster': 3, 'name': 'Kupanga shughuli ya darasa', 'title': 'Twiga anakupa shughuli za darasa zinazofanya kazi hata bila vifaa.'}, {'slug': 'twiga-difficult-questions', 'poster': 1, 'name': 'Kujiandaa kwa swali nyeti', 'title': 'Twiga anakusaidia kuandaa jibu lenye uwiano kwa maswali nyeti ambayo wanafunzi wako wanaweza kuuliza.'}, {'slug': 'twiga-mock-exams', 'poster': 5, 'name': 'Kutunga mtihani wa mazoezi', 'title': 'Twiga anaandaa mitihani ya mazoezi ya mtindo wa NECTA, pamoja na mwongozo wa kusahihisha.'}],
    facts=['Kila jibu linaonyesha chanzo chake.', 'Unaweza kutuma ujumbe wa sauti.', 'Hakuna cha kusakinisha. Yuko kwenye WhatsApp.', 'Ni bure. Unalipa data yako ya kawaida tu.', 'Kwa sekondari, Kidato cha 1 hadi 6.'],
    prev='Iliyotangulia',next='Inayofuata',play='Cheza',pause='Sitisha',seek='Sogeza'),
  tv_k='Walimu, kwa maneno yao', tv_t='Kutoka kwa walimu wenyewe.',
  film_k='Filamu', film_t='Kutana na Twiga.', film_p='Hadithi ya dakika tatu, kutoka darasani hadi kwenye msimbo.',
  film_aria='Filamu ya Twiga, dakika 3 na sekunde 4', film_play='Tazama filamu', film_play_aria='Tazama filamu, dakika 3 na sekunde 4',
  fc=dict(play='Cheza',pause='Sitisha',seek='Sogeza',speed='Kasi',mute='Zima sauti',unmute='Washa sauti',fs='Skrini nzima',resume='Endelea kutazama',ccon='Washa manukuu',ccoff='Zima manukuu'),
  voice_alt='Jopo kwenye Mashindano ya Umahiri wa Ufundishaji kwa Walimu wa Tanzania, Chuo Kikuu cha Dar es Salaam, 28 Agosti 2026.',
  voice_t='Ambapo ujuzi wa kufundisha hukutana na zana.', voice_k='Hafla ya tuzo', voice_w='Chuo Kikuu cha Dar es Salaam, 28 Agosti 2026',
  stories_t='Habari', stories=[
    ('v-panel',(1600,2400),'Hafla ya tuzo','Chuo Kikuu cha Dar es Salaam, 28 Agosti 2026','Ambapo ujuzi wa kufundisha hukutana na zana.','Mashindano ya Umahiri wa Ufundishaji kwa matumizi ya teknolojia ya kidijitali kwa walimu wa Tanzania.','',''),
    ('st-indabax',(800,1280),'Deep Learning IndabaX Tanzania 2026','UN House, Dar es Salaam, 8 Desemba 2026','Twiga kwenye tukio kubwa zaidi la AI nchini Tanzania.','Jopo, ofa ya Umoja wa Mataifa na timu tano zilizoshinda.','https://www.linkedin.com/pulse/twiga-ai-largest-event-tanzania-inside-deep-learning-indabax-n1qne/','Soma habari')],
  stories_alt2='Wazungumzaji na waandaaji kwenye tukio la Tanzania AI Forum la Deep Learning IndabaX Tanzania 2026, UN House, Dar es Salaam.',
  credits_t='Washirika', team_t='Timu', team_r=dict(lead='Mwanzilishi na msanidi mkuu',fund='Mkurugenzi wa Tanzania AI Community',comms='Kiongozi wa mawasiliano na programu',eng='Mhandisi',engd='Mhandisi na ubunifu',engdata='Mhandisi na data',techlead='Mhandisi, KTH AI Society',backend='Msanidi wa backend',fullstack='Msanidi wa full-stack',engaudio='Mhandisi na sauti',web='Kiini cha Uhandisi'), team_gh='Wasifu wa GitHub wa', team_li='Wasifu wa LinkedIn wa', team_all='Ona zaidi',team_less='Ona machache', credits_k=['Washirika','Kwa msaada wa','Twiga anajengwa na'],
  faq_k='Maswali ya walimu', faq_t='Twiga, kwa ufupi.',
  faq=[
   ('Twiga ni nini?','Twiga ni msaidizi wa ufundishaji wa akili bandia (AI) anayepatikana bure kwenye WhatsApp. Anawasaidia walimu wa sekondari Tanzania kuandaa masomo kwa mtaala wa TET, kueleza mada ngumu kwa njia mpya, na kutunga maswali ya mazoezi na miongozo ya kusahihisha kwa ajili ya marudio.'),
   ('Ni kwa ajili ya nani?','Walimu wa shule za sekondari Tanzania. Twiga ni bure kwa walimu wote wa Tanzania, na kwa sasa yuko katika hatua ya majaribio (beta).'),
   ('Nianzeje?',f'Tuma ujumbe &ldquo;Hi&rdquo; kwenda <a href="{WA}" {EXT}>+255 743 464 912</a> kwenye WhatsApp, kisha jibu maswali matatu: jina lako, shule yako na masomo unayofundisha. Baada ya hapo muulize Twiga chochote, kama unavyomtumia ujumbe mwalimu mwenzako. Hakuna programu mpya ya kusakinisha.'),
   ('Je, yuko sahihi kila wakati?','Hakuna AI iliyo sahihi kila wakati. Twiga anatumia vitabu vya kiada vya TET na anaonyesha vyanzo alivyotumia, ili uweze kuhakiki jibu kabla ya kulipeleka darasani.'),
   ('Nani anamjenga Twiga?',f'Tanzania AI Community ya Dar es Salaam, pamoja na KTH AI Society na wachangiaji wa programu huria. Msimbo wake uko wazi kwenye <a href="{GH}" {EXT}>GitHub</a>. Twiga alishinda ruzuku ya Meta Llama Impact Grant mwaka 2024.')],
  quote=['Msaidie mwalimu mmoja,','uwafikie wanafunzi wote.'],
  quote_aria='Msaidie mwalimu mmoja, uwafikie wanafunzi wote.',
  sup=dict(kind='Ungependa kushirikiana nasi vipi?',kinds=[
   ('Mshirika wa ufadhili','Ruzuku au udhamini kwa ukuaji wa Twiga.'),
   ('Mshirika wa utekelezaji','Mashirika na programu zinazosaidia kumfikisha Twiga kwa walimu.'),
   ('Shule mshirika','Shule zinazomjaribu Twiga na kutoa maoni ya walimu.'),
   ('Mshirika wa serikali na mtaala','Ofisi za elimu na taasisi za mtaala zinazoongoza maudhui na ufikiaji.'),
   ('Mshirika wa utafiti','Maabara na vyuo vikuu vinavyochunguza athari ya Twiga katika ufundishaji na ujifunzaji.'),
   ('Mtafiti binafsi','Wanataaluma wanaotaka kushirikiana katika tafiti au makala.'),
   ('Mshirika wa teknolojia','Kampuni zinazotoa huduma za wingu, modeli za AI, data au mtandao.'),
   ('Mshirika wa maudhui','Wachapishaji na waelimishaji wanaochangia nyenzo za kujifunzia zilizothibitishwa.'),
   ('Mshirika wa jamii na matukio','Vikundi vinavyoandaa pamoja mafunzo ya walimu, hackathon na matukio ya AI.')],
  school_msg='Tungependa kuleta Twiga shuleni kwetu.&#10;&#10;Jina la shule: &#10;Mkoa: &#10;Idadi ya walimu: ',email='Barua pepe yako',email_ex='jina@taasisi.org',msg_ex='Kwa mfano: Tunaendesha mafunzo ya walimu Mwanza na tungependa kuwatambulisha walimu 200 kwa Twiga muhula ujao. Au: Chuo kikuu chetu kinataka kuchunguza jinsi Twiga anavyobadilisha maandalizi ya masomo. Au: Wasiliana na Shirika la ZXY, wanatoa ufadhili.',msg='Ungependa kumsaidia Twiga vipi?',send='Tuma',note='Hii itafungua programu yako ya barua pepe ikiwa na ujumbe wako tayari kutumwa.',subject='Kumsaidia Twiga'),
  join_t='Jiunge na Twiga.', join_p='Yeyote uliye, kuna njia ya kusimama na walimu wa Tanzania.',
  qr_alt='Msimbo wa QR unaofungua mazungumzo ya WhatsApp na Twiga', qr_t='Changanua kutuma Hi<br>kwenye WhatsApp',
  joins=[('Walimu','Tuma Hi kwenye WhatsApp',WA,'+255 743 464 912. Hakuna programu mpya ya kusakinisha.',''),
   ('Washirika na kampuni','Tembelea Tanzania AI Community','https://ai.or.tz/','Jumuiya ya programu huria inayomwongoza Twiga.',''),
   ('Wasanidi programu','Changia kwenye GitHub',GH,'Python, leseni ya MIT. Maombi ya maboresho yanakaribishwa.',''),
   ('Shule na jamii','Leta Twiga shuleni kwako','#support','Waandae walimu wako pamoja.','')],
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
# partners in display order: TIE, Meta and Neon first
CREDITS=[[('tie.png',451,553,'Tanzania Institute of Education','TIE, curriculum partner, MOU signed','https://www.tie.go.tz/'),
          ('meta-color.png',230,178,'Meta','Meta, Llama Impact Grant 2024','https://www.meta.com/'),
          ('neon-color.png',466,244,'Neon','Neon, database infrastructure','https://neon.com/'),
          ('taic-color.png',720,182,'Tanzania AI Community','Tanzania AI Community, Dar es Salaam','https://ai.or.tz/'),
          ('kthais-ink.png',720,143,'KTH AI Society','KTH AI Society, Stockholm','https://kthais.com/'),
          ('aaltoai-ink.png',760,170,'Aalto AI Society','Aalto AI Society, development partner','https://www.aaltoai.com/')]]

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
    <div class="hero__cta"><svg class="hero__line" aria-hidden="true"><path/></svg><a class="btn btn--primary hero__watch" href="#ch03"><span class="hero__play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 6.5v11l9-5.5z"/></svg></span><span class="hero__wl">{t['watch']}</span></a><a class="btn btn--secondary" href="{WA}" {EXT}>{t['send_hi']}</a></div>
    <div class="hero__belief">
      <blockquote class="hero__bq"><p class="hero__bt">&ldquo;{t['belief_t']}&rdquo;</p></blockquote>
    </div>
  </div>
  <div class="hero__mark" id="ch01" data-ch="1" data-tone="dark"></div>
</section>'''

# ── conditions section: map, five conditions, one chart each ──
NBS='https://www.nbs.go.tz/uploads/statistics/documents/en-1790933026-Statistical%20Abstract%202025.pdf'
def cwb(pg, word): return src_i(f'<a href="{WB}" {EXT}>World Bank, 2023</a>, {pg}', word)

def c_bars(rows, mx, ref=None):
    out=[]
    for r in rows:
        if r=='gap': out.append('<div class="bars__gap"></div>'); continue
        n,v,cls=(r+('',))[:3]; w=v/mx*100
        out.append(f'<div class="bar {cls}"><span>{n}</span><div><i style="width:{w:.2f}%"></i><em style="left:{w:.2f}%">{v}</em></div></div>')
    rr=f'<div class="ref" style="--x:{ref[0]/mx}"><span class="ref__l">{ref[1]}</span></div>' if ref else ''
    return f'<div class="bars{" bars--ref" if ref else ""}">{"".join(out)}{rr}</div>'

def c_split(parts):
    bar=''.join(f'<i style="width:{p}%;background:{c}"></i>' for p,c,_,_ in parts)
    lab=''.join(f'<span style="width:{p}%;padding-right:12px">{f"<b>{big}</b>" if big else ""}{tx}</span>' for p,_,big,tx in parts)
    return f'<div class="split">{bar}</div><div class="split__l">{lab}</div>'

def c_timeline(pts, lo, hi):
    return '<div class="tl">'+''.join(f'<div class="tl__p{" hi" if h else ""}" style="left:{(y-lo)/(hi-lo)*100}%"><b>{y}</b><span>{tx}</span></div>' for y,tx,h in pts)+'</div>'

def c_years(k):
    cells=''.join(f'<i class="{"k" if n<7 else "e"}{" x" if n==8 else ""}" style="--n:{n}"></i>' for n in range(11))
    nums=''.join(f'<span style="--n:{n}">{n+1 if n<7 else n-6}</span>' for n in range(11))
    return (f'<div class="yrs"><p class="yrs__g" style="grid-column:1/8"><b>Kiswahili</b>{k[0]}</p>'
            f'<p class="yrs__g" style="grid-column:8/12"><b>{k[1]}</b>{k[2]}</p>'
            f'<div class="yrs__c">{cells}</div><div class="yrs__n">{nums}</div>'
            f'<p class="yrs__x"><b>{k[3]}</b>{k[4]}</p></div>')

PTR={'Katavi':94,'Geita':82,'Shinyanga':78,'Kigoma':77,'Simiyu':75,'Arusha':51,'Iringa':50,'Njombe':43,'Kilimanjaro':37}
CN={
 'en':dict(
  tip=('students per school','pupils per teacher','Not in these tables'),
  aria="Map of Tanzania's regions, shaded by students per school in 2025",
  call='Schools here are the largest in the country. The Twiga study observed classes in three of them.',
  cap='Students per school, by region, 2025. Hover a region for pupils per teacher, 2022.',
  t=['Pupils per teacher in government schools, by region, 2022','Students per textbook, 2021','What teachers were trained for, and what they teach','The language students are taught in, year by year','Form 4 results, 2022: 522,217 candidates'],
  std='Standard: 45', one='One each', subj=['Civics','Kiswahili','English','Basic maths','Physics'],
  tl=['The curriculum the teacher certificate course still follows','The competency-based curriculum in schools','School-based teacher training begins'],
  t3b='Teachers reached by in-service training in the past 3 to 5 years, 2021',
  sp3=[('Under 20%','reached'),('More than 80%','not yet reached')],
  yrs=['Standard 1 to 7','English','Form 1 to 4','More than 80%','fail English and mathematics at the Form 2 exam'],
  sp5=['Division 1 to 3: excellent, high or good','Division 4 or fail'],
  c=['The five regions with the most pupils per teacher, and the four with the fewest. Only Kilimanjaro and Njombe meet the government standard of 45.',
     'In 2021/22, only 28 percent of the budget for these textbooks was used.',
     'Training for teachers already in the classroom has been funded project by project. Since the 2015 curriculum, it has focused on early-grade teachers. A national school-based programme began in 2022.',
     'The switch comes without enough preparation in English, and it has been criticised for lowering results in the later school years.',
     'Over the years, 3 in every 5 candidates have shown poor or failed mastery of the curriculum.']),
 'sw':dict(
  tip=('wanafunzi kwa shule','wanafunzi kwa mwalimu','Haimo kwenye jedwali hili'),
  aria='Ramani ya mikoa ya Tanzania, kwa rangi kulingana na wanafunzi kwa shule, 2025',
  call='Shule za hapa ndizo kubwa zaidi nchini. Utafiti wa Twiga ulifuatilia madarasa katika shule tatu kati yake.',
  cap='Wanafunzi kwa shule, kwa mkoa, 2025. Weka kielekezi juu ya mkoa kuona wanafunzi kwa mwalimu, 2022.',
  t=['Wanafunzi kwa mwalimu katika shule za serikali, kwa mkoa, 2022','Wanafunzi kwa kitabu cha kiada, 2021','Walimu walichofundishwa, na wanachofundisha','Lugha ya kufundishia, mwaka kwa mwaka','Matokeo ya kidato cha nne, 2022: watahiniwa 522,217'],
  std='Kiwango: 45', one='Kimoja kila mmoja', subj=['Uraia','Kiswahili','Kiingereza','Hisabati','Fizikia'],
  tl=['Mtaala ambao kozi ya astashahada ya ualimu bado inaufuata','Mtaala wa umahiri shuleni','Mafunzo ya walimu shuleni yanaanza'],
  t3b='Walimu waliofikiwa na mafunzo kazini katika miaka 3 hadi 5 iliyopita, 2021',
  sp3=[('Chini ya 20%','wamefikiwa'),('Zaidi ya 80%','bado hawajafikiwa')],
  yrs=['Darasa la 1 hadi la 7','Kiingereza','Kidato cha 1 hadi cha 4','Zaidi ya 80%','hushindwa Kiingereza na hisabati katika mtihani wa kidato cha pili'],
  sp5=['Daraja la 1 hadi la 3: bora, juu au nzuri','Daraja la 4 au kushindwa'],
  c=['Mikoa mitano yenye wanafunzi wengi zaidi kwa mwalimu, na minne yenye wachache zaidi. Ni Kilimanjaro na Njombe pekee inayofikia kiwango cha serikali cha 45.',
     'Mwaka 2021/22, ni asilimia 28 tu ya bajeti ya vitabu hivi iliyotumika.',
     'Mafunzo kwa walimu walioko kazini yamefadhiliwa mradi kwa mradi. Tangu mtaala wa 2015, yamejikita kwa walimu wa madarasa ya awali. Programu ya kitaifa ya mafunzo shuleni ilianza mwaka 2022.',
     'Mabadiliko haya huja bila maandalizi ya kutosha ya Kiingereza, na yamelaumiwa kwa kushusha matokeo katika miaka ya baadaye ya shule.',
     'Kwa miaka mingi, watahiniwa 3 kati ya kila 5 wameonyesha umahiri hafifu au kushindwa kumudu mtaala.'])}

def gaps(t):
    k=CN[t['lang']]; w=t['source']
    nbs=src_i(f'<a href="{NBS}" {EXT}>NBS, Statistical Abstract 2025</a>, table 12.15, page 115: average students per school, government and non-government secondary schools, from BEST 2025. Pupils per teacher: World Bank, 2023, figure 8, page 13: government primary schools, from BEST 2022', w)
    th=src_i('Oldensand, <i>Developing a RAG system for automatic question generation: a case study in the Tanzanian education sector</i>, KTH, 2024, chapter 5, pages 38–42: three secondary schools in Dar es Salaam, one public and two private', w)
    s=k['subj']
    pt=[(n,PTR[n],'hi' if n=='Katavi' else '') for n in ['Katavi','Geita','Shinyanga','Kigoma','Simiyu']]+['gap']+[(n,PTR[n],'ok' if PTR[n]<=45 else '') for n in ['Arusha','Iringa','Njombe','Kilimanjaro']]
    charts=[
      (c_bars(pt,100,(45,k['std'])), cwb('figure 8, page 13: government primary schools, 2022, from BEST 2022', w)),
      (c_bars([(s[0],7,'hi'),(s[1],4),(s[2],2),(s[3],2),(s[4],2)],8,(1,k['one'])), cwb('page 20: lower secondary pupil-textbook ratios, from BEMIS 2021; budget used in FY2021/22', w)),
      (c_timeline([(2009,k['tl'][0],False),(2015,k['tl'][1],True),(2022,k['tl'][2],False)],2006,2025)
        +f'<p class="ch__t" style="margin-top:var(--s6)">{k["t3b"]}</p>'
        +c_split([(20,'var(--lake)',*k['sp3'][0]),(80,'var(--lake-12)',*k['sp3'][1])]),
       cwb('pages 15–16 and 22; the training figure is from the Controller and Auditor General, 2021', w)),
      (c_years(k['yrs']), cwb('pages 22–23: the switch from Kiswahili to English, its effect on results, and Standard 7 and Form 2 as exam years; Form 2 results, page 6', w)),
      (c_split([(37,'var(--lake)','37%',k['sp5'][0]),(63,'var(--lake-12)','63%',k['sp5'][1])]), cwb('page 11: Form 4 national examination (CSEE), 2022', w))]
    def fig(i,extra=''):
        chart,src=charts[i]
        tw=t['gaps_tw'].get(i)  # what Twiga itself has seen, under the national figure
        tw=f'<p class="ch__tw">{tw} <span>{t["gaps_tw_src"]}</span></p>' if tw else ''
        return f'<figure class="ch{extra}" data-i="{i+1}"><p class="ch__t">{k["t"][i]}</p>{chart}<p class="ch__c">{k["c"][i]}{src}</p>{tw}</figure>'
    items=t['gaps_l'] or [r[1] for r in t['rows']]
    steps=''.join(f'\n      <li class="cn__st" data-i="{i+1}"><p class="gaps__s">{x}</p>{fig(i," ch--in")}</li>' for i,x in enumerate(items[:5]))
    stage=''.join(fig(i) for i in range(5))
    return f'''
<section class="cn" id="ch02" data-ch="2" data-tip-s="{k['tip'][0]}" data-tip-p="{k['tip'][1]}" data-tip-none="{k['tip'][2]}">
  <div class="cn__g">
    <div class="cn__l" id="cn-cl">
      <div class="cn__head">
      <div class="cn__t" id="cn-ha"><h2 class="gaps__t">{t['gaps_t']}</h2></div>
      <div class="cn__lede" id="cn-hb">
        <p class="gaps__p">{t['gaps_p']}</p>
      </div>
      <div class="cn__pts" id="cn-pts"></div>
      </div>
      <ol class="cn__steps" id="cn-steps">{steps}
      </ol>
    </div>
    <div class="cn__r" id="cn-stage">
      <div class="cn__ind" id="cn-ind" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
      <figure class="cmap on" id="cn-cmap" data-i="0">
        <div class="cmap__m">
          <svg id="cn-svg" role="img" aria-label="{k['aria']}"></svg>
          <div class="cmap__call" id="cn-call"><b>Dar es Salaam</b>{k['call']}{th}</div>
        </div>
        <div class="cmap__tip" id="cn-tip"></div>
        <figcaption class="ch__c cmap__cap">{k['cap']}{nbs}</figcaption>
      </figure>
      {stage}
    </div>
  </div>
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

# how Twiga helps you teach: the guide's real chats, played in a carousel (engine in site.js, chats in offers-chats.js)
FT_ICONS=['<path d="M2 4h6a4 4 0 0 1 4 4v13a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v13a3 3 0 0 1 3-3h7z"/>', '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M19 10v1a7 7 0 0 1-14 0v-1"/><path d="M12 18v4"/>', '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/>', '<path d="M2 20h.01"/><path d="M7 20v-4"/><path d="M12 20v-8"/><path d="M17 20V8"/><path d="M22 20V4"/>', '<path d="M21.4 10.9a1 1 0 0 0 0-1.8l-8.6-3.9a2 2 0 0 0-1.6 0L2.6 9.1a1 1 0 0 0 0 1.8l8.6 3.9a2 2 0 0 0 1.6 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>']
# partner-type icons for the support form, simple 24px line drawings in the order of sup['kinds']
_P=lambda d:'<svg class="sup__ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'+d+'</g></svg>'
SUP_ICONS=[_P(d) for d in [
 '<circle cx="12" cy="12" r="8.5"/><path d="M14.5 9.2c-.5-.8-1.4-1.2-2.5-1.2-1.4 0-2.5.8-2.5 1.9 0 2.6 5.2 1.4 5.2 4.2 0 1.1-1.2 1.9-2.7 1.9-1.1 0-2.1-.5-2.6-1.3M12 6.5V8M12 16v1.5"/>',   # funding
 '<path d="M4 14l4-4 3 2 5-5"/><path d="M13 7h3v3"/><path d="M4 19h16"/>',                                                                                                   # implementation
 '<path d="M3 10l9-5 9 5-9 5-9-5z"/><path d="M7 12.5V17c1.5 1.3 3.2 2 5 2s3.5-.7 5-2v-4.5"/>',                                                                           # school
 '<path d="M3 20h18M5 20V10M9 20V10M15 20V10M19 20V10M3 10h18L12 4 3 10z"/>',                                                                                               # government
 '<path d="M9 3h6M10 3v6l-5 9a1.5 1.5 0 0 0 1.3 2.2h11.4A1.5 1.5 0 0 0 19 18l-5-9V3"/><path d="M7.5 14h9"/>',                                                               # research
 '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c.8-3.6 3.6-6 7-6s6.2 2.4 7 6"/>',                                                                                           # individual
 '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3M10 10h4v4h-4z"/>',                                       # technology
 '<path d="M5 4h11l3 3v13H5z"/><path d="M9 10h6M9 14h6M9 18h3"/>',                                                                                                         # content
 '<circle cx="8" cy="9" r="3"/><circle cx="16" cy="9" r="3"/><path d="M2.5 19c.6-3 2.8-5 5.5-5s4.9 2 5.5 5M13 14.3c1-.2 2-.3 3-.3 2.7 0 4.9 2 5.5 5"/>',                   # community
]]
ARROW='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def ft(t):
    import html as _h, json as _j
    f=t['ft']
    facts=''.join(f'<li><span class="fx__ic" aria-hidden="true"><svg viewBox="0 0 24 24">{i}</svg></span><span>{x}</span></li>' for i,x in zip(FT_ICONS,f['facts']))
    slides=_h.escape(_j.dumps(f['slides'],ensure_ascii=False),quote=True)
    lbl=_h.escape(_j.dumps(dict(play=f['play'],pause=f['pause'],seek=f['seek']),ensure_ascii=False),quote=True)
    return f'''
<section class="fx" id="ch04" data-ch="4" aria-labelledby="fx-t" data-slides="{slides}" data-l="{lbl}">
  <h2 class="fx__t" id="fx-t">{f['t']}</h2>
  <div class="fx__car"></div>
  <div class="fx__ctl"><button class="fx__btn fx__btn--prev fx__btn--sm" type="button" aria-label="{f['prev']}">{ARROW}</button><div class="fx__prog"></div><button class="fx__btn fx__btn--next fx__btn--sm" type="button" aria-label="{f['next']}">{ARROW}</button></div>
  <div class="fx__bar">
    <div class="fx__cap" aria-live="polite"><h3 class="fx__ct"></h3></div>
    <div class="fx__nav"><button class="fx__btn fx__btn--prev" type="button" aria-label="{f['prev']}">{ARROW}</button><button class="fx__btn fx__btn--next" type="button" aria-label="{f['next']}">{ARROW}</button></div>
  </div>
  <div class="fx__foot"><ul class="fx__facts">{facts}</ul><p class="fx__go">{btn(t['send_hi'])}</p></div>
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
<section class="tvoices" data-ch="4" data-tone="tint">
  <div class="tvoices__head">{label(t['tv_k'])}<h2 class="tvoices__t" data-reveal>{t['tv_t']}</h2></div>
  <div class="tvoices__row">{cards}</div>
</section>'''

# the film's opening card, drawn sharp: the mark in outline, in our colours: an evergreen ring and giraffe on sky, no filled disc; the size and place of the film's first frame
FILM_MARK=read(H+'/../shared/logos/twiga-mark.svg').replace('<svg ','<svg class="film__mark" aria-hidden="true" focusable="false" ',1).replace('class="lg-disc"','fill="none" stroke="currentColor" stroke-width="22"').replace('class="lg-ink"','fill="currentColor"')
def film(t):
    f=t['fc']
    data=' '.join(f'data-l-{k}="{v}"' for k,v in f.items())
    # subtitles: both languages; the page's own language is the default track
    tracks=''.join(f'<track kind="subtitles" srclang="{l}" label="{n}" src="assets/media/pitch-{l}.vtt"{" default" if l==t["lang"] else ""}>' for l,n in [('en','English'),('sw','Kiswahili')])
    return f'''
<section class="film" id="ch03" data-ch="3" data-tone="tint" {data}>
  <i class="film__snap" aria-hidden="true"></i><i class="film__snap film__snap--end" aria-hidden="true"></i>
  <div class="film__stick">
  <div class="film__head">{label(t['film_k'])}<h2 class="film__t" data-reveal>{t['film_t']}</h2><p class="film__p" data-reveal>{t['film_p']}</p></div>
  <figure class="film__frame" tabindex="-1">
    <video class="film__v" controls playsinline preload="none" poster="assets/media/pitch-poster.jpg" aria-label="{t['film_aria']}"><source media="(max-width:900px)" src="assets/media/pitch-720.mp4" type="video/mp4"><source src="assets/media/pitch-1080.mp4" type="video/mp4">{tracks}</video><div class="film__cc" aria-hidden="true"></div>
    <button class="film__play" aria-label="{t['film_play_aria']}">{FILM_MARK}<span class="btn btn--primary"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg><span class="film__go">{t['film_play']}&ensp;3:04</span><span class="film__re">{f['resume']}</span></span><span class="film__tag" aria-hidden="true">{t['film_k']}</span></button>
    <div class="fc"><button class="fc__pp" aria-label="{f['pause']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-play" d="M8 5.5v13l10.5-6.5z"/><path class="i-pause" d="M8 5.5v13M16 5.5v13"/></svg></button><span class="fc__t">0:00</span><div class="fc__bar" role="slider" tabindex="0" aria-label="{f['seek']}" aria-valuemin="0" aria-valuemax="184" aria-valuenow="0"><i class="fc__buf"></i><i class="fc__fill"></i></div><span class="fc__d">3:04</span><button class="fc__sp" aria-label="{f['speed']}">1&times;</button><button class="fc__cc" aria-label="{f['ccoff']}"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M10.5 10.2a2.2 2.2 0 1 0 0 3.6M17 10.2a2.2 2.2 0 1 0 0 3.6"/></svg></button><button class="fc__mute" aria-label="{f['mute']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-snd" d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z"/><path class="i-on" d="M15.5 9.5a3.5 3.5 0 0 1 0 5M18 7a7 7 0 0 1 0 10"/><path class="i-off" d="M16 9.5l5 5M21 9.5l-5 5"/></svg></button><button class="fc__fs" aria-label="{f['fs']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg></button></div>
  </figure>
  </div>
</section>'''

def stories(t):
    # stories: one card each, photo, where and when, a title, one line, and a link when there is a write-up
    alts=[t['voice_alt'],t['stories_alt2']]
    def card(k,st):
        n,ws,kick,when,title,line,url,more=st
        pic=hpic(n,ws,alts[k],'(max-width:760px) 100vw, 44vw')
        link=f'<a class="st__go" href="{url}" {EXT}>{more}<span aria-hidden="true"> &rarr;</span></a>' if url else ''
        return f'<li class="st__c"><figure class="st__p">{pic}</figure><p class="st__k"><b>{kick}</b>{when}</p><h3 class="st__t">{title}</h3><p class="st__d">{line}</p>{link}</li>'
    return f'''
<section class="st" id="stories" data-ch="4">
  <h2 class="credits__t" data-reveal>{t['stories_t']}</h2>
  <ul class="st__l" data-reveal>{''.join(card(k,x) for k,x in enumerate(t['stories']))}</ul>
</section>'''

# partner details, from twiga-site's SponsorsPartners (descriptions there, without dashes)
PARTNER_INFO={
 'tie.png':('Tanzania Institute of Education','Tanzania’s national curriculum body.','Curriculum partner, MOU signed'),
 'aaltoai-ink.png':('Aalto AI Society','Student-led AI society at Aalto University.','Development partner'),
 'meta-color.png':('Meta','Llama Impact Grant Innovation Award, 2024.','Grant award winner'),
 'neon-color.png':('Neon','Database sponsor powering Twiga’s data.','Infrastructure partner'),
 'taic-color.png':('Tanzania AI Community','The open-source community leading Twiga.','Community partner'),
 'kthais-ink.png':('KTH AI Society','AI society at KTH Royal Institute of Technology.','Development partner')}
def credits(t):
    # partners: big logos standing on their own, each with its name, what it does for Twiga and its role
    P=[x for L in CREDITS for x in L]
    items=''.join(f'<li><a class="pt__logo" href="{u}" {EXT}><img{" class=\"tall\"" if h>w else (" class=\"wordy\"" if f.startswith(("aaltoai","kthais")) else "")} src="assets/logos/{f}" width="{w}" height="{h}" alt="{alt}" loading="lazy"></a><h3 class="pt__n">{PARTNER_INFO[f][0]}</h3><p class="pt__d">{PARTNER_INFO[f][1]}</p><p class="pt__r">{PARTNER_INFO[f][2]}</p></li>' for f,w,h,alt,cap,u in P)
    return f'''
<section class="credits" id="partners" data-ch="4">
  <h2 class="credits__t" data-reveal>{t['credits_t']}</h2>
  <ul class="pt" data-reveal>{items}</ul>
</section>'''

# the team, from the Twiga repo's contributors (.all-contributorsrc) plus Eddie and Nuh; names, roles and LinkedIn from their GitHub and LinkedIn profiles (Dec 2026)
TEAM=[('jurmy24','Victor Oldensand','lead','https://www.linkedin.com/in/victor-oldensand/'),
      ('EssaMohamedali','Essa Mohamedali','fund','https://www.linkedin.com/in/essa-mohamedali/'),
      ('Annagrace1704','Annagrace Malamsha','comms','https://www.linkedin.com/in/annagracem/'),
      ('eddiegulay','Eddie Gulay','web','https://www.linkedin.com/in/edgargulay/'),
      ('alvaro-mazcu','Álvaro Mazcuñán Herreros','eng','https://www.linkedin.com/in/alvaro-mazcu-herreros/'),
      ('Ben-Temming','Ben Temming','eng','https://www.linkedin.com/in/ben-temming/'),
      ('adricalm','Adrià Calm','eng','https://www.linkedin.com/in/adria-calm/'),
      ('Nuh0804','Nuh Buhero','backend','https://www.linkedin.com/in/nuh-saidi-buhero-3690a2281/'),
      ('fredygerman','Fredy Mgimba','fullstack','https://www.linkedin.com/in/fredy-german-mgimba-174081146/'),
      ('JohanL01','Johan Liu','engd','https://www.linkedin.com/in/johan-liu-5b8991245/'),
      ('Bhargavvvvvv','Bhargav Joshi','eng','https://www.linkedin.com/in/bhargavvjoshii/'),
      ('SimonProjekt','Simon','engdata',''),
      ('Erikbou','Erik Boustedt','engdata','https://www.linkedin.com/in/erik-boustedt-985625194/'),
      ('iamrobzy','Robert Skoglund','techlead','https://www.linkedin.com/in/robert-skoglund-4420a3171/'),
      ('MommeAbbas','Mohammed Abbas','eng','https://www.linkedin.com/in/mohammedabbas1/'),
      ('wjunwei2001','Wang Junwei','eng','https://www.linkedin.com/in/wang-junwei/'),
      ('Silvia-00','Silvia Mosca','engaudio','https://www.linkedin.com/in/silvia-mosca-0920112a0/')]


GH_ICON='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .3a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2.2c-3.3.7-4-1.4-4-1.4-.6-1.4-1.4-1.8-1.4-1.8-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 0-.8.4-1.3.7-1.6-2.7-.3-5.5-1.3-5.5-6 0-1.2.5-2.3 1.3-3.1-.2-.4-.6-1.6 0-3.2 0 0 1-.3 3.4 1.2a11.5 11.5 0 0 1 6 0c2.3-1.5 3.3-1.2 3.3-1.2.6 1.6.2 2.8 0 3.2.9.8 1.3 1.9 1.3 3.2 0 4.6-2.8 5.6-5.5 5.9.5.4.9 1.1.9 2.2v3.3c0 .3.1.7.8.6A12 12 0 0 0 12 .3"/></svg>'
LI_ICON='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20.4 20.5h-3.6v-5.6c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9v5.7H9.4V9h3.4v1.6c.5-.9 1.6-1.8 3.4-1.8 3.6 0 4.3 2.4 4.3 5.5v6.2zM5.3 7.4a2.1 2.1 0 1 1 0-4.2 2.1 2.1 0 0 1 0 4.2zm1.8 13.1H3.6V9h3.5v11.5zM22.2 0H1.8C.8 0 0 .8 0 1.7v20.6c0 .9.8 1.7 1.8 1.7h20.4c1 0 1.8-.8 1.8-1.7V1.7C24 .8 23.2 0 22.2 0z"/></svg>'
def team(t):
    # one row that drifts sideways as a marquee: the list is drawn twice so the loop has no seam; the copy is hidden from screen readers and the keyboard
    def items(copy,people=None):
        tab=' tabindex="-1"' if copy else ''
        return ''.join(f'''<li{' aria-hidden="true"' if copy else ''}><img class="tm__p" src="assets/media/team-{u.lower()}.jpg" width="240" height="240" alt="" loading="lazy"><h3 class="tm__n">{n}</h3><p class="tm__r">{t['team_r'][r]}</p><p class="tm__l"><a href="https://github.com/{u}" {EXT}{tab} aria-label="{t['team_gh']} {n}">{GH_ICON}</a>{f'<a href="{l}" {EXT}{tab} aria-label="{t["team_li"]} {n}">{LI_ICON}</a>' if l else ''}</p></li>''' for u,n,r,l in (people or TEAM))
    # the first nine people drift past as a marquee (drawn twice so the loop has no seam; the copy is hidden from screen
    # readers and the keyboard). "Show more" swaps in a track of the whole team, "Show less" swaps back.
    lead=TEAM[:9]
    return f'''
<section class="team" id="team" data-ch="4">
  <div class="tm-h"><h2 class="credits__t" data-reveal>{t['team_t']}</h2><div class="tm-x"><button class="tm-x__b" type="button" aria-expanded="false" aria-controls="tm-main tm-all" data-more="{t['team_all']}" data-less="{t['team_less']}" data-count="+{len(TEAM)-9}"><span class="tm-x__c">+{len(TEAM)-9}</span> <span class="tm-x__l">{t['team_all']}</span></button></div></div>
  <div class="tm-run tm-run--main" id="tm-main" data-reveal><ul class="tm">{items(False,lead)}{items(True,lead)}</ul></div>
  <div class="tm-run tm-run--all" id="tm-all" hidden><ul class="tm">{items(False)}{items(True)}</ul></div>

</section>'''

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

SUPPORT_TO='edgar@ai.or.tz'
def support(t):
    # under the quote: an email and a message; sending opens the visitor's email app addressed to the team (no server)
    f=t['sup']
    return f'''
<section class="sup" id="support" data-ch="5">
  <form class="sup__f" data-school="{f['school_msg']}" data-to="{SUPPORT_TO}" data-subject="{f['subject']}" data-reveal>
    <label class="sup__l" for="sup-e">{f['email']}</label>
    <input class="sup__i" id="sup-e" name="email" type="email" autocomplete="email" placeholder="{f['email_ex']}" required>
    <fieldset class="sup__k"><legend class="sup__l">{f['kind']}</legend><div class="sup__ks">{''.join(f'<label class="sup__o"><input type="checkbox" name="kind" value="{n}">{SUP_ICONS[i]}<span><b>{n}</b>{d}</span></label>' for i,(n,d) in enumerate(f['kinds']))}</div></fieldset>
    <label class="sup__l" for="sup-m">{f['msg']}</label>
    <textarea class="sup__i sup__m" id="sup-m" name="message" rows="5" placeholder="{f['msg_ex']}" required></textarea>
    <div class="sup__go"><button class="btn btn--primary" type="submit">{f['send']}</button><p class="sup__n">{f['note']}</p></div>
  </form>
</section>'''

def footer(t):
    o_href,o_lang,o_name=t['other']
    joins=''.join(f'<li><p class="label">{k}</p><a href="{u}" {"data-fill=school" if u=="#support" else EXT}>{a}</a><p class="foot__p">{p}</p>{x}</li>' for k,a,u,p,x in t['joins'])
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
        body=hero(t)+gaps(t)+film(t)+ft(t)+tvoices(t)+credits(t)+team(t)+stories(t)+faq(t)+'<div class="qs">'+quote(t)+support(t)+'</div>'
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
{'' if page=='gaps' else '<script src="assets/js/tz-map.js" defer></script>'}
<script src="assets/js/offers-chats.js" defer></script>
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
