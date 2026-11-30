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

  /* film grain: pre-made noise tiles, swapped at ~12fps */
  (function(){
    var cv=$('canvas.grain'); if(!cv||!cv.getContext) return;
    var ctx=cv.getContext('2d'), T=160, tiles=[];
    for(var k=0;k<4;k++){var c=document.createElement('canvas');c.width=c.height=T;var x=c.getContext('2d'),d=x.createImageData(T,T);
      for(var i=0;i<d.data.length;i+=4){var v=Math.random()*255|0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}x.putImageData(d,0,0);tiles.push(ctx.createPattern(c,'repeat'))}
    function size(){cv.width=Math.ceil(innerWidth/2);cv.height=Math.ceil(innerHeight/2)}
    var f=0;function draw(){ctx.save();ctx.translate(-(Math.random()*T|0),-(Math.random()*T|0));ctx.fillStyle=tiles[f++%4];ctx.fillRect(0,0,cv.width+T,cv.height+T);ctx.restore()}
    size();draw();addEventListener('resize',function(){size();draw()});
    if(!rm) setInterval(draw,83);
  })();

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
    gsap.to('.hero__sub',{opacity:1,duration:1,delay:1.1});
  }
  if(!rm){gsap.set(heroLines,{yPercent:105})}
  gsap.to('.loader__mark',{opacity:1,duration:.6,ease:'power1.out'});
  var started=false; function start(){if(started)return;started=true;setTimeout(intro,rm?0:650)}
  (document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(start); setTimeout(start,1800);

  if(rm){ reducedMotion(); return; }

  /* ---------- hero: frame widens, image counter-scales so it never stretches ---------- */
  (function(){
    var fr=$('.hero__frame'), im=$('.hero__img'); if(!fr) return;
    var S0=mobile?.9:.81;
    function set(p){var s=S0+(1-S0)*p; gsap.set(fr,{scaleX:s}); gsap.set(im,{scaleX:1/s})}
    set(0);
    ScrollTrigger.create({trigger:'.hero',start:'top top',end:function(){return '+='+innerHeight*.8},scrub:true,onUpdate:function(st){set(st.progress)}});
    gsap.fromTo('.hero__img img',{scale:1.08},{scale:1,ease:'none',scrollTrigger:{trigger:fr,start:'top bottom',end:'bottom top',scrub:true}});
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
    if(sh.closest('.story')) return;
    var tl=gsap.timeline({scrollTrigger:{trigger:sh,start:'top 70%',end:'center 45%',scrub:1}});
    drawAnn(sh,tl,0);
    var img=$('picture img',sh);
    if(img) gsap.fromTo(img,{scale:1.14},{scale:1,ease:'none',scrollTrigger:{trigger:sh,start:'top bottom',end:'bottom top',scrub:true}});
  });

  /* ---------- stories: pinned frame, next photo rises inside it, text swaps ---------- */
  $$('.story').forEach(function(sec){
    if(mobile && sec.classList.contains('story--split')){sec.classList.add('is-static'); return}
    var slides=$$('.slide',sec), txts=$$('.story__txt',sec), n=slides.length;
    var tl=gsap.timeline({defaults:{ease:'none'},scrollTrigger:{trigger:sec,start:'top top',end:'bottom bottom',scrub:1,invalidateOnRefresh:true}});
    slides.forEach(function(sl,i){
      var pic=$('picture img',sl), at=i;
      if(i>0){
        tl.fromTo(sl,{y:0,yPercent:100},{y:0,yPercent:0,duration:.45,ease:'power2.inOut'},at-.4);
        tl.to(txts[i-1],{opacity:0,y:-24,duration:.2},at-.4);
        tl.fromTo(txts[i],{opacity:0,y:24},{opacity:1,y:0,duration:.25},at-.15);
      }
      if(pic && !sl.classList.contains('slide--chat')) tl.fromTo(pic,{scale:1.06,yPercent:i?4:0},{scale:1.12,yPercent:-1,duration:n-at+.4},Math.max(0,at-.4));
      drawAnn(sl,tl,i?at-.15:0);
    });
    tl.to({},{duration:.3},n-.4);
  });

  /* ---------- [08] meeting ring ---------- */
  gsap.fromTo('.meeting__ring .viz__ring',{strokeDasharray:1,strokeDashoffset:1},{strokeDashoffset:0,ease:'none',scrollTrigger:{trigger:'.meeting__chat',start:'top 60%',end:'center 45%',scrub:1}});

  /* ---------- quote ---------- */
  var qLines=$$('.quote__t .ln>span');
  gsap.set(qLines,{yPercent:105});
  gsap.to(qLines,{yPercent:0,stagger:.08,ease:E,duration:1.2,scrollTrigger:{trigger:'.quote',start:'top 55%',toggleActions:'play none none reverse'}});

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
    var num=$('.wapill__n b'), rail=$$('.rail a');
    $$('[data-ch]').forEach(function(s){ScrollTrigger.create({trigger:s,start:'top 50%',end:'bottom 50%',onToggle:function(st){if(st.isActive){var n=Math.max(1,+s.dataset.ch);num.textContent='0'+n;rail.forEach(function(a,i){a.classList.toggle('on',i===n-1)})}}})});
  }
})();
