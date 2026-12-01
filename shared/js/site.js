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

  /* hero video: fetched only once the headline is up, plays only while on screen, never under reduced motion */
  var hv=$('.hero__video video');
  function loadHero(){
    if(!hv||hv.dataset.loaded) return; hv.dataset.loaded='1';
    $$('source[data-src]',hv).forEach(function(s){s.src=s.dataset.src});
    hv.load();
    if('IntersectionObserver' in window) new IntersectionObserver(function(es){if(es[0].isIntersecting){var p=hv.play();if(p&&p.catch)p.catch(function(){})}else hv.pause()}).observe(hv);
  }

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
  var heroLines=$$('.hero__t .ln>span'), heroPeek={v:0,f:null};
  function intro(){
    html.classList.add('loaded');
    if(rm) return;
    setTimeout(loadHero,900);
    gsap.to(heroLines,{yPercent:0,duration:1.5,ease:E,stagger:.09,delay:.35});
    gsap.to('.hero__sub',{opacity:1,duration:1,delay:1.1});
    gsap.to(heroPeek,{v:1,duration:1.4,ease:E,delay:1.2,onUpdate:function(){if(heroPeek.f)heroPeek.f()}});
  }
  if(!rm){gsap.set(heroLines,{yPercent:105})}
  gsap.to('.loader__mark',{opacity:1,duration:.6,ease:'power1.out'});
  var started=false; function start(){if(started)return;started=true;setTimeout(intro,rm?0:250)}
  var heroFonts=['400 1em "Caslon Cond"','italic 400 1em "Caslon Cond"','400 1em "Plus Jakarta Sans"'];
  (document.fonts&&document.fonts.load?Promise.all(heroFonts.map(function(f){return document.fonts.load(f)})):Promise.resolve()).then(start,start); setTimeout(start,1400);

  if(rm){ reducedMotion(); return; }

  /* ---------- hero: zoom through the O of "companion" into the video ---------- */
  (function(){
    var sec=$('.hero'), stage=$('.hero__stage'), head=$('.hero__head'), o=$('.hero__o'), veil=$('.hero__veil'), vid=$('.hero__video'), bel=$('.hero__belief'), sub=$('.hero__sub');
    if(!o) return;
    var GROW=1.12, M={}, pr={p:0}, peep=$('.hero__peep'), pics=peep?$$('img',peep):[], cur=0;
    function peek(){veil.style.setProperty('--pk',((mobile?10:13)*heroPeek.v*(1-smooth(seg(pr.p,.005,.12))))+'vh')}
    heroPeek.f=peek;
    if(pics.length>1) setInterval(function(){
      if(pr.p>.005||document.hidden) return;
      pics[cur].classList.remove('on'); cur=(cur+1)%pics.length; pics[cur].classList.add('on');
    },1100);
    function seg(p,a,b){return Math.min(1,Math.max(0,(p-a)/(b-a)))}
    function smooth(t){return t*t*(3-2*t)}
    function counter(font,ch){
      var c=document.createElement('canvas').getContext('2d',{willReadFrequently:true}); c.font=font;
      var m=c.measureText(ch), pad=8, W=Math.ceil(m.actualBoundingBoxLeft+m.actualBoundingBoxRight)+pad*2, H=Math.ceil(m.actualBoundingBoxAscent+m.actualBoundingBoxDescent)+pad*2;
      c.canvas.width=W; c.canvas.height=H; c.font=font; c.fillStyle='#000';
      var ox=pad+m.actualBoundingBoxLeft, oy=pad+m.actualBoundingBoxAscent; c.fillText(ch,ox,oy);
      var d=c.getImageData(0,0,W,H).data, ink=function(x,y){return d[(y*W+x)*4+3]>110};
      var cx=Math.round(W/2), cy=Math.round(H/2), l,r,t,bt,i;
      for(i=0;i<2;i++){
        for(l=cx;l>0&&!ink(l,cy);l--); for(r=cx;r<W-1&&!ink(r,cy);r++); cx=Math.round((l+r)/2);
        for(t=cy;t>0&&!ink(cx,t);t--); for(bt=cy;bt<H-1&&!ink(cx,bt);bt++); cy=Math.round((t+bt)/2);
      }
      return {x:(l+r)/2-ox, y:(t+bt)/2-oy, rx:(r-l)/2, ry:(bt-t)/2};
    }
    function measure(){
      gsap.set(head,{clearProps:'transform,opacity,visibility'});
      var inner=o.parentNode, ln=inner.parentNode;
      var rS=stage.getBoundingClientRect(), rO=o.getBoundingClientRect(), rI=inner.getBoundingClientRect(), rL=ln.getBoundingClientRect(), rH=head.getBoundingClientRect();
      var cs=getComputedStyle(o), font=cs.fontStyle+' '+cs.fontWeight+' '+cs.fontSize+' '+cs.fontFamily, ch=cs.textTransform==='uppercase'?o.textContent.toUpperCase():o.textContent;
      var c=document.createElement('canvas').getContext('2d'); c.font=font; var fm=c.measureText(ch);
      var base=rO.top-rI.top+rL.top+parseFloat(getComputedStyle(ln).paddingTop)+fm.fontBoundingBoxAscent, k=counter(font,ch);
      var cx=rO.left+k.x, cy=base+k.y;
      M.ox=cx-rH.left; M.oy=cy-rH.top; M.cx=cx-rS.left; M.cy=cy-rS.top;
      M.rx=k.rx*GROW; M.ry=k.ry*GROW;
      if(peep) gsap.set(peep,{left:M.cx-M.rx,top:M.cy-M.ry,width:2*M.rx,height:2*M.ry});
      var fx=Math.max(M.cx,rS.width-M.cx), fy=Math.max(M.cy,rS.height-M.cy);
      M.S=Math.sqrt(Math.pow(fx/k.rx,2)+Math.pow(fy/k.ry,2))*1.04;
    }
    function set(p){
      if(!M.S) return;
      var z=smooth(seg(p,.02,.6)), s=Math.exp(Math.log(M.S)*z), done=z>=1;
      gsap.set(head,{transformOrigin:M.ox+'px '+M.oy+'px',scale:s,autoAlpha:done?0:1});
      veil.style.setProperty('--x',M.cx+'px'); veil.style.setProperty('--y',M.cy+'px');
      veil.style.setProperty('--rx',(M.rx*s)+'px'); veil.style.setProperty('--ry',(M.ry*s)+'px');
      veil.style.visibility=done?'hidden':'visible';
      gsap.set(vid,{scale:1.18-.18*z});
      if(p>0) gsap.set(sub,{opacity:1-seg(p,.02,.1)});
      if(peep) peep.style.opacity=1-seg(p,.005,.03);
      peek();
      vid.style.setProperty('--dim',seg(p,.56,.68));
      var b=seg(p,.62,.74); gsap.set(bel,{opacity:b,y:40*(1-b)});
    }
    gsap.to(pr,{p:1,ease:'none',onUpdate:function(){set(pr.p)},scrollTrigger:{trigger:sec,start:'top top',end:'bottom bottom',scrub:.8,
      onRefresh:function(){measure();set(pr.p)}}});
  })();

  /* ---------- evidence photo: slow push-in ---------- */
  gsap.fromTo('.proof__bg img',{scale:1.18},{scale:1,ease:'none',scrollTrigger:{trigger:'.proofwrap',start:'top bottom',end:'bottom top',scrub:true}});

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
    var slides=$$('.slide',sec), txts=$$('.story__txt',sec), n=slides.length, ti=slides.map(function(s,i){return +(s.dataset.t||i)});
    var tl=gsap.timeline({defaults:{ease:'none'},scrollTrigger:{trigger:sec,start:'top top',end:'bottom bottom',scrub:1,invalidateOnRefresh:true}});
    slides.forEach(function(sl,i){
      var pic=$('picture img',sl), at=i;
      if(i>0){
        tl.fromTo(sl,{y:0,yPercent:100},{y:0,yPercent:0,duration:.45,ease:'power2.inOut'},at-.4);
        if(ti[i]!==ti[i-1]){
          tl.to(txts[ti[i-1]],{opacity:0,y:-24,duration:.2},at-.4);
          tl.fromTo(txts[ti[i]],{opacity:0,y:24},{opacity:1,y:0,duration:.25},at-.15);
        }
      }
      if(pic && !sl.classList.contains('slide--chat')) tl.fromTo(pic,{scale:1.06,yPercent:i?4:0},{scale:1.12,yPercent:-1,duration:n-at+.4},Math.max(0,at-.4));
      drawAnn(sl,tl,i?at-.15:0);
    });
    tl.to({},{duration:.3},n-.4);
  });

  /* ---------- dark panels: the whole block arrives as a smaller frame, scales up to full bleed as one, scales back down on the way out ---------- */
  $$('.panel').forEach(function(p){
    var box=p.parentNode, sec=p.closest('section,footer'), k=mobile?.9:.78, short=function(){return sec.offsetHeight<innerHeight};
    gsap.fromTo(box,{scale:k,transformOrigin:'50% 0%'},{scale:1,ease:'none',scrollTrigger:{trigger:sec,start:'top bottom',end:function(){return short()?'bottom bottom':'top top'},scrub:true}});
    gsap.fromTo(box,{scale:1,transformOrigin:'50% 100%'},{scale:k,ease:'none',immediateRender:false,scrollTrigger:{trigger:sec,start:'bottom bottom',end:'bottom top',scrub:true}});
  });

  /* ---------- meeting ring ---------- */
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
    ScrollTrigger.create({trigger:'.hero__mark',start:'top 80%',onToggle:function(s){html.classList.toggle('past-hero',s.isActive||s.progress>0)},end:'max'});
    /* chapter counter + rail + menu */
    var num=$('.wapill__n b'), rail=$$('.rail a'), mlinks=$$('.menu a');
    function setCh(n){n=Math.max(1,n); num.textContent=(n<10?'0':'')+n;
      rail.forEach(function(a,i){a.classList.toggle('on',i===n-1)}); mlinks.forEach(function(a,i){a.classList.toggle('on',i===n-1)})}
    $$('[data-ch]').forEach(function(s){ScrollTrigger.create({trigger:s,start:'top 50%',end:'bottom 50%',onToggle:function(st){if(st.isActive)setCh(+s.dataset.ch)}})});
    setCh(1);
    /* tone blending: cream, sand, near-black; the most recently entered section wins */
    var act=[];
    $$('[data-tone]').forEach(function(s){ScrollTrigger.create({trigger:s,start:s.dataset.ts||'top 55%',end:s.dataset.te||'bottom 45%',onToggle:function(st){
      var i=act.indexOf(s); if(st.isActive){if(i<0)act.push(s)}else if(i>=0)act.splice(i,1);
      var cur=act.length?act[act.length-1].dataset.tone:''; ['dark','sand'].forEach(function(k){html.classList.toggle('tone-'+k,cur===k)})}})});
    ScrollTrigger.create({start:0,end:'max',onUpdate:function(st){html.classList.toggle('brand-off',st.scroll()>innerHeight*.6&&st.direction===1)}});
    ScrollTrigger.create({trigger:'.credits',start:'top 85%',end:'max',onToggle:function(st){html.classList.toggle('at-foot',st.isActive)}});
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
