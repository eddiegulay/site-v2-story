/* Twiga site. Calm motion per brand guide v1: native scroll, the hero frame opening, arrivals that rise 24px once. */
(function(){
  var html=document.documentElement;
  var rm=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(rm) html.classList.add('rm');
  var $=function(s,c){return (c||document).querySelector(s)}, $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
  var IO='IntersectionObserver' in window;
  function play(v){var p=v.play(); if(p&&p.catch)p.catch(function(){})}

  /* the brand ease, cubic-bezier(.22,1,.36,1), as a function GSAP can use */
  function bezier(x1,y1,x2,y2){
    function c(a1,a2){return [3*a1,3*(a2-a1)-3*a1,1-3*a2+3*a1-3*(a2-a1)]}
    var X=c(x1,x2), Y=c(y1,y2);
    function f(k,t){return ((k[2]*t+k[1])*t+k[0])*t}
    return function(x){var t=x;for(var i=0;i<6;i++){var d=(3*X[2]*t+2*X[1])*t+X[0];if(Math.abs(d)<1e-6)break;t-=(f(X,t)-x)/d}return f(Y,Math.min(1,Math.max(0,t)))};
  }
  var EASE=bezier(.22,1,.36,1);

  /* ---------- header: links either side of the mark, on hover, on tap (touch) or as a timed peek ---------- */
  var topBar=$('.top__bar'), brand=$('.top__brand');
  function at(el){var x=0,y=0;while(el&&el!==topBar){x+=el.offsetLeft;y+=el.offsetTop;el=el.offsetParent}return {x:x,y:y}}
  function fitCap(){
    var a=$$('.top__side a'); if(!a.length) return;
    var first=at(a[0]), last=a[a.length-1], end=at(last).x+last.offsetWidth+20;
    topBar.style.setProperty('--cap-l',(first.x-20)+'px'); topBar.style.setProperty('--cap-w',(end-first.x+20)+'px');
  }
  function openLinks(o){fitCap();topBar.classList.toggle('open',o);html.classList.toggle('menu-open',o)}
  document.addEventListener('touchstart',function(){},{passive:true}); /* lets :active show on touch screens */
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(fitCap);
  addEventListener('resize',fitCap);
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
  addEventListener('wheel',function(e){if(e.deltaY<0&&scrollY<=0)peekLinks(0)},{passive:true});
  brand.addEventListener('click',function(e){
    if(!window.matchMedia('(hover:none)').matches) return;
    if(topBar.classList.contains('open')) return openLinks(false);
    e.preventDefault(); openLinks(true);
  });
  document.addEventListener('click',function(e){if(!topBar.contains(e.target))openLinks(false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')openLinks(false)});
  /* desktop: the line beside the mark travels under the hovered or focused link, and home again when that side is left */
  var travels=window.matchMedia('(hover:hover) and (min-width:761px)'), restTop={};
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
  peekLinks(2000);

  /* ---------- videos: load and play only while on screen ---------- */
  function lazyVideo(v,eager){
    function load(){
      if(v.dataset.loaded) return; v.dataset.loaded='1';
      if(v.dataset.src) v.src=v.dataset.src;
      $$('source[data-src]',v).forEach(function(s){s.src=s.dataset.src}); v.load();
    }
    if(eager&&!rm) load();
    if(!IO){load();return}
    new IntersectionObserver(function(es){
      if(es[0].isIntersecting){load(); if(!rm) play(v)} else if(!v.paused) v.pause();
    },{rootMargin:'200px 0px'}).observe(v);
  }
  $$('.hero__video video').forEach(function(v){lazyVideo(v,true)});
  $$('video[data-src], video.js-bgvid').forEach(function(v){lazyVideo(v,false)});

  /* ---------- source i: tap to open on touch screens, tap elsewhere to close ---------- */
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.srci__b');
    $$('.srci.open').forEach(function(x){if(!b||x!==b.parentNode)x.classList.remove('open')});
    if(b) b.parentNode.classList.toggle('open');
  });

  /* ---------- film: minimal controls (play, seek, time, speed, sound, full screen); labels come from the page's language ---------- */
  var film=$('.film'), fv=$('.film__v'), fb=$('.film__play');
  if(film&&fv&&fb){
    var L=film.dataset, fr=$('.film__frame'), pp=$('.fc__pp'), bar=$('.fc__bar'), fill=$('.fc__fill'), buf=$('.fc__buf'), tc=$('.fc__t'), td=$('.fc__d'), spd=$('.fc__sp'), mu=$('.fc__mute'), fsb=$('.fc__fs');
    var RATES=[1,1.25,1.5,2], ri=0, hideT, drag=false, resume=false;
    fv.controls=false;
    var fmt=function(t){t=Math.max(0,t|0);return (t/60|0)+':'+('0'+t%60).slice(-2)};
    var toggle=function(){fv.paused?play(fv):fv.pause()};
    var ui=function(){film.classList.add('ui');clearTimeout(hideT);if(!fv.paused&&!drag)hideT=setTimeout(function(){film.classList.remove('ui')},2200)};
    var draw=function(){var d=fv.duration||1;fill.style.width=(fv.currentTime/d*100)+'%';tc.textContent=fmt(fv.currentTime);bar.setAttribute('aria-valuenow',fv.currentTime|0)};
    var seek=function(e){var r=bar.getBoundingClientRect(),k=Math.min(1,Math.max(0,(e.clientX-r.left)/r.width));if(fv.duration){fv.currentTime=k*fv.duration;draw()}};
    fb.addEventListener('click',function(){film.classList.add('is-playing');play(fv);fr.focus({preventScroll:true})});
    fv.addEventListener('click',function(){resume=false;toggle()}); pp.addEventListener('click',function(){resume=false;toggle()});
    fv.addEventListener('play',function(){film.classList.remove('is-paused');pp.setAttribute('aria-label',L.lPause);ui()});
    fv.addEventListener('pause',function(){film.classList.add('is-paused');pp.setAttribute('aria-label',L.lPlay);ui()});
    fv.addEventListener('loadedmetadata',function(){td.textContent=fmt(fv.duration);bar.setAttribute('aria-valuemax',fv.duration|0)});
    fv.addEventListener('timeupdate',draw);
    fv.addEventListener('progress',function(){var b=fv.buffered;if(b.length&&fv.duration)buf.style.width=(b.end(b.length-1)/fv.duration*100)+'%'});
    fv.addEventListener('ended',function(){film.classList.add('ui')});
    bar.addEventListener('pointerdown',function(e){drag=true;bar.classList.add('drag');bar.setPointerCapture(e.pointerId);seek(e);ui()});
    bar.addEventListener('pointermove',function(e){if(drag)seek(e)});
    bar.addEventListener('pointerup',function(){drag=false;bar.classList.remove('drag');ui()});
    bar.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();e.stopPropagation();fv.currentTime+=e.key==='ArrowRight'?5:-5;draw();ui()}});
    spd.addEventListener('click',function(){ri=(ri+1)%RATES.length;fv.playbackRate=RATES[ri];spd.textContent=RATES[ri]+'×';ui()});
    mu.addEventListener('click',function(){fv.muted=!fv.muted;film.classList.toggle('is-muted',fv.muted);mu.setAttribute('aria-label',fv.muted?L.lUnmute:L.lMute);ui()});
    fsb.addEventListener('click',function(){var d=document;
      if(d.fullscreenElement||d.webkitFullscreenElement){(d.exitFullscreen||d.webkitExitFullscreen).call(d)}
      else if(fr.requestFullscreen)fr.requestFullscreen(); else if(fr.webkitRequestFullscreen)fr.webkitRequestFullscreen(); else if(fv.webkitEnterFullscreen)fv.webkitEnterFullscreen()});
    fr.addEventListener('pointermove',ui);
    fr.addEventListener('keydown',function(e){var k=e.key;
      if(e.target.tagName==='BUTTON'&&(k===' '||k==='Enter'))return;
      if(k===' '||k==='k'){e.preventDefault();toggle()}
      else if(k==='ArrowRight'||k==='ArrowLeft'){e.preventDefault();fv.currentTime+=k==='ArrowRight'?5:-5;draw();ui()}
      else if(k==='m')mu.click(); else if(k==='f')fsb.click()});
    if(IO) new IntersectionObserver(function(es){
      if(!es[0].isIntersecting){if(!fv.paused){resume=true;fv.pause()}}
      else if(resume){resume=false;play(fv)}
    },{threshold:.2}).observe(fv);
  }

  /* ---------- grain: one still paper tile tinted with pencil (light) and sky (dark); grey film grain over the videos ---------- */
  (function(){
    function tile(r,g,b,T,grey){var c=document.createElement('canvas');c.width=c.height=T;var x=c.getContext('2d');if(!x) return '';var d=x.createImageData(T,T);
      for(var i=0;i<d.data.length;i+=4){var v=Math.random()*255|0;d.data[i]=grey?v:r;d.data[i+1]=grey?v:g;d.data[i+2]=grey?v:b;d.data[i+3]=grey?255:v}x.putImageData(d,0,0);return 'url('+c.toDataURL()+')'}
    if($('.grain')){html.style.setProperty('--grain-l',tile(43,45,47,256));html.style.setProperty('--grain-d',tile(244,248,251,256))}
    var hosts=$$('.hero__video,.proof__bg'); if(!hosts.length) return;
    html.style.setProperty('--grain-v',tile(0,0,0,200,true));
    hosts.forEach(function(h){var g=document.createElement('i');g.className='vgrain';g.setAttribute('aria-hidden','true');h.appendChild(g)});
  })();

  if(!window.gsap||!window.ScrollTrigger){html.classList.add('rm','past-hero');return}
  gsap.registerPlugin(ScrollTrigger);

  /* in-page links scroll natively */
  $$('a[href^="#"]').forEach(function(a){a.addEventListener('click',function(e){var h=a.getAttribute('href'); if(h.length<2)return; var t=$(h); if(!t)return; e.preventDefault(); openLinks(false); t.scrollIntoView({behavior:rm?'auto':'smooth'})})});

  /* chapter rail */
  var rail=$$('.rail>a'), plinks=$$('.rail__pop a');
  function setCh(n){n=Math.max(1,n);[rail,plinks].forEach(function(l){l.forEach(function(a,i){a.classList.toggle('on',i===n-1)})})}
  $$('[data-ch]').forEach(function(s){ScrollTrigger.create({trigger:s,start:'top 50%',end:'bottom 50%',onToggle:function(st){if(st.isActive)setCh(+s.dataset.ch)}})});
  setCh(1);
  ScrollTrigger.create({trigger:'.hero__mark',start:'top 80%',end:'max',onToggle:function(s){html.classList.toggle('past-hero',s.isActive||s.progress>0)}});

  /* header and rail turn light over evergreen surfaces: the most recently entered dark section wins */
  var act=[];
  $$('[data-tone="dark"]').forEach(function(s){ScrollTrigger.create({trigger:s,start:s.dataset.ts||'top 55%',end:s.dataset.te||'bottom 45%',onToggle:function(st){
    var i=act.indexOf(s); if(st.isActive){if(i<0)act.push(s)}else if(i>=0)act.splice(i,1);
    html.classList.toggle('tone-dark',act.length>0)}})});
  ScrollTrigger.create({start:0,end:'max',onUpdate:function(st){html.classList.toggle('brand-off',st.scroll()>innerHeight*.6&&st.direction===1)}});

  if(rm){html.classList.add('past-hero');return}

  /* the headline fades in where it stands in the cutout, then the line under it */
  var heroLines=$$('.hero__t .ln>span');
  gsap.set(heroLines,{opacity:0});
  function showHero(){
    gsap.to(heroLines,{opacity:1,duration:.7,ease:EASE,stagger:.08,delay:.2,onComplete:function(){ScrollTrigger.refresh()}});
    gsap.to('.hero__sub',{opacity:1,duration:.7,ease:EASE,delay:.6});
  }
  (document.fonts&&document.fonts.load?document.fonts.load('600 1em "Lexend"'):Promise.resolve()).then(showHero,showHero);

  /* ---------- hero: one frame shape, cutout included, squeezes open to full bleed ----------
     The video is clipped to one polygon: the sky border plus a notch at the bottom left, cut into one band per line
     of the headline. Scrolling down, the bands close right to left from the bottom, so the video wipes the words away
     line by line while the border closes; scrolling up plays it back, top line first. Each line is trimmed at the
     last whole letter left of the edge, so letters leave and return one at a time and never show cut in half. */
  (function(){
    var sec=$('.hero'), stage=$('.hero__stage'), head=$('.hero__head'), vid=$('.hero__video'), clip=$('video',vid), bel=$('.hero__belief');
    if(!sec||!stage||!head) return;
    var parts=$$('.hero__t .ln',head).concat($$('.hero__sub',head)), G=null, pr={p:0};
    var texts=parts.map(function(el){return el.classList.contains('ln')?el.firstElementChild:el});
    function seg(p,a,b){return Math.min(1,Math.max(0,(p-a)/(b-a)))}
    function smooth(t){return t*t*(3-2*t)}
    function px(x,y){return x.toFixed(1)+'px '+y.toFixed(1)+'px'}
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
    function measure(){
      var rs=stage.getBoundingClientRect(), rh=head.getBoundingClientRect(), cs=getComputedStyle(stage);
      var box=parts.map(function(el){var r=el.getBoundingClientRect();return {t:r.top-rs.top,b:r.bottom-rs.top}});
      var cuts=[rh.top-rs.top];
      for(var i=1;i<box.length;i++) cuts.push((box[i-1].b+box[i].t)/2);
      G={w:rs.width,h:rs.height,ft:parseFloat(cs.paddingTop),fs:parseFloat(cs.paddingLeft),r:rh.right-rs.left,cuts:cuts,letters:texts.map(letters)};
    }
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
      var b=seg(p,.56,.7); gsap.set(bel,{opacity:b,y:24*(1-b)});
    }
    gsap.to(pr,{p:1,ease:'none',onUpdate:function(){set(pr.p)},scrollTrigger:{trigger:sec,start:'top top',end:'bottom bottom',scrub:.8,
      onRefresh:function(){measure();set(pr.p)}}});
  })();

  /* arrivals: rise 24px and fade in, once */
  ScrollTrigger.batch('[data-reveal]',{start:'top 88%',once:true,onEnter:function(b){gsap.to(b,{opacity:1,y:0,duration:.7,ease:EASE,stagger:.08,overwrite:true})}});
  var qLines=$$('.quote__t .ln>span');
  gsap.to(qLines,{opacity:1,y:0,duration:.7,ease:EASE,stagger:.08,scrollTrigger:{trigger:'.quote',start:'top 60%',once:true}});

  ScrollTrigger.sort(); ScrollTrigger.refresh();
  addEventListener('load',function(){ScrollTrigger.refresh()});
  var rt; function debRefresh(){clearTimeout(rt);rt=setTimeout(function(){ScrollTrigger.refresh()},250)}
  $$('img[loading="lazy"]').forEach(function(im){if(!im.complete)im.addEventListener('load',debRefresh,{once:true})});
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(debRefresh);
})();
