/* Twiga v3. One story, scrubbed by scroll. */
(function(){
  var html=document.documentElement;
  var rm=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(rm) html.classList.add('rm');
  var $=function(s,c){return (c||document).querySelector(s)}, $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
  var mobile=window.matchMedia('(max-width:760px)').matches;

  /* ---------- chrome that works without gsap ---------- */
  var menuBtn=$('.top__menu'), menu=$('#menu'), veil=document.createElement('div'); veil.className='menu-veil'; document.body.appendChild(veil);
  function setMenu(o){menu.classList.toggle('open',o);veil.classList.toggle('open',o);menuBtn.setAttribute('aria-expanded',o);menuBtn.textContent=o?'Close':'Menu'}
  menuBtn.addEventListener('click',function(){setMenu(!menu.classList.contains('open'))});
  veil.addEventListener('click',function(){setMenu(false)});
  var drawer=$('#drawer'), dveil=$('.drawer__veil'), dbtn=$('.source__btn'), lenis=null;
  function setDrawer(o){drawer.classList.toggle('open',o);dveil.classList.toggle('open',o);drawer.setAttribute('aria-hidden',!o);dbtn.setAttribute('aria-expanded',o);if(lenis){o?lenis.stop():lenis.start()} if(o) $('.drawer__x').focus(); else dbtn.focus()}
  dbtn.addEventListener('click',function(){setDrawer(true)});
  $('.drawer__x').addEventListener('click',function(){setDrawer(false)});
  dveil.addEventListener('click',function(){setDrawer(false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){setMenu(false);if(drawer.classList.contains('open'))setDrawer(false)}});

  /* videos: load and play only when visible */
  var vids=$$('video[data-src]');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;
      if(e.isIntersecting){ if(!v.src){v.src=v.dataset.src} if(!rm){var p=v.play(); if(p&&p.catch)p.catch(function(){})} } else if(!v.paused) v.pause();
    })},{rootMargin:'200px 0px'});
    vids.forEach(function(v){io.observe(v)});
  }

  if(!window.gsap||!window.ScrollTrigger){html.classList.add('loaded','past-hero');return}
  gsap.registerPlugin(ScrollTrigger);
  if(window.CustomEase){CustomEase.create('tw','0.22,1,0.36,1')}
  var E=window.CustomEase?'tw':'power3.out';

  /* ---------- Lenis ---------- */
  if(!rm && window.Lenis){
    lenis=new Lenis({lerp:0.085,wheelMultiplier:0.9,touchMultiplier:1.2,smoothWheel:true,syncTouch:false});
    lenis.on('scroll',ScrollTrigger.update);
    gsap.ticker.add(function(t){lenis.raf(t*1000)});
    gsap.ticker.lagSmoothing(0);
  }
  window.TW={lenis:lenis};
  function go(t){var el=typeof t==='string'?$(t):t; if(!el)return; if(lenis) lenis.scrollTo(el,{duration:1.6}); else el.scrollIntoView({behavior:rm?'auto':'smooth'})}
  $$('a[href^="#"]').forEach(function(a){a.addEventListener('click',function(e){var h=a.getAttribute('href'); if(h.length<2)return; var t=$(h); if(!t)return; e.preventDefault(); setMenu(false); go(t)})});

  /* ---------- loader + hero intro ---------- */
  var heroLines=$$('.hero__t .ln>span');
  function intro(){
    html.classList.add('loaded');
    if(rm) return;
    gsap.to(heroLines,{yPercent:0,duration:1.5,ease:E,stagger:.09,delay:.35});
    gsap.to('.hero__sub,.hero__cue',{opacity:1,duration:1,delay:1.1});
  }
  if(!rm){gsap.set(heroLines,{yPercent:105})}
  gsap.to('.loader__mark',{opacity:1,duration:.6,ease:'power1.out'});
  var started=false; function start(){if(started)return;started=true;setTimeout(intro,rm?0:650)}
  (document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(start); setTimeout(start,1800);

  if(rm){ reducedMotion(); return; }

  /* ---------- hero parallax ---------- */
  gsap.to('.hero__t',{yPercent:-14,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});
  gsap.to('.hero .chip',{y:function(i){return -120-i*90},ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});

  /* ---------- [01] belief ---------- */
  gsap.fromTo('.belief__line',{scaleY:0},{scaleY:1,ease:'none',scrollTrigger:{trigger:'.belief',start:'top 90%',end:'top 30%',scrub:true}});
  gsap.fromTo('.belief__img',{xPercent:-100},{xPercent:-30,ease:'none',scrollTrigger:{trigger:'.belief',start:'top 75%',end:'top top',scrub:1}});

  /* ---------- collage drift ---------- */
  $$('.collage [data-speed]').forEach(function(el){var s=parseFloat(el.dataset.speed);
    gsap.fromTo(el,{y:function(){return innerHeight*.5*s}},{y:function(){return -innerHeight*.9*s},ease:'none',scrollTrigger:{trigger:'.collage',start:'top bottom',end:'bottom top',scrub:true,invalidateOnRefresh:true}})});
  $$('.cchip').forEach(function(el,i){var s=.4+((i*37)%10)/10;
    gsap.fromTo(el,{y:innerHeight*.4*s},{y:-innerHeight*.8*s,ease:'none',scrollTrigger:{trigger:'.collage',start:'top bottom',end:'bottom top',scrub:true}})});

  /* ---------- [02] question: converge then disperse ---------- */
  (function(){
    var items=$$('.qtile,.qchip'), n=items.length;
    var W=function(){return innerWidth}, Hh=function(){return innerHeight};
    var ang=items.map(function(_,i){return (i/n)*Math.PI*2+((i*53)%17)/17*.5});
    var rnd=items.map(function(_,i){return .78+((i*71)%13)/13*.5});
    function pos(i,k,rot){var a=ang[i]+(rot||0), rx=W()*(mobile?.36:.30)*rnd[i]*k, ry=Hh()*(mobile?.34:.32)*rnd[i]*k; return {x:Math.cos(a)*rx,y:Math.sin(a)*ry}}
    items.forEach(function(el,i){var p=pos(i,1.55);gsap.set(el,{xPercent:-50,yPercent:-50,x:p.x,y:p.y})});
    var tl=gsap.timeline({defaults:{ease:'none'},scrollTrigger:{trigger:'.question__stage',start:'top top',end:function(){return '+='+innerHeight*2.2},pin:true,scrub:1,invalidateOnRefresh:true}});
    items.forEach(function(el,i){
      tl.to(el,{x:function(){return pos(i,.86,.35).x},y:function(){return pos(i,.86,.35).y},duration:1},0);
      tl.to(el,{x:function(){return pos(i,2.4,.8).x},y:function(){return pos(i,2.4,.8).y},opacity:0,duration:1},1.35);
    });
    tl.fromTo('.question__c',{opacity:.0,y:20},{opacity:1,y:0,duration:.4},0.05);
    tl.to('.question__c',{opacity:0,y:-20,duration:.35},2.05);
  })();

  /* ---------- source tiles ---------- */
  gsap.fromTo('.source__img.s1',{y:160},{y:-160,ease:'none',scrollTrigger:{trigger:'.source',start:'top bottom',end:'bottom top',scrub:true}});
  gsap.fromTo('.source__img.s2',{y:80},{y:-220,ease:'none',scrollTrigger:{trigger:'.source',start:'top bottom',end:'bottom top',scrub:true}});
  gsap.fromTo('.source .chip',{y:100},{y:-260,ease:'none',stagger:0,scrollTrigger:{trigger:'.source',start:'top bottom',end:'bottom top',scrub:true}});

  /* ---------- stat scenes: stacked wipes ---------- */
  (function(){
    var scenes=$$('.scene');
    $$('.viz line').forEach(function(l){l.setAttribute('pathLength','1')});
    function drawViz(sc,tl,at){
      var rings=$$('.viz__ring:not(.viz__ring--dim)',sc), lines=$$('.viz__ln',sc), dots=$$('.viz__dot',sc), hub=$$('.viz__hub',sc), mv=$('.viz__mv',sc), dim=$$('.viz__ring--dim',sc);
      if(hub.length) tl.fromTo(hub,{scale:0,transformOrigin:'50% 50%'},{scale:1,duration:.25,ease:'back.out(2)'},at);
      if(lines.length) tl.fromTo(lines,{strokeDasharray:1,strokeDashoffset:1},{strokeDashoffset:0,duration:.5,stagger:.04},at+.1);
      if(rings.length){ var full=!sc.classList.contains('scene--1'); tl.fromTo(rings,{strokeDasharray:1,strokeDashoffset:1},{strokeDashoffset:full?0:.3,duration:.7,stagger:.08},at+.1)}
      if(dim.length) tl.fromTo(dim,{opacity:0},{opacity:.35,duration:.4},at+.4);
      if(mv) tl.fromTo(mv,{rotation:0,svgOrigin:'200 200'},{rotation:252,svgOrigin:'200 200',duration:.7},at+.1);
      var still=dots.filter(function(d){return d!==mv});
      if(still.length) tl.fromTo(still,{scale:0,transformOrigin:'50% 50%'},{scale:1,duration:.2,stagger:.04},at+.3);
      tl.fromTo($('.scene__txt',sc),{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:E},at+.15);
    }
    html.classList.add('stack');
    var L=1.6, total=scenes.length*L;
    var tl=gsap.timeline({defaults:{ease:'none'},scrollTrigger:{trigger:'.scenes__stage',start:'top top',end:function(){return '+='+innerHeight*(scenes.length*1.3)},pin:true,scrub:1,invalidateOnRefresh:true}});
    scenes.forEach(function(sc,i){
      var at=i*L, img=$('.scene__media img',sc);
      if(i>0){ tl.fromTo(sc,{clipPath:'inset(100% 0% 0% 0%)'},{clipPath:'inset(0% 0% 0% 0%)',duration:.7},at);
               tl.fromTo(img,{scale:1.18,yPercent:6},{scale:1.04,yPercent:0,duration:L},at);
               tl.to($('.scene__txt',scenes[i-1]),{opacity:0,y:-30,duration:.3},at); }
      else tl.fromTo(img,{scale:1.04},{scale:1.1,duration:L},0);
      drawViz(sc,tl,i?at+.3:0);
    });
    tl.to({},{duration:.1},total);
  })();

  /* ---------- [03] work ---------- */
  $$('.work__row').forEach(function(r){
    var clip=$('.work__clip',r), rings=$$('.viz__ring',r), dots=$$('.viz__dot',r);
    if(!mobile) gsap.fromTo(clip,{y:120},{y:-120,ease:'none',scrollTrigger:{trigger:r,start:'top bottom',end:'bottom top',scrub:true}});
    var tl=gsap.timeline({scrollTrigger:{trigger:r,start:'top 45%',end:'center 35%',scrub:1}});
    tl.fromTo(rings,{strokeDasharray:1,strokeDashoffset:1},{strokeDashoffset:0,stagger:.15,ease:'none'});
    if(dots.length) tl.fromTo(dots,{scale:0,transformOrigin:'50% 50%'},{scale:1,stagger:.1},'-=.3');
  });

  /* ---------- limits / practice drift ---------- */
  $$('.limits__img,.limits .chip,.practice__img,.practice .chip,.meeting__strip>*').forEach(function(el,i){var s=.5+((i*29)%10)/10;
    gsap.fromTo(el,{y:90*s},{y:-150*s,ease:'none',scrollTrigger:{trigger:el.parentNode,start:'top bottom',end:'bottom top',scrub:true}})});

  /* ---------- chapters ---------- */
  $$('.chap').forEach(function(c){
    var photo=$('.chap__photo',c), ring=$('.viz__ring',c), mv=$('.viz__mv',c), chat=$('.chap__chat',c);
    gsap.fromTo($('picture',photo),{clipPath:'inset(12% 12% 12% 12%)'},{clipPath:'inset(0% 0% 0% 0%)',ease:'none',scrollTrigger:{trigger:photo,start:'top 95%',end:'top 35%',scrub:true}});
    var tl=gsap.timeline({scrollTrigger:{trigger:photo,start:'top 55%',end:'bottom 45%',scrub:1}});
    tl.fromTo(ring,{strokeDasharray:1,strokeDashoffset:1},{strokeDashoffset:.25,ease:'none'},0).fromTo(mv,{rotation:0,svgOrigin:'200 200'},{rotation:270,svgOrigin:'200 200',ease:'none'},0);
    if(!mobile) gsap.fromTo(chat,{y:140},{y:-60,ease:'none',scrollTrigger:{trigger:c,start:'top bottom',end:'bottom top',scrub:true}});
  });
  if(!mobile) $$('.dark').forEach(function(d){
    $$('.dark__img',d).forEach(function(im,i){var s=[.35,.7,.2,.55][i%4];
      gsap.fromTo(im,{y:innerHeight*s*.4},{y:-innerHeight*s*.4,ease:'none',scrollTrigger:{trigger:d,start:'top bottom',end:'bottom top',scrub:true}})});
  });

  /* ---------- [08] meeting ring ---------- */
  gsap.fromTo('.meeting__ring .viz__ring',{strokeDasharray:1,strokeDashoffset:1},{strokeDashoffset:0,ease:'none',scrollTrigger:{trigger:'.meeting__chat',start:'top 60%',end:'center 45%',scrub:1}});

  /* ---------- quote ---------- */
  var qLines=$$('.quote__t .ln>span');
  gsap.set(qLines,{yPercent:105});
  gsap.to(qLines,{yPercent:0,stagger:.08,ease:E,duration:1.2,scrollTrigger:{trigger:'.quote',start:'top 15%',toggleActions:'play none none reverse'}});
  $$('.quote__photos>*').forEach(function(el,i){var s=[.9,.5,1.2,.7,1.4,.6][i%6];
    gsap.fromTo(el,{y:innerHeight*.5*s},{y:-innerHeight*.9*s,ease:'none',scrollTrigger:{trigger:'.quote',start:'top bottom',end:'bottom top',scrub:true}})});

  late();

  function late(){
    /* reveals */
    ScrollTrigger.batch('[data-reveal]',{start:'top 88%',once:true,onEnter:function(b){gsap.to(b,{opacity:1,y:0,duration:1.1,ease:E,stagger:.08,overwrite:true})}});
    /* chrome state */
    ScrollTrigger.create({trigger:'.belief',start:'top 80%',onToggle:function(s){html.classList.toggle('past-hero',s.isActive||s.progress>0)},end:'max'});
    /* chapter counter + rail + menu */
    var num=$('.wapill__n b'), rail=$$('.rail a'), mlinks=$$('.menu a');
    function setCh(n){n=Math.max(1,n); num.textContent=(n<10?'0':'')+n;
      rail.forEach(function(a,i){a.classList.toggle('on',i===n-1)}); mlinks.forEach(function(a,i){a.classList.toggle('on',i===n-1)})}
    $$('[data-ch]').forEach(function(s){ScrollTrigger.create({trigger:s,start:'top 50%',end:'bottom 50%',onToggle:function(st){if(st.isActive)setCh(+s.dataset.ch)}})});
    setCh(1);
    /* tone blending: cream <-> near-black */
    var dark=$$('[data-tone="dark"]'), act=new Set();
    dark.forEach(function(s,i){ScrollTrigger.create({trigger:s,start:'top 55%',end:'bottom 45%',onToggle:function(st){st.isActive?act.add(i):act.delete(i);html.classList.toggle('tone-dark',act.size>0)}})});
    ScrollTrigger.create({start:0,end:'max',onUpdate:function(st){html.classList.toggle('brand-off',st.scroll()>innerHeight*.6&&st.direction===1)}});
    ScrollTrigger.create({trigger:'.foot__credit',start:'top 85%',end:'bottom top',onToggle:function(st){html.classList.toggle('at-foot',st.isActive)}});
    ScrollTrigger.sort(); ScrollTrigger.refresh();
    window.addEventListener('load',function(){ScrollTrigger.refresh()});
    $$('img[loading="lazy"]').forEach(function(im){if(!im.complete)im.addEventListener('load',debRefresh,{once:true})});
  }
  var rt; function debRefresh(){clearTimeout(rt);rt=setTimeout(function(){ScrollTrigger.refresh()},250)}

  function reducedMotion(){
    html.classList.add('past-hero');
    $$('.viz line').forEach(function(l){l.setAttribute('pathLength','1')});
    var num=$('.wapill__n b'), rail=$$('.rail a');
    $$('[data-ch]').forEach(function(s){ScrollTrigger.create({trigger:s,start:'top 50%',end:'bottom 50%',onToggle:function(st){if(st.isActive){var n=Math.max(1,+s.dataset.ch);num.textContent='0'+n;rail.forEach(function(a,i){a.classList.toggle('on',i===n-1)})}}})});
  }
})();
