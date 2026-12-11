/* Twiga v3. One story, read at the reader's own pace: native scroll, one hero zoom, reveals that play once. */
(function(){
  var html=document.documentElement;
  var rm=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(rm) html.classList.add('rm');
  var $=function(s,c){return (c||document).querySelector(s)}, $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
  var mobile=window.matchMedia('(max-width:760px)').matches;

  /* ---------- header: links either side of the mark, on hover, on tap (touch) or as a timed peek ---------- */
  var topBar=$('.top__bar'), mark=$('.top__mark');
  function openLinks(o){fitCap();topBar.classList.toggle('open',o);html.classList.toggle('menu-open',o)}
  /* the capsule: on once the page has scrolled; when the links show it spans from the first link to the last */
  function fitCap(){
    var a=$$('.top__side a'); if(!a.length) return;
    var first=at(a[0]), last=a[a.length-1], end=at(last).x+last.offsetWidth+20;
    topBar.style.setProperty('--cap-l',(first.x-20)+'px'); topBar.style.setProperty('--cap-w',(end-first.x+20)+'px');
  }
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(fitCap); addEventListener('resize',fitCap);
  /* the header condenses on scroll (the gap beside the mark narrows), so the capsule is refitted once that settles and on each hover */
  topBar.addEventListener('transitionend',function(e){if(e.target===topBar&&e.propertyName==='column-gap')fitCap()});
  topBar.addEventListener('pointerenter',fitCap);
  var capTick=false;
  function onCap(){capTick=false;html.classList.toggle('scrolled',scrollY>24)}
  addEventListener('scroll',function(){if(!capTick){capTick=true;requestAnimationFrame(onCap)}},{passive:true}); onCap();
  var peekT;
  function peekLinks(wait){
    if(!window.matchMedia('(hover:hover) and (min-width:761px)').matches) return;
    clearTimeout(peekT);
    peekT=setTimeout(function(){fitCap();topBar.classList.add('peek');peekT=setTimeout(function(){topBar.classList.remove('peek')},10000)},wait);
  }
  /* scrolling up when already at the top shows the links again */
  addEventListener('wheel',function(e){if(e.deltaY<0&&scrollY<=0)peekLinks(0)},{passive:true});
  $('.top__brand').addEventListener('click',function(e){
    if(!window.matchMedia('(hover:none)').matches) return;
    if(topBar.classList.contains('open')) return openLinks(false);
    e.preventDefault(); openLinks(true);
  });
  document.addEventListener('click',function(e){if(!topBar.contains(e.target))openLinks(false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')openLinks(false)});
  /* desktop: the line beside the mark travels under the hovered or focused link, and home again when that side is left.
     Positions come from the offset chain, so the links' slide-in transform never skews them. */
  var brand=$('.top__brand'), travels=window.matchMedia('(hover:hover) and (min-width:761px)');
  var restTop={};
  function at(el){var x=0,y=0;while(el&&el!==topBar){x+=el.offsetLeft;y+=el.offsetTop;el=el.offsetParent}return {x:x,y:y}}
  function travel(a){
    if(!travels.matches) return;
    var left=!!a.closest('.top__side--l'), k=left?'l':'r', s=getComputedStyle(brand,left?'::before':'::after');
    var b=at(brand), p=at(a), w=a.offsetWidth;
    var dx=left?p.x+w-(b.x+brand.offsetWidth-parseFloat(s.right)):p.x-(b.x+parseFloat(s.left));
    if(restTop[k]==null) restTop[k]=parseFloat(s.top);
    var dy=p.y+a.offsetHeight-1-(b.y+restTop[k]);
    brand.style.setProperty('--dx-'+k,dx+'px'); brand.style.setProperty('--dy-'+k,dy+'px'); brand.style.setProperty('--lw-'+k,w+'px');
    brand.classList.toggle('go-'+k,brand.classList.contains('tr-'+k)); brand.classList.add('tr-'+k);
  }
  $$('.top__side').forEach(function(side){
    var k=side.classList.contains('top__side--l')?'l':'r';
    function home(){brand.classList.remove('tr-'+k,'go-'+k)}
    $$('a',side).forEach(function(a){a.addEventListener('pointerenter',function(){travel(a)});a.addEventListener('focus',function(){travel(a)})});
    side.addEventListener('pointerleave',home);
    side.addEventListener('focusout',function(e){if(!side.contains(e.relatedTarget))home()});
  });

  /* ---------- opening: on a session's first load (flagged in the head) the mark travels from the centre to the header.
     Arriving mid-page, a hidden tab, or anything the reader does ends it at once in the final state.
     Resize is not a stop: browsers fire it on their own while loading (scrollbars), and the travel is to the header, not a measured point. ---------- */
  var firstLoad=html.classList.contains('intro'), opening=firstLoad, openingTl=null, liftCover=function(){}, showContent=function(){};
  if(opening) clearTimeout(window.twSafe);
  var STOPS=['wheel','touchstart','keydown','pointerdown','scroll'];
  function watchStops(on){
    STOPS.forEach(function(t){(on?addEventListener:removeEventListener)(t,endOpening,{passive:true})});
    document[on?'addEventListener':'removeEventListener']('visibilitychange',endOpening);
  }
  /* the nav settles first (mark home, label, lines, links); the page content follows once it has.
     If the reader cut the opening short, the content comes at once. */
  function endOpening(e){
    if(!opening) return; opening=false; watchStops(false);
    if(openingTl) openingTl.progress(1);
    html.classList.remove('intro','intro-l'); mark.style.transform='';
    liftCover();
    peekLinks(0);
    setTimeout(function(){showContent()},e&&e.type?0:500);
  }
  if(opening){ if(scrollY>0||document.hidden) endOpening(); else watchStops(true); }

  /* videos: load and play only when visible */
  var vids=$$('video[data-src]');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;
      if(e.isIntersecting){ if(!v.src){v.src=v.dataset.src} if(!rm){var p=v.play(); if(p&&p.catch)p.catch(function(){})} } else if(!v.paused) v.pause();
    })},{rootMargin:'200px 0px'});
    vids.forEach(function(v){io.observe(v)});
  } else vids.forEach(function(v){v.src=v.dataset.src});


  /* full-bleed background videos (proof band): same lazy source load as the hero, play while on screen */
  $$('video.js-bgvid').forEach(function(v){
    function load(){ if(v.dataset.loaded) return; v.dataset.loaded='1'; $$('source[data-src]',v).forEach(function(s){s.src=s.dataset.src}); v.load(); }
    if('IntersectionObserver' in window){
      new IntersectionObserver(function(es){
        if(es[0].isIntersecting){ load(); if(!rm){var p=v.play(); if(p&&p.catch)p.catch(function(){})} }
        else if(!v.paused) v.pause();
      },{rootMargin:'200px 0px'}).observe(v);
    } else load();
  });

  /* hero video: the first thing on screen, so it is fetched as soon as the page starts; plays only while on screen */
  var hv=$('.hero__video video');
  function loadHero(){
    if(!hv||hv.dataset.loaded) return; hv.dataset.loaded='1';
    $$('source[data-src]',hv).forEach(function(s){s.src=s.dataset.src});
    hv.load();
    if('IntersectionObserver' in window) new IntersectionObserver(function(es){if(es[0].isIntersecting){var p=hv.play();if(p&&p.catch)p.catch(function(){})}else hv.pause()}).observe(hv);
  }

  /* WhatsApp pill: appears once "What Twiga is" comes in, and steps aside wherever the page
     already shows its own Send Hi button, the closing quote or the footer */
  (function(){
    var pill=$('.wapill'); if(!pill) return;
    var start=$('.proofwrap');
    function onScroll(){html.classList.toggle('wa-on',start?start.getBoundingClientRect().top<innerHeight*.6:scrollY>innerHeight)}
    var tick=false; addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(function(){tick=false;onScroll()})}},{passive:true});
    addEventListener('resize',onScroll); onScroll();
    var blockers=$$('main .pill--red, .pair .pill--red, .quote, .footwrap').filter(function(el){return !pill.contains(el)});
    if(!('IntersectionObserver' in window)||!blockers.length) return;
    var seen=new Set();
    var io=new IntersectionObserver(function(es){
      es.forEach(function(e){e.isIntersecting?seen.add(e.target):seen.delete(e.target)});
      html.classList.toggle('wa-hide',seen.size>0);
    },{rootMargin:'0px 0px -8% 0px'});
    blockers.forEach(function(el){io.observe(el)});
  })();

  /* source i: tap to open on touch screens, tap elsewhere to close */
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.srci__b');
    $$('.srci.open').forEach(function(x){if(!b||x!==b.parentNode)x.classList.remove('open')});
    if(b) b.parentNode.classList.toggle('open');
  });

  /* film: custom minimal controls (play, seek, time, speed, sound, full screen) */
  var film=$('.film'), fv=$('.film__v'), fb=$('.film__play');
  if(fv&&fb){
    var fr=$('.film__frame'), pp=$('.fc__pp'), bar=$('.fc__bar'), fill=$('.fc__fill'), buf=$('.fc__buf'), tc=$('.fc__t'), td=$('.fc__d'), spd=$('.fc__sp'), mu=$('.fc__mute'), fsb=$('.fc__fs');
    var RATES=[1,1.25,1.5,2], ri=0, hideT, drag=false;
    fv.controls=false;
    var fmt=function(t){t=Math.max(0,t|0);return (t/60|0)+':'+('0'+t%60).slice(-2)};
    var play=function(){var p=fv.play();if(p&&p.catch)p.catch(function(){})};
    var toggle=function(){fv.paused?play():fv.pause()};
    var ui=function(){film.classList.add('ui');clearTimeout(hideT);if(!fv.paused&&!drag)hideT=setTimeout(function(){film.classList.remove('ui')},2200)};
    var draw=function(){var d=fv.duration||1;fill.style.width=(fv.currentTime/d*100)+'%';tc.textContent=fmt(fv.currentTime);bar.setAttribute('aria-valuenow',fv.currentTime|0)};
    var seek=function(e){var r=bar.getBoundingClientRect(),k=Math.min(1,Math.max(0,(e.clientX-r.left)/r.width));if(fv.duration){fv.currentTime=k*fv.duration;draw()}};
    fb.addEventListener('click',function(){film.classList.add('is-playing');play();fr.focus({preventScroll:true})});
    fv.addEventListener('click',toggle); pp.addEventListener('click',toggle);
    fv.addEventListener('play',function(){html.classList.add('film-on');film.classList.remove('is-paused');pp.setAttribute('aria-label','Pause');ui()});
    fv.addEventListener('pause',function(){html.classList.remove('film-on');film.classList.add('is-paused');pp.setAttribute('aria-label','Play');ui()});
    fv.addEventListener('loadedmetadata',function(){td.textContent=fmt(fv.duration);bar.setAttribute('aria-valuemax',fv.duration|0)});
    fv.addEventListener('timeupdate',draw);
    fv.addEventListener('progress',function(){var b=fv.buffered;if(b.length&&fv.duration)buf.style.width=(b.end(b.length-1)/fv.duration*100)+'%'});
    fv.addEventListener('ended',function(){film.classList.add('ui')});
    bar.addEventListener('pointerdown',function(e){drag=true;bar.classList.add('drag');bar.setPointerCapture(e.pointerId);seek(e);ui()});
    bar.addEventListener('pointermove',function(e){if(drag)seek(e)});
    bar.addEventListener('pointerup',function(){drag=false;bar.classList.remove('drag');ui()});
    spd.addEventListener('click',function(){ri=(ri+1)%RATES.length;fv.playbackRate=RATES[ri];spd.textContent=RATES[ri]+'\u00d7';ui()});
    mu.addEventListener('click',function(){fv.muted=!fv.muted;film.classList.toggle('is-muted',fv.muted);mu.setAttribute('aria-label',fv.muted?'Unmute':'Mute');ui()});
    fsb.addEventListener('click',function(){var d=document;
      if(d.fullscreenElement||d.webkitFullscreenElement){(d.exitFullscreen||d.webkitExitFullscreen).call(d)}
      else if(fr.requestFullscreen)fr.requestFullscreen(); else if(fr.webkitRequestFullscreen)fr.webkitRequestFullscreen(); else if(fv.webkitEnterFullscreen)fv.webkitEnterFullscreen()});
    fr.addEventListener('pointermove',ui);
    fr.addEventListener('keydown',function(e){var k=e.key;
      if(e.target.tagName==='BUTTON'&&(k===' '||k==='Enter'))return;
      if(k===' '||k==='k'){e.preventDefault();toggle()}
      else if(k==='ArrowRight'||k==='ArrowLeft'){e.preventDefault();fv.currentTime+=k==='ArrowRight'?5:-5;draw();ui()}
      else if(k==='m')mu.click(); else if(k==='f')fsb.click()});
    var resume=false;
    if('IntersectionObserver' in window) new IntersectionObserver(function(es){
      if(!es[0].isIntersecting){if(!fv.paused){resume=true;fv.pause()}}
      else if(resume){resume=false;play()}
    },{threshold:.2}).observe(fv);
    pp.addEventListener('click',function(){resume=false}); fv.addEventListener('click',function(){resume=false});
  }

  /* paper grain: one still tile, tinted with our own ink (light) and cream (dark). No animation. */
  (function(){
    var el=$('.grain'); if(!el) return;
    function tile(r,g,b,max){var T=256,c=document.createElement('canvas');c.width=c.height=T;var x=c.getContext('2d');if(!x) return '';var d=x.createImageData(T,T);
      for(var i=0;i<d.data.length;i+=4){d.data[i]=r;d.data[i+1]=g;d.data[i+2]=b;d.data[i+3]=Math.random()*max|0}x.putImageData(d,0,0);return 'url('+c.toDataURL()+')'}
    html.style.setProperty('--grain-l',tile(19,25,21,255));
    html.style.setProperty('--grain-d',tile(251,248,242,255));
  })();

  /* film grain over the videos: grey noise blended on top, so footage reads as film like the rest of the page */
  (function(){
    var hosts=$$('.hero__video,.proof__bg'); if(!hosts.length) return;
    var T=200,c=document.createElement('canvas');c.width=c.height=T;var x=c.getContext('2d');if(!x) return;var d=x.createImageData(T,T);
    for(var i=0;i<d.data.length;i+=4){var v=Math.random()*255|0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}
    x.putImageData(d,0,0); html.style.setProperty('--grain-v','url('+c.toDataURL()+')');
    hosts.forEach(function(h){var g=document.createElement('i');g.className='vgrain';g.setAttribute('aria-hidden','true');h.appendChild(g)});
  })();

  if(!window.gsap||!window.ScrollTrigger){html.classList.add('rm','loaded','past-hero');if(firstLoad)endOpening();else peekLinks(2000);return}
  gsap.registerPlugin(ScrollTrigger);
  if(window.CustomEase){CustomEase.create('tw','0.22,1,0.36,1')}
  var E=window.CustomEase?'tw':'power3.out';

  window.TW={lenis:null};
  function go(t){var el=typeof t==='string'?$(t):t; if(!el)return; el.scrollIntoView({behavior:rm?'auto':'smooth'})}
  $$('a[href^="#"]').forEach(function(a){a.addEventListener('click',function(e){var h=a.getAttribute('href'); if(h.length<2)return; var t=$(h); if(!t)return; e.preventDefault(); openLinks(false); go(t)})});

  /* chapter counter and rail highlight */
  function chapters(){
    var rail=$$('.rail>a'), plinks=$$('.rail__pop a');
    function setCh(n){n=Math.max(1,n);
      [rail,plinks].forEach(function(l){l.forEach(function(a,i){a.classList.toggle('on',i===n-1)})})}
    $$('[data-ch]').forEach(function(s){ScrollTrigger.create({trigger:s,start:'top 50%',end:'bottom 50%',onToggle:function(st){if(st.isActive)setCh(+s.dataset.ch)}})});
    setCh(1);
  }

  /* ---------- page start ----------
     First load of a session: the centred mark is the loading state. It holds (at least 0.9s, at most 8s) until the page
     has loaded, the headline fonts are in and the hero clip can play, then travels home as the cover lifts.
     Other loads: the cover lifts once the fonts are in (at most 1.4s). */
  var heroLines=$$('.hero__t .ln>span');
  /* the headline fades in where it stands in the cutout (no slide), then the line under it */
  var contentShown=false;
  showContent=function(){
    if(contentShown||rm) return; contentShown=true;
    gsap.to(heroLines,{opacity:1,duration:.9,ease:'power1.out',stagger:.08,delay:.35,onComplete:function(){ScrollTrigger.refresh()}});
    gsap.to('.hero__sub',{opacity:1,duration:1,delay:1.1});
  };
  /* first load: the mark travels home and the content waits for the nav (endOpening); other loads: content as the cover lifts */
  function begin(){
    html.classList.add('loaded');
    if(!rm) loadHero();
    if(opening){
      openingTl=gsap.timeline({onComplete:endOpening}).to(mark,{y:0,scale:1,duration:.9,ease:E}).call(function(){html.classList.add('intro-l')},null,.75);
      return;
    }
    if(!firstLoad) peekLinks(2000);
    showContent();
  }
  if(!rm){gsap.set(heroLines,{opacity:0})}
  var started=false;
  function start(){if(started)return;started=true;setTimeout(begin,rm?0:opening?Math.max(250,900-performance.now()):250)}
  liftCover=start;
  function fontsIn(){var f=['500 1em "Figtree"','400 1em "Fraunces"'];return document.fonts&&document.fonts.load?Promise.all(f.map(function(x){return document.fonts.load(x)})):Promise.resolve()}
  function pageIn(){return new Promise(function(res){if(document.readyState==='complete')res();else addEventListener('load',res,{once:true})})}
  function clipIn(){return new Promise(function(res){if(!hv)return res();loadHero();if(hv.readyState>=3)return res();hv.addEventListener('canplay',res,{once:true})})}
  Promise.all(opening?[fontsIn(),pageIn(),clipIn()]:[fontsIn()]).then(start,start);
  setTimeout(start,opening?8000:1400);

  if(rm){ reducedMotion(); return; }

  /* ---------- hero: one frame shape, cutout included, squeezes open to full bleed ----------
     The video is clipped to a single polygon: the cream border plus a notch at the bottom left, cut into one band per
     line of the headline. Scrolling down, the bands close right to left one after another from the bottom, so the video
     wipes the words away line by line while the border closes; scrolling up plays it back, top line first.
     The words never show cut in half: each line is trimmed at the last whole letter left of the edge, so letters leave
     and return one at a time, like a typewriter. */
  (function(){
    var sec=$('.hero'), stage=$('.hero__stage'), head=$('.hero__head'), vid=$('.hero__video'), clip=$('video',vid), bel=$('.hero__belief');
    if(!sec||!stage||!head) return;
    var parts=$$('.hero__t .ln',head).concat($$('.hero__sub',head)), G=null, pr={p:0};
    var texts=parts.map(function(el){return el.classList.contains('ln')?el.firstElementChild:el});
    function seg(p,a,b){return Math.min(1,Math.max(0,(p-a)/(b-a)))}
    function smooth(t){return t*t*(3-2*t)}
    function measure(){
      var rs=stage.getBoundingClientRect(), rh=head.getBoundingClientRect(), cs=getComputedStyle(stage);
      var box=parts.map(function(el){var r=el.getBoundingClientRect();return {t:r.top-rs.top,b:r.bottom-rs.top}});
      var cuts=[rh.top-rs.top];
      for(var i=1;i<box.length;i++) cuts.push((box[i-1].b+box[i].t)/2);
      G={w:rs.width,h:rs.height,ft:parseFloat(cs.paddingTop),fs:parseFloat(cs.paddingLeft),r:rh.right-rs.left,cuts:cuts,letters:texts.map(letters)};
    }
    /* where each letter ends, per visual line of a text, measured relative to the text's own box (stage x for the edge) */
    function letters(el){
      var re=el.getBoundingClientRect(), rs=stage.getBoundingClientRect(), fz=parseFloat(getComputedStyle(el).fontSize), lines=[], rg=document.createRange();
      var tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT), nd;
      while((nd=tw.nextNode())) for(var i=0;i<nd.length;i++){
        if(/\s/.test(nd.data[i])) continue;
        rg.setStart(nd,i); rg.setEnd(nd,i+1); var r=rg.getBoundingClientRect(); if(!r.width) continue;
        var ln=null; for(var j=0;j<lines.length;j++) if(Math.abs(lines[j].t-(r.top-re.top))<fz*.5){ln=lines[j];break}
        if(!ln){ln={t:r.top-re.top,b:r.bottom-re.top,ends:[]};lines.push(ln)}
        ln.b=Math.max(ln.b,r.bottom-re.top); ln.ends.push(r.right-re.left);
      }
      lines.sort(function(a,b){return a.t-b.t});
      return {x:re.left-rs.left,w:re.width,h:re.height,over:fz*.45,lines:lines};
    }
    /* the text shows only the letters that end left of the edge */
    function trim(el,m,edge){
      var x=edge-m.x, o=m.over, ys=[-o], pts=[], i;
      for(i=1;i<m.lines.length;i++) ys.push((m.lines[i-1].b+m.lines[i].t)/2);
      ys.push(m.h+o);
      for(i=0;i<m.lines.length;i++){
        var e=m.lines[i].ends, cut=0, all=true;
        for(var j=0;j<e.length;j++){ if(e[j]<=x) cut=Math.max(cut,e[j]); else all=false }
        cut=all?m.w+o:cut+1;
        pts.push(px(cut,ys[i]),px(cut,ys[i+1]));
      }
      el.style.clipPath='polygon('+px(-o,-o)+','+pts.join(',')+','+px(-o,m.h+o)+')';
    }
    function px(x,y){return x.toFixed(1)+'px '+y.toFixed(1)+'px'}
    function set(p){
      if(!G) return;
      var n=G.cuts.length, k=smooth(seg(p,.02,.45)), L=G.fs*(1-k), T=G.ft*(1-k), R=G.w-L, B=G.h-G.fs*(1-k);
      var xs=G.cuts.map(function(c,i){var j=n-1-i, r=smooth(seg(p,.03+j*.06,.15+j*.06)); return L+(G.r-G.fs)*(1-r)});
      var pts=[px(L,T),px(R,T),px(R,B),px(xs[n-1],B)];
      for(var i=n-1;i>=0;i--){var top=Math.min(G.cuts[i],B); pts.push(px(xs[i],top)); pts.push(px(i?xs[i-1]:L,top))}
      vid.style.clipPath='polygon('+pts.join(',')+')';
      texts.forEach(function(el,i){ if(p<=0) el.style.clipPath=''; else trim(el,G.letters[i],xs[i]) });
      if(clip) gsap.set(clip,{scale:1.12-.12*smooth(seg(p,0,.6))});
      vid.style.setProperty('--dim',seg(p,.5,.62));
      var b=seg(p,.56,.7); gsap.set(bel,{opacity:b,y:40*(1-b)});
    }
    gsap.to(pr,{p:1,ease:'none',onUpdate:function(){set(pr.p)},scrollTrigger:{trigger:sec,start:'top top',end:'bottom bottom',scrub:.8,
      onRefresh:function(){measure();set(pr.p)}}});
  })();

  /* ---------- annotations: rings draw, dots and tag pop ---------- */
  $$('.viz__ring,.viz__ln').forEach(function(l){l.setAttribute('pathLength','1')});
  function drawAnn(root,tl,at){
    var rings=$$('.viz__ring:not(.viz__ring--dim),.viz__ln',root), dim=$$('.viz__ring--dim',root), dots=$$('.viz__dot:not(.viz__mv),.viz__hub',root), mv=$('.viz__mv',root), tg=$('.tag',root);
    if(rings.length) tl.fromTo(rings,{strokeDasharray:1,strokeDashoffset:1},{strokeDashoffset:0,duration:.5,stagger:.03,ease:'none'},at);
    if(dim.length) tl.fromTo(dim,{opacity:0},{opacity:.5,duration:.3},at+.2);
    if(mv) tl.fromTo(mv,{rotation:0,svgOrigin:'200 200'},{rotation:300,svgOrigin:'200 200',duration:.5,ease:'none'},at);
    if(dots.length) tl.fromTo(dots,{scale:0,transformOrigin:'50% 50%'},{scale:1,duration:.15,stagger:.03},at+.25);
    if(tg) tl.fromTo(tg,{opacity:0,scale:.6},{opacity:1,scale:1,duration:.15,ease:'back.out(2)'},at+.35);
  }
  $$('.shot').forEach(function(sh){
    if(!$('.ann',sh)) return;
    var tl=gsap.timeline({paused:true,defaults:{ease:'power2.out'}});
    drawAnn(sh,tl,0); tl.timeScale(.6);
    ScrollTrigger.create({trigger:sh,start:'top 65%',once:true,onEnter:function(){tl.play()}});
  });

  /* ---------- quote ---------- */
  var qLines=$$('.quote__t .ln>span');
  gsap.set(qLines,{yPercent:105});
  gsap.to(qLines,{yPercent:0,stagger:.08,ease:E,duration:1.2,scrollTrigger:{trigger:'.quote',start:'top 55%',once:true}});

  /* reveals */
  ScrollTrigger.batch('[data-reveal]',{start:'top 88%',once:true,onEnter:function(b){gsap.to(b,{opacity:1,y:0,duration:1.1,ease:E,stagger:.08,overwrite:true})}});
  /* chrome state */
  ScrollTrigger.create({trigger:'.hero__mark',start:'top 80%',onToggle:function(s){html.classList.toggle('past-hero',s.isActive||s.progress>0)},end:'max'});
  chapters();
  /* tone blending: cream, sand, near-black; the most recently entered section wins */
  var act=[];
  $$('[data-tone]').forEach(function(s){ScrollTrigger.create({trigger:s,start:s.dataset.ts||'top 55%',end:s.dataset.te||'bottom 45%',onToggle:function(st){
    var i=act.indexOf(s); if(st.isActive){if(i<0)act.push(s)}else if(i>=0)act.splice(i,1);
    var cur=act.length?act[act.length-1].dataset.tone:''; ['dark','sand'].forEach(function(k){html.classList.toggle('tone-'+k,cur===k)})}})});
  ScrollTrigger.create({start:0,end:'max',onUpdate:function(st){html.classList.toggle('brand-off',st.scroll()>innerHeight*.6&&st.direction===1)}});
  ScrollTrigger.create({trigger:'.footwrap',start:'top 85%',end:'max',onToggle:function(st){html.classList.toggle('at-foot',st.isActive)}});
  ScrollTrigger.sort(); ScrollTrigger.refresh();
  window.addEventListener('load',function(){ScrollTrigger.refresh()});
  $$('img[loading="lazy"]').forEach(function(im){if(!im.complete)im.addEventListener('load',debRefresh,{once:true})});
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(debRefresh);
  var rt; function debRefresh(){clearTimeout(rt);rt=setTimeout(function(){ScrollTrigger.refresh()},250)}

  function reducedMotion(){
    html.classList.add('past-hero');
    chapters();
  }
})();
