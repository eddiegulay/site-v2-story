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
    var RATES=[1,1.25,1.5,2], ri=0, hideT, drag=false;
    /* one source of truth: wanted = the viewer wants it playing; seen = it is on screen in a visible tab. Only sync() ever plays or pauses */
    var wanted=false, seen=true, ours=false, goLabel=fb.getAttribute('aria-label');
    /* eased sound: pausing lowers the volume first, then pauses (the card then fades in); playing starts silent and raises it while the card fades out */
    var ramp=0, fading=false;
    var vol=function(to,ms,done){var id=++ramp,from=fv.volume,t0=performance.now();ms=rm?0:ms;
      (function step(now){if(id!==ramp)return;var k=ms?Math.min(1,(now-t0)/ms):1,e=1-Math.pow(1-k,3);fv.volume=from+(to-from)*e;
        if(k<1)requestAnimationFrame(step);else if(done)done()})(t0)};
    var sync=function(){var go=wanted&&seen&&!document.hidden;
      if(go&&(fv.paused||fading)){fading=false;if(fv.paused){fv.volume=0;ours=true;play(fv)}vol(1,450)}
      else if(!go&&!fv.paused&&!fading){fading=true;vol(0,300,function(){fading=false;ours=true;fv.pause()})}};
    fv.controls=false;
    var fmt=function(t){t=Math.max(0,t|0);return (t/60|0)+':'+('0'+t%60).slice(-2)};
    var toggle=function(){wanted=fv.paused;sync()};
    var ui=function(){film.classList.add('ui');clearTimeout(hideT);if(!fv.paused&&!drag)hideT=setTimeout(function(){film.classList.remove('ui')},2200)};
    var draw=function(){var d=fv.duration||1;fill.style.width=(fv.currentTime/d*100)+'%';tc.textContent=fmt(fv.currentTime);bar.setAttribute('aria-valuenow',fv.currentTime|0)};
    var seek=function(e){var r=bar.getBoundingClientRect(),k=Math.min(1,Math.max(0,(e.clientX-r.left)/r.width));if(fv.duration){fv.currentTime=k*fv.duration;draw()}};
    fb.addEventListener('click',function(){film.classList.add('is-playing');wanted=true;sync();fr.focus({preventScroll:true})});
    fv.addEventListener('click',toggle); pp.addEventListener('click',toggle);
    fv.addEventListener('play',function(){if(!ours)wanted=true;ours=false;film.classList.add('is-playing');film.classList.remove('is-paused');pp.setAttribute('aria-label',L.lPause);ui()});
    fv.addEventListener('pause',function(){if(!ours&&seen)wanted=false;ours=false;film.classList.add('is-paused');if(!fv.ended)fb.setAttribute('aria-label',L.lResume);pp.setAttribute('aria-label',L.lPlay);ui()});
    fv.addEventListener('loadedmetadata',function(){td.textContent=fmt(fv.duration);bar.setAttribute('aria-valuemax',fv.duration|0)});
    fv.addEventListener('timeupdate',draw);
    fv.addEventListener('progress',function(){var b=fv.buffered;if(b.length&&fv.duration)buf.style.width=(b.end(b.length-1)/fv.duration*100)+'%'});
    fv.addEventListener('ended',function(){wanted=false;film.classList.remove('is-playing');fb.setAttribute('aria-label',goLabel);film.classList.add('ui')});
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
    /* leaving (up or down) pauses; coming back plays again, only if the viewer had it playing */
    if(IO) new IntersectionObserver(function(es){seen=es[0].intersectionRatio>=.25;sync()},{threshold:[0,.25,.5]}).observe(fv);
    document.addEventListener('visibilitychange',sync);
    /* large screens: the card's centred position; the browser's own scroll snap (CSS) settles it there */
    var stick=$('.film__stick'), wide=matchMedia('(min-width:861px)');
    if(stick){
      var place=function(){html.style.setProperty('--film-top',wide.matches?Math.max(0,(innerHeight-stick.offsetHeight)/2)+'px':'')};
      place(); addEventListener('resize',place);
    }
  }

  /* ---------- grain: one still paper tile tinted with pencil (light) and sky (dark); grey film grain over the videos ---------- */
  (function(){
    function tile(r,g,b,T,grey){var c=document.createElement('canvas');c.width=c.height=T;var x=c.getContext('2d');if(!x) return '';var d=x.createImageData(T,T);
      for(var i=0;i<d.data.length;i+=4){var v=Math.random()*255|0;d.data[i]=grey?v:r;d.data[i+1]=grey?v:g;d.data[i+2]=grey?v:b;d.data[i+3]=grey?255:v}x.putImageData(d,0,0);return 'url('+c.toDataURL()+')'}
    if($('.grain')){html.style.setProperty('--grain-l',tile(43,45,47,256));html.style.setProperty('--grain-d',tile(244,248,251,256))}
    var hosts=$$('.hero__video,.proof__bg,.film__play'); if(!hosts.length) return;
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
  if(!$('.hero')) html.classList.add('past-hero');
  if($('.hero__mark')) ScrollTrigger.create({trigger:'.hero__mark',start:'top 80%',end:'max',onToggle:function(s){html.classList.toggle('past-hero',s.isActive||s.progress>0)}});

  /* header and rail turn light over evergreen surfaces: the most recently entered dark section wins */
  var act=[];
  $$('[data-tone="dark"]').forEach(function(s){ScrollTrigger.create({trigger:s,start:s.dataset.ts||'top 55%',end:s.dataset.te||'bottom 45%',onToggle:function(st){
    var i=act.indexOf(s); if(st.isActive){if(i<0)act.push(s)}else if(i>=0)act.splice(i,1);
    html.classList.toggle('tone-dark',act.length>0)}})});
  ScrollTrigger.create({start:0,end:'max',onUpdate:function(st){html.classList.toggle('brand-off',st.scroll()>innerHeight*.6&&st.direction===1)}});

  if(rm){html.classList.add('past-hero');return}

  /* ---------- hero: one unit.
     The video is clipped by one outline: the frame, its rounded corners and the notch cut into its bottom right
     corner. Nothing is painted over the video, so the notch and the frame cannot drift apart.
     Every moving part is a number in S; render() is the only thing that touches the page.
     Two drivers write S: the load timeline (plays once) and the scroll position (scrubbed, both ways). ---------- */
  (function(){
    var sec=$('.hero'), stage=$('.hero__stage'), vid=$('.hero__video'), clip=$('video',vid), head=$('.hero__head'),
        bel=$('.hero__belief'), lines=$$('.hero__t .ln>span'), cta=$('.hero__cta');
    if(!sec||!stage||!vid) return;
    var watch=cta&&$('.hero__watch',cta), wa=cta&&$$('.btn',cta)[1], line=cta&&$('.hero__line path',cta);
    var RAD=10, PAD=14;
    /* load state: br = frame's bottom right corner (1 round, 0 square), grow = notch to watch width,
       watch/waOp = opacities, nr = notch corners (0 square, 1 round), push = WhatsApp in, line = drawn */
    var S={br:1,grow:0,watch:0,nr:0,push:0,wa:0,line:0};
    var G=null, P=0, introDone=false, intro=null;

    function seg(p,a,b){return Math.min(1,Math.max(0,(p-a)/(b-a)))}
    function smooth(t){return t*t*(3-2*t)}
    function f2(n){return Math.round(n*100)/100}

    function measure(){
      var cs=getComputedStyle(stage);
      G={W:stage.clientWidth,H:stage.clientHeight,ft:parseFloat(cs.paddingTop),fs:parseFloat(cs.paddingLeft)};
      if(cta&&watch&&wa){
        var gap=wa.offsetLeft-(watch.offsetLeft+watch.offsetWidth);
        G.full=cta.offsetWidth; G.shift=wa.offsetWidth+gap; G.first=G.full-G.shift; G.nh=cta.offsetHeight;
        /* the S line: down the watch button's left, along its bottom, up the gap, along WhatsApp's top, down its right */
        var o=5, rr=6+o, A=' A'+rr+' '+rr+' 0 0 ';
        var aL=watch.offsetLeft-o, aT=watch.offsetTop-o, aR=watch.offsetLeft+watch.offsetWidth+o, aB=watch.offsetTop+watch.offsetHeight+o;
        var bL=wa.offsetLeft-o, bT=wa.offsetTop-o, bR=wa.offsetLeft+wa.offsetWidth+o, bB=wa.offsetTop+wa.offsetHeight+o, m=(aR+bL)/2;
        line.setAttribute('d','M'+aL+' '+(aT+rr)+' V'+(aB-rr)+A+'0 '+(aL+rr)+' '+aB+' H'+(m-rr)+A+'0 '+m+' '+(aB-rr)+
          ' V'+(bT+rr)+A+'1 '+(m+rr)+' '+bT+' H'+(bR-rr)+A+'1 '+bR+' '+(bT+rr)+' V'+(bB-rr));
        G.len=line.getTotalLength();
        line.style.strokeDasharray=G.len;
      }
    }

    /* the exit, as a pure function of scroll: line retracts, WhatsApp pushes out, watch fades,
       notch closes (keeping its round corners), then the frame corner rounds again */
    function exitState(e){
      return {line:1-seg(e,0,.25),push:1-seg(e,.27,.5),wa:1-seg(e,.27,.35),watch:1-seg(e,.5,.64),
              grow:1-seg(e,.62,.86),nr:1,br:seg(e,.88,1)};
    }

    function outline(k,st){
      var W=G.W,H=G.H,f=G.fs*(1-k),t=G.ft*(1-k),R=RAD*(1-k),x0=f,y0=t,x1=W-f,y1=H-f;
      var nw=G.full?(G.first*st.grow+G.shift*st.push):0, nh=G.nh||0;
      var d='M'+f2(x0+R)+' '+f2(y0)+' H'+f2(x1-R)+' A'+R+' '+R+' 0 0 1 '+f2(x1)+' '+f2(y0+R);
      if(nw>.5){
        var r=Math.min(RAD*st.nr*(1-k),nw/2,nh/2);
        d+=' V'+f2(y1-nh-r)+' A'+f2(r)+' '+f2(r)+' 0 0 1 '+f2(x1-r)+' '+f2(y1-nh)+
           ' H'+f2(x1-nw+r)+' A'+f2(r)+' '+f2(r)+' 0 0 0 '+f2(x1-nw)+' '+f2(y1-nh+r)+
           ' V'+f2(y1-r)+' A'+f2(r)+' '+f2(r)+' 0 0 1 '+f2(x1-nw-r)+' '+f2(y1);
      }else{
        var rb=R*st.br;
        d+=' V'+f2(y1-rb)+' A'+f2(rb)+' '+f2(rb)+' 0 0 1 '+f2(x1-rb)+' '+f2(y1);
      }
      return d+' H'+f2(x0+R)+' A'+R+' '+R+' 0 0 1 '+f2(x0)+' '+f2(y1-R)+' V'+f2(y0+R)+' A'+R+' '+R+' 0 0 1 '+f2(x0+R)+' '+f2(y0)+' Z';
    }

    function render(){
      if(!G) return;
      var p=P, k=smooth(seg(p,.02,.45)), e=seg(p,.01,.3);
      var st=(introDone&&e>0)?exitState(e):S;
      vid.style.clipPath="path('"+outline(k,st)+"')";
      if(cta&&G.full){
        var dx=G.fs*k;
        cta.style.transform='translate('+f2(dx)+'px,'+f2(dx)+'px)';
        watch.style.opacity=st.watch; watch.style.transform='translateX('+f2(G.shift*(1-st.push))+'px)';
        wa.style.opacity=st.wa; wa.style.transform='translateX('+f2(24*(1-st.push))+'px)';
        line.style.strokeDashoffset=f2(G.len*(1-st.line));
        cta.style.pointerEvents=(st.push===1&&st.watch===1)?'auto':'none';
      }
      /* the headline wipes out line by line, last line first, finishing as the last button disappears */
      var hp=seg(p,.01,.01+.64*.29);
      for(var i=0;i<lines.length;i++){
        var j=lines.length-1-i, w=smooth(seg(hp,j*.25,j*.25+.5));
        lines[i].style.clipPath=w>0?'inset(-20% '+f2(100*w)+'% -20% -20%)':'';
      }
      if(clip) clip.style.transform='scale('+(1.12-.12*smooth(seg(p,0,.6))).toFixed(4)+')';
      vid.style.setProperty('--dim',seg(p,.5,.62));
      var b=seg(p,.56,.7); bel.style.opacity=b; bel.style.transform='translateY('+f2(24*(1-b))+'px)';
    }

    /* driver 1: page load */
    gsap.set(lines,{opacity:0});
    function load(){
      measure(); render();
      intro=gsap.timeline({delay:.2,onUpdate:render,onComplete:function(){introDone=true;render()}});
      intro.to(lines,{opacity:1,duration:.7,ease:EASE,stagger:.08});
      if(cta&&G.full){
        intro.to(S,{br:0,duration:.45,ease:'power2.inOut'},'+=.15')
          .to(S,{grow:1,duration:.65,ease:EASE},'+=.1')
          .to(S,{watch:1,duration:.45,ease:'power1.out'})
          .to(S,{nr:1,duration:.55,ease:'power2.inOut'})
          .to(S,{push:1,duration:.75,ease:'power2.inOut'},'+=.15')
          .to(S,{wa:1,duration:.45,ease:'power1.out'},'<.35')
          .to(S,{line:1,duration:1.6,ease:'power1.inOut'},'+=.3');
      }
    }
    (document.fonts&&document.fonts.load?document.fonts.load('600 1em "Lexend"'):Promise.resolve()).then(load,load);

    /* driver 2: scroll. Scrolling before the load sequence ends finishes it first, so the drivers never fight. */
    var pr={p:0};
    gsap.to(pr,{p:1,ease:'none',scrollTrigger:{trigger:sec,start:'top top',end:'bottom bottom',scrub:.8,
      onRefresh:function(){measure();render()}},
      onUpdate:function(){P=pr.p; if(P>.005&&intro&&!introDone) intro.progress(1); render()}});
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

/* conditions section: map, pinned conditions, charts, indicator */
(function(){
const S=document.getElementById('ch02'),MAP=window.TZMAP;if(!S||!MAP||!document.getElementById('cn-svg'))return;const L=S.dataset;
const V={'Dar es Salaam':844,'Mwanza':691,'Geita':617,'Pwani':578,'Rukwa':561,'Morogoro':553,'Shinyanga':552,'Mara':551,'Arusha':549,'Kagera':541,'Mbeya':532,'Katavi':518,'Dodoma':507,'Singida':504,'Kigoma':498,'Simiyu':484,'Tabora':483,'Manyara':478,'Iringa':467,'Tanga':465,'Songwe':438,'Njombe':426,'Mtwara':401,'Kilimanjaro':391,'Ruvuma':385,'Lindi':358};
const PT={'Katavi':94,'Geita':82,'Shinyanga':78,'Kigoma':77,'Simiyu':75,'Singida':74,'Tabora':73,'Dodoma':72,'Rukwa':70,'Mara':70,'Kagera':66,'Mwanza':64,'Songwe':62,'Tanga':58,'Ruvuma':58,'Morogoro':58,'Dar es Salaam':57,'Manyara':55,'Pwani':54,'Mtwara':54,'Lindi':53,'Mbeya':51,'Arusha':51,'Iringa':50,'Njombe':43,'Kilimanjaro':37};
const LO=358,HI=844,col=v=>`color-mix(in oklab, var(--lake) ${Math.round(10+(v-LO)/(HI-LO)*90)}%, var(--sky))`;
const svg=document.getElementById('cn-svg'),NS='http://www.w3.org/2000/svg',fig=document.getElementById('cn-cmap');
svg.setAttribute('viewBox',`0 0 ${MAP.w} ${MAP.h}`);
const g=document.createElementNS(NS,'g');svg.appendChild(g);
for(const [n,r] of Object.entries(MAP.r)){
  const p=document.createElementNS(NS,'path');p.setAttribute('d',r.d);p.dataset.n=n;
  if(n in V)p.style.fill=col(V[n]);else{p.classList.add('nd');p.dataset.z=1}
  g.appendChild(p);
}
const dar=MAP.r['Dar es Salaam'].c,pin=document.createElementNS(NS,'g');pin.setAttribute('class','pin');
pin.innerHTML=`<line x1="${dar[0]+16}" y1="${dar[1]}" x2="${MAP.w+30}" y2="${dar[1]}"/><circle class="ring" cx="${dar[0]}" cy="${dar[1]}" r="16"/><circle class="dot" cx="${dar[0]}" cy="${dar[1]}" r="7"/>`;
svg.appendChild(pin);
const call=document.getElementById('cn-call');
const place=()=>{const b=svg.getBoundingClientRect(),s=Math.min(b.width/MAP.w,b.height/MAP.h),ox=(b.width-MAP.w*s)/2,oy=(b.height-MAP.h*s)/2;call.style.left=(ox+(MAP.w+30)*s+10)+'px';call.style.top=(oy+dar[1]*s)+'px';call.style.transform='translateY(-1.2em)'};
place();addEventListener('resize',place);
const tip=document.getElementById('cn-tip');
g.addEventListener('pointermove',e=>{const p=e.target;if(!p.dataset.n)return;
  g.querySelectorAll('.on').forEach(x=>x.classList.remove('on'));p.classList.add('on');const n=p.dataset.n;
  tip.innerHTML=p.dataset.z?`<b>${n}</b><span>${L.tipNone}</span>`:`<b>${n}</b><span><em>${V[n]}</em> ${L.tipS}</span><span><em>${PT[n]}</em> ${L.tipP}</span>`;
  const fr=fig.getBoundingClientRect();tip.style.left=(e.clientX-fr.left)+'px';tip.style.top=(e.clientY-fr.top)+'px';tip.classList.add('show')});
g.addEventListener('pointerleave',()=>{tip.classList.remove('show');g.querySelectorAll('.on').forEach(x=>x.classList.remove('on'))});

/* pinning: the sizes of the headline and the line set where the conditions rest */
const sec=document.getElementById('ch02'),ha=document.getElementById('cn-ha'),hb=document.getElementById('cn-hb'),cl=document.getElementById('cn-cl'),h2=ha.firstElementChild;
const textW=el=>{const r=document.createRange();r.selectNodeContents(el);let m=0;for(const b of r.getClientRects())m=Math.max(m,b.right);return m-el.getBoundingClientRect().left};
const size=()=>{
  /* the headline keeps the site's line break when there is room; otherwise it breaks earlier so it never runs into the map */
  h2.style.maxWidth='';const pad=cl.getBoundingClientRect().left;
  if(innerWidth>860&&innerWidth-2*pad-textW(h2)-48<560)h2.style.maxWidth='9em';
  const pt=parseFloat(getComputedStyle(ha).paddingTop),txt=ha.offsetHeight-pt+hb.offsetHeight;
  sec.style.setProperty('--ha',ha.offsetHeight+'px');sec.style.setProperty('--hb',hb.offsetHeight+'px');
  sec.style.setProperty('--hw',textW(h2)+'px');
  if(!sec.classList.contains('docked'))sec.style.setProperty('--lift',Math.max(0,(innerHeight-txt)/2-pt)+'px');
  sec.style.setProperty('--lw',(cl.clientWidth)+'px');
  sec.style.setProperty('--rx',document.getElementById('cn-stage').getBoundingClientRect().left+'px');
  if(typeof fit==='function')fit();place()};
/* the conditions: copies of the step sentences, placed on the pinned layer (phones read the steps themselves) */
const sts=[...document.querySelectorAll('.cn__st')],ptsEl=document.getElementById('cn-pts');
const pts=[null,...sts.map(s=>{const p=s.firstElementChild.cloneNode(true);p.className='gaps__s cn__pt';ptsEl.appendChild(p);return p})];
const figs=[...document.querySelectorAll('.cn__r>[data-i]')].sort((a,b)=>a.dataset.i-b.dataset.i);
const still=matchMedia('(prefers-reduced-motion: reduce)');
/* every change, both columns, the same way: the old one leaves quickly in the scroll's direction,
   then the new one comes in from the other side and settles. Never two at once. */
const OUT={duration:170,easing:'cubic-bezier(.5,0,1,1)',fill:'forwards'};
const IN={duration:620,delay:140,easing:'cubic-bezier(.22,1,.36,1)',fill:'forwards'};
const swap=(list,k,dir,dy)=>list.forEach((el,i)=>{if(!el)return;
  const op=+getComputedStyle(el).opacity;
  el.getAnimations().forEach(a=>{a.commitStyles();a.cancel()});
  const fast=still.matches||dir===0;
  if(i===k){
    if(fast){el.style.opacity=1;el.style.transform='none';return}
    if(op<.05){el.style.opacity=0;el.style.transform=`translateY(${dir*dy}px)`}
    el.animate([{opacity:1,transform:'none'}],op<.05?IN:{...IN,delay:0});
  }else if(op>.01&&!fast){
    el.animate([{opacity:0,transform:`translateY(${-dir*dy*.6}px)`}],OUT);
  }else{el.style.opacity=0;el.style.transform='none'}
});
const marks=[...document.querySelectorAll('#cn-ind i')];
let cur=-1;
const show=(k,dir)=>{cur=k;
  swap(pts,k,dir,36);swap(figs,k,dir,24);
  sec.classList.toggle('docked',k>0);
  figs.forEach((f,i)=>f.classList.toggle('on',i===k));
  marks.forEach((m,i)=>{m.classList.toggle('on',i+1===k);m.classList.toggle('done',i+1<k)});
  if(k===0)place();
  fit();clearTimeout(sizeT);sizeT=setTimeout(size,900)};
let sizeT=0;
/* every chart fits between the line it starts on and the indicator: a chart that would reach the indicator is set slightly smaller (never under 85%) */
const ind=document.getElementById('cn-ind');
const fit=()=>{if(innerWidth<=860){figs.forEach(f=>{f.style.scale='';f.style.marginTop=''});pts.forEach(p=>p&&(p.style.marginBottom=''));return}
  const stop=ind.offsetTop-20;
  figs.forEach((f,i)=>{if(!i)return;f.style.marginTop='';const s=Math.max(.85,Math.min(1,(stop-f.offsetTop)/f.offsetHeight));f.style.scale=s<.999?s:''});
  /* one fixed line for every condition: the tallest chart sets it; every chart ends on it and every condition sits on it */
  let line=0;figs.forEach((f,i)=>{if(!i)return;f.style.marginTop='';line=Math.max(line,f.offsetTop+f.offsetHeight*(+f.style.scale||1))});
  figs.forEach((f,i)=>{if(!i)return;f.style.marginTop=(line-f.offsetHeight*(+f.style.scale||1))+'px'});
  pts.forEach(p=>{if(p)p.style.marginBottom=Math.max(0,innerHeight-line)+'px'});
  const f=figs[cur];ind.classList.toggle('off',!!f&&cur>0&&f.offsetTop+f.offsetHeight*(+f.style.scale||1)>stop+4)};
/* scroll picks the condition: a line every half screen once the headline has docked; going back needs a little more, so stopping on a line does not flicker */
const pick=()=>{
  if(innerWidth<=860)return;
  const y=scrollY,start=cl.getBoundingClientRect().top+scrollY+parseFloat(getComputedStyle(sec).getPropertyValue('--lift')),step=sts[0].offsetHeight;
  const line=i=>start+innerHeight*.06+(i-1)*step;
  let down=0,up=0;for(let i=1;i<pts.length;i++){if(y>=line(i))down=i;if(y>=line(i)-60)up=i}
  let k=cur<0?down:cur;if(down>k)k=down;else if(up<k)k=up;
  if(k===cur)return;
  show(k,cur<0?0:Math.sign(k-cur));
};
let tick=0;
addEventListener('scroll',()=>{if(!tick)tick=requestAnimationFrame(()=>{tick=0;pick()})},{passive:true});
addEventListener('resize',()=>{size();pick()});
new ResizeObserver(size).observe(hb);new ResizeObserver(size).observe(ha);
/* the headline's padding also eases when it docks; measure again once it has settled */
ha.addEventListener('transitionend',size);
size();pick();
})();
