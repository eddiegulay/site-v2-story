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
    /* subtitles: drawn in our own box above the controls (the browser's own stay hidden); on by default, in the page's language */
    var ccb=$('.fc__cc'), ccx=$('.film__cc'), trk=null, ccOn=true, ccLang=html.lang==='sw'?'sw':'en';
    for(var ti=0;ti<fv.textTracks.length;ti++){var tt=fv.textTracks[ti];if(tt.language===ccLang){trk=tt;tt.mode='hidden'}else tt.mode='disabled'}
    var cue=function(){var a=ccOn&&trk&&trk.activeCues,t=a&&a.length?a[0].text:'';if(ccx.textContent===t)return;ccx.textContent='';
      if(t){var sp=document.createElement('span');sp.textContent=t;ccx.appendChild(sp)}};
    if(trk&&ccb&&ccx){
      trk.addEventListener('cuechange',cue); fv.addEventListener('seeked',cue);
      ccb.addEventListener('click',function(){ccOn=!ccOn;film.classList.toggle('cc-off',!ccOn);ccb.setAttribute('aria-label',ccOn?L.lCcoff:L.lCcon);cue();ui()});
      /* iPhone full screen shows the browser's own subtitles instead */
      fv.addEventListener('webkitbeginfullscreen',function(){if(ccOn)trk.mode='showing'});
      fv.addEventListener('webkitendfullscreen',function(){trk.mode='hidden'});
    } else if(ccb) ccb.hidden=true;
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
    /* the first time the film comes into view it starts by itself, muted; a "sound on" button at the top right unmutes it.
       Reduced motion: no autoplay. A viewer who pauses it is never overridden. */
    var auto=false, snd=document.createElement('button');
    snd.type='button'; snd.className='film__snd'; snd.setAttribute('aria-label',L.lUnmute);
    snd.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M16 9l5 6M21 9l-5 6"/></svg><span>'+L.lUnmute+'</span>';
    fr.appendChild(snd);
    var unmuted=function(){film.classList.remove('is-muted','is-auto');mu.setAttribute('aria-label',L.lMute)};
    snd.addEventListener('click',function(){fv.muted=false;fv.volume=1;unmuted();ui()});
    fv.addEventListener('volumechange',function(){if(!fv.muted)unmuted()});
    if(IO) new IntersectionObserver(function(es){seen=es[0].intersectionRatio>=.25;
      if(seen&&!auto&&!rm&&!wanted&&fv.currentTime===0){auto=true;fv.muted=true;film.classList.add('is-muted','is-auto','is-playing');mu.setAttribute('aria-label',L.lUnmute);wanted=true}
      sync()},{threshold:[0,.25,.5]}).observe(fv);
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
    var hosts=$$('.hero__video,.film__play'); if(!hosts.length) return;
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

/* what Twiga offers: the guide's chat engine in a carousel (ported from proto/features). Data in offers-chats.js. */
/* captions, and which guide video each slide plays; poster = the guide's poster message */


(function(){
/* ---------- maths, from remotion/shared/visuals.ts and motion.ts ---------- */
function clamp01(x){return x<0?0:x>1?1:x}
function lerp(a,b,t){return a+(b-a)*t}
function easeInOut(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2}
function bezier(x1,y1,x2,y2){ // cubic-bezier, as Remotion's Easing.bezier
  function A(a,b){return 1-3*b+3*a} function B(a,b){return 3*b-6*a} function C(a){return 3*a}
  function calc(t,a,b){return((A(a,b)*t+B(a,b))*t+C(a))*t} function slope(t,a,b){return 3*A(a,b)*t*t+2*B(a,b)*t+C(a)}
  return function(x){
    if(x<=0) return 0; if(x>=1) return 1;
    var lo=0,hi=1,t=x,i;
    for(i=0;i<8;i++){var s=slope(t,x1,x2); if(Math.abs(s)<1e-6) break; t-=(calc(t,x1,x2)-x)/s}
    if(!(t>=0&&t<=1)||Math.abs(calc(t,x1,x2)-x)>1e-5){t=x; for(i=0;i<40;i++){var v=calc(t,x1,x2); if(Math.abs(v-x)<1e-6) break; if(v<x) lo=t; else hi=t; t=(lo+hi)/2}}
    return calc(t,y1,y2);
  };
}
var CURVE={entrance:bezier(.23,1,.32,1),exit:bezier(.3,0,.8,.15),effects:bezier(.05,.7,.1,1)};
function curveAt(t,at,dur,c){return c(clamp01((t-at)/dur))}
function layoutProgress(t,at,dur){var c=clamp01((t-at)/dur);return 1-Math.pow(1-c,3)}

var sec=document.querySelector('.fx'); if(!sec||!window.GUIDE) return;
var SLIDES=JSON.parse(sec.getAttribute('data-slides')), LBL=JSON.parse(sec.getAttribute('data-l'));
var PHONE=matchMedia('(max-width:760px)').matches; if(PHONE) sec.classList.add('fx--phone'); // larger chat text on phones, set before bubbles are measured
var RM=matchMedia('(prefers-reduced-motion: reduce)').matches, SQUASH=!RM;

/* squash and stretch on arrival: the bubble stretches up to 4% as it rises, squashes 2.5% as it lands, area kept */
function squash(u){
  if(u<=0||u>=.9) return 0;
  return u<.45 ? .04*Math.sin(Math.PI*u/.45) : -.025*Math.sin(Math.PI*(u-.45)/.45);
}
/* motion.ts track(), minus blur */
function track(t,inn,out){
  var pIn=curveAt(t,inn.at,inn.dur,CURVE.entrance), pOut=out?curveAt(t,out.at,out.dur,CURVE.exit):0;
  var aIn=inn.dur*.55, aOut=out?out.dur*.6:0;
  var alphaIn=curveAt(t,inn.at,aIn,CURVE.effects), alphaOut=out?curveAt(t,out.at+(out.dur-aOut),aOut,CURVE.effects):0;
  var y=lerp(inn.from.y,0,pIn)+(out?lerp(0,out.to.y,pOut):0);
  var s=lerp(inn.from.scale,1,pIn)*(out?lerp(1,out.to.scale,pOut):1);
  var k=SQUASH?squash((t-inn.at)/inn.dur):0, sy=s*(1+k), sx=s/(1+k);
  return {o:+(alphaIn*(1-alphaOut)).toFixed(4), tf:'translateY('+y.toFixed(2)+'px) scale('+sx.toFixed(4)+','+sy.toFixed(4)+')'};
}

/* ---------- rich text, as remotion/shared/richText.tsx ---------- */
var BOUND=' \t\n.,;:!?()"\'[]{}<>/\\-';
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
function inline(s){
  var TAG={'*':'b','_':'i','~':'s'}, out='', i=0;
  while(i<s.length){
    var c=s[i], done=false;
    if(TAG[c]&&(i===0||BOUND.indexOf(s[i-1])>=0)&&s[i+1]&&!/\s/.test(s[i+1])&&s[i+1]!==c){
      for(var j=i+1;j<s.length;j++){
        if(s[j]==='\n') break;
        if(s[j]===c&&s[j-1]!==c&&s[j+1]!==c&&!/\s/.test(s[j-1])&&(j+1>=s.length||BOUND.indexOf(s[j+1])>=0)){
          if(j>i+1){out+='<'+TAG[c]+'>'+esc(s.slice(i+1,j))+'</'+TAG[c]+'>'; i=j+1; done=true}
          break;
        }
      }
    }
    if(!done){out+=esc(c); i++}
  }
  return out;
}
function rich(text){
  var lines=text.split('\n');
  if(!lines.some(function(l){return /^> /.test(l)})) return inline(text);
  var out='', q=[];
  function flush(){if(q.length){out+='<span class="qt">'+q.join('')+'</span>';q=[]}}
  lines.forEach(function(l){
    if(/^> ?/.test(l)){var b=l.replace(/^> ?/,''); q.push('<span class="bl">'+(b?inline(b):'&nbsp;')+'</span>')}
    else{flush(); out+='<span class="bl">'+(l?inline(l):'&nbsp;')+'</span>'}
  });
  flush(); return out;
}
function hash(n){var x=Math.sin(n*127.1)*43758.5453;return x-Math.floor(x)}
function docCard(c){
  var rows='', n=c.rows||5, prose=c.layout==='prose';
  for(var i=0;i<n;i++){
    var la=50+Math.round(hash(i*3+1)*24), a=78+Math.round(hash(i*3+2)*16), b=46+Math.round(hash(i*3+3)*26);
    rows+='<div class="doc__row">'+(prose?'':'<div class="doc__lab"><i style="width:'+la+'%"></i></div>')+'<div class="doc__txt"><i style="width:'+a+'%"></i><i style="width:'+b+'%"></i></div></div>';
  }
  return '<div class="doc'+(prose?' doc--prose':'')+'"><div class="doc__h"><div><div class="doc__t">'+esc(c.title)+'</div><div class="doc__s">'+esc(c.subtitle)+'</div></div>'+(c.badge?'<div class="doc__b">'+esc(c.badge)+'</div>':'')+'</div><div class="doc__body">'+rows+'</div></div>';
}
function bubbleHTML(m){
  var side=' bb--'+m.side;
  if(m.kind==='card') return '<div class="bb bb--card'+side+'">'+docCard(m.card)+'</div>';
  var long=m.fontSize==='21px'?' bb--long':'';
  return '<div class="bb'+side+long+'">'+rich(m.text)+'</div>';
}
function tsHTML(m){return m.time?'<div class="ts">'+m.time+'</div>':''}

/* ---------- one scene: ChatScene.tsx ---------- */
var ENTER_DUR=.5, VISIBLE=2, ROW_GAP=30, CENTER_Y=540, MAX_H=900;
function Scene(slide){
  var msgs=GUIDE.chats[slide.slug], n=msgs.length, sched=[], cur=GUIDE.schedule.DEFAULT_INTRO;
  msgs.forEach(function(m){var ts=cur, bs=ts+m.typingDur; cur=bs+m.dwell; sched.push({ts:ts,bs:bs})});
  this.dur=sched[n-1].bs+msgs[n-1].dwell+GUIDE.schedule.DEFAULT_TAIL;
  this.poster=sched[slide.poster].bs+1;
  this.msgs=msgs; this.sched=sched;
  var el=document.createElement('div'); el.className='sc';
  var dots='<div class="dots"><span></span><span></span><span></span></div>';
  var h='<div class="sc__fit"><div class="sc__cam"><div class="sc__rig"><div class="sc__col">';
  msgs.forEach(function(m){
    h+='<div class="sc__r sc__r--'+m.side+' sc__ty"><div class="bb bb--type bb--'+m.side+'">'+dots+'</div></div>';
    h+='<div class="sc__r sc__r--'+m.side+' sc__msg">'+bubbleHTML(m)+tsHTML(m)+'</div>';
  });
  h+='</div></div></div></div><div class="sc__ov"></div><div class="sc__m">';
  msgs.forEach(function(m){h+='<div class="sc__r--'+m.side+'">'+bubbleHTML(m)+tsHTML(m)+'</div>'});
  h+='<div class="sc__r--left"><div class="bb bb--type bb--left">'+dots+'</div></div></div>';
  el.innerHTML=h;
  this.el=el;
  this.cam=el.querySelector('.sc__cam'); this.rig=el.querySelector('.sc__rig'); this.col=el.querySelector('.sc__col'); this.ov=el.querySelector('.sc__ov');
  var ty=el.querySelectorAll('.sc__ty'), ms=el.querySelectorAll('.sc__msg');
  this.rows=msgs.map(function(m,i){
    return {ty:ty[i], pill:ty[i].firstChild, dots:[].slice.call(ty[i].querySelectorAll('.dots span')),
            row:ms[i], bub:ms[i].firstChild, ts:ms[i].querySelector('.ts')};
  });
  this.heights=null; this.typingH=70; this.t=0; this.leave=null;
}
Scene.prototype.measure=function(){
  var m=this.el.querySelector('.sc__m').children, hs=[];
  for(var i=0;i<this.msgs.length;i++) hs.push(m[i].offsetHeight||80);
  this.heights=hs; this.typingH=m[this.msgs.length].firstChild.offsetHeight||70;
};
Scene.prototype.render=function(t,ov){
  var msgs=this.msgs, sched=this.sched, n=msgs.length, H=this.heights||msgs.map(function(){return 90});
  var meta=msgs.map(function(m,i){
    var s=sched[i], tAppear=clamp01((t-s.ts)/.22), tCollapse=clamp01((t-s.bs)/.3);
    var exitAt=i+VISIBLE<n?sched[i+VISIBLE].bs:null;
    return {tAppear:tAppear, reveal:tAppear*(1-tCollapse), enterL:layoutProgress(t,s.bs,ENTER_DUR),
            exitL:exitAt===null?0:layoutProgress(t,exitAt,ENTER_DUR), exitAt:exitAt};
  });
  var colH=0;
  for(var i=0;i<n;i++){
    var M=meta[i], R=this.rows[i], m=msgs[i], s=sched[i], depth=0;
    for(var j=i+1;j<n;j++) depth+=meta[j].enterL;
    var restZ=-depth*30, entryZ=(1-M.enterL)*52;
    var tyH=(this.typingH+ROW_GAP)*M.reveal, rowH=(H[i]+ROW_GAP)*M.enterL*(1-M.exitL);
    colH+=rowH+tyH;
    // typing pill. Anticipation: in its last 0.18s it squashes a little, then gives way to the bubble
    R.ty.style.height=tyH.toFixed(2)+'px';
    R.ty.style.transform='translateZ('+restZ.toFixed(1)+'px)';
    var a=clamp01((t-(s.bs-.18))/.18), k=SQUASH&&t<s.bs?-.06*Math.sin(Math.PI*a):0, ps=.86+.14*M.tAppear;
    R.pill.style.opacity=M.reveal.toFixed(3);
    R.pill.style.transform='translateY('+((1-M.tAppear)*14).toFixed(2)+'px) scale('+(ps/(1+k)).toFixed(4)+','+(ps*(1+k)).toFixed(4)+')';
    R.pill.style.transformOrigin=m.side==='right'?'bottom right':'bottom left';
    if(M.reveal>0) for(var d=0;d<3;d++) R.dots[d].style.transform='translateY('+(-10*Math.max(0,Math.sin(t*6.5-d*.9))).toFixed(2)+'px)';
    // the message
    R.row.style.height=rowH.toFixed(2)+'px';
    R.row.style.transform='translateZ('+(restZ+entryZ).toFixed(1)+'px)';
    var mo=track(t,{at:s.bs,dur:ENTER_DUR,from:{y:26,scale:.9}},M.exitAt===null?null:{at:M.exitAt,dur:ENTER_DUR,to:{y:-52,scale:.9}});
    R.bub.style.opacity=mo.o; R.bub.style.transform=mo.tf;
    R.bub.style.transformOrigin=m.side==='right'?'bottom right':'bottom left';
    if(R.ts) R.ts.style.opacity=mo.o;
  }
  var lim=this.maxH||MAX_H, cs=Math.max(.4,Math.min(1,lim/Math.max(colH,1))), scrollY=colH/2-CENTER_Y;
  if(PHONE&&colH>lim){cs=1; scrollY=colH-CENTER_Y-lim/2} // phones: text keeps one size; the newest message stays whole and the older one leaves at the top
  this.col.style.transform='translateY('+(-scrollY).toFixed(2)+'px) scale('+cs.toFixed(4)+')';
  // the camera: one curve over the whole chat, plus the guide's slow sway
  var pe=easeInOut(clamp01(t/this.dur)), zoom=1+.12*pe;
  var rotY=lerp(11,3.5,pe)+Math.sin(t*.5)*.6, rotX=lerp(6.5,2.4,pe);
  var panX=lerp(-22,16,pe)+Math.sin(t*.4)*5, panY=lerp(10,-16,pe);
  this.cam.style.transform='translate('+panX.toFixed(2)+'px,'+panY.toFixed(2)+'px) scale('+zoom.toFixed(4)+')';
  this.rig.style.transform='rotateY('+rotY.toFixed(2)+'deg) rotateX('+rotX.toFixed(2)+'deg)';
  if(ov===undefined) ov=1-Math.min(clamp01(t/.5),clamp01((this.dur-t)/.7)); // the guide's fade at each end
  this.ov.style.opacity=ov.toFixed(3);
};

/* ---------- the carousel ---------- */
var car=sec.querySelector('.fx__car'), head=sec.querySelector('.fx__t'),
    bar=sec.querySelector('.fx__bar'), cap=sec.querySelector('.fx__cap'), prog=sec.querySelector('.fx__prog');
var N=SLIDES.length, scenes=[], slides=[], cur=0, P=0, vel=0, tween=null, G={}, K=0, Kt=0;
var state='rest', stateT=0, visible=false, last=0, paused=false, drag=null;
var PLAY='<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1.5v11l9.5-5.5z"/></svg>', PAUSE='<svg viewBox="0 0 14 14" aria-hidden="true"><rect x="2.5" y="1.5" width="3.2" height="11" rx="1"/><rect x="8.3" y="1.5" width="3.2" height="11" rx="1"/></svg>';
function clock(t){t=Math.max(0,Math.floor(t)); return Math.floor(t/60)+':'+String(t%60).padStart(2,'0')}

/* ---------- seek bar: one segment per message, as the guide's player ---------- */
function seekBar(sc,title){
  var el=document.createElement('div'); el.className='sk';
  var segs='', starts=sc.sched.map(function(x,i){return i?x.ts:0});
  starts.forEach(function(a,i){var b=i+1<starts.length?starts[i+1]:sc.dur; segs+='<i style="flex:'+(b-a).toFixed(2)+' 0 0"><b></b></i>'});
  el.innerHTML='<button class="sk__pp" type="button" aria-label="'+LBL.pause+'">'+PAUSE+'</button><div class="sk__tr" role="slider" tabindex="0" aria-label="'+LBL.seek+': '+title+'" aria-valuemin="0" aria-valuemax="'+Math.round(sc.dur)+'">'+segs+'</div><span class="sk__tm">0:00 <span>/ '+clock(sc.dur)+'</span></span>';
  sc.sk={el:el,pp:el.firstChild,tr:el.children[1],fills:[].slice.call(el.querySelectorAll('.sk__tr b')),tm:el.lastChild,starts:starts};
  return el;
}
function skShow(sc,t){
  var k=sc.sk; if(!k) return;
  k.fills.forEach(function(f,i){var a=k.starts[i], b=i+1<k.starts.length?k.starts[i+1]:sc.dur; f.style.transform='scaleX('+clamp01((t-a)/(b-a)).toFixed(4)+')'});
  k.tm.firstChild.nodeValue=clock(t)+' ';
  k.tr.setAttribute('aria-valuenow',Math.round(t)); k.tr.setAttribute('aria-valuetext',clock(t)+' of '+clock(sc.dur));
}
function setPaused(v){paused=v; var k=scenes[cur].sk; k.pp.innerHTML=v?PLAY:PAUSE; k.pp.setAttribute('aria-label',v?LBL.play:LBL.pause)}
function seek(t){ // jump the chat in focus to t; it plays on from there (or stays paused)
  var sc=scenes[cur]; sc.leave=null;
  sc.t=Math.max(0,Math.min(sc.dur-.05,t));
  if(state!=='play') setState('play');
  sc.render(sc.t); skShow(sc,sc.t); bars(clamp01(sc.t/sc.dur));
}
function seekAt(sc,x){var r=sc.sk.tr.getBoundingClientRect(); return clamp01((x-r.left)/r.width)*sc.dur}

/* The move, as one continuous gesture (squash-stretch, anticipation and follow-through skills):
   a smootherstep travel, plus a small pull back at the start and a small pass beyond the mark at the end, each a sin^4 pulse.
   Every piece has zero speed and zero acceleration at its edges, so the sum never jerks: no stops between phases,
   only two smooth reversals (the wind-up and the settle). Pull back 2.9%, overshoot 2.7%, peak speed 2.5x the average. */
function smoother(s){return s<=0?0:s>=1?1:s*s*s*(s*(6*s-15)+10)}
function pulse(u,a,b){return u<=a||u>=b?0:Math.pow(Math.sin(Math.PI*(u-a)/(b-a)),4)}
function travel(u){return u<=0?0:u>=1?1:smoother((u-.1)/.76)-.04*pulse(u,0,.4)+.03*pulse(u,.6,1)}
/* the stretch follows the same gesture: one smooth stretch along the travel, then a light squash as it settles */
function stretchAt(u){return .018*Math.pow(Math.sin(Math.PI*Math.max(0,Math.min(1,(u-.1)/.76))),2)-.008*pulse(u,.8,1)}
function wrapD(d){d=((d%N)+N)%N; return d>N/2?d-N:d}

function geometry(){
  var vw=car.clientWidth, phone=vw<760, pad=parseFloat(getComputedStyle(head).paddingLeft);
  var ratio=phone?.66:16/9, rest=phone?.66:4/3; // phones: a tall frame, so long replies keep a readable size
  var room=innerHeight-head.offsetHeight-bar.offsetHeight-prog.parentNode.offsetHeight-parseFloat(getComputedStyle(prog.parentNode).marginTop)-parseFloat(getComputedStyle(head).marginBottom)-24-2*40;
  var H=Math.max(260,Math.min(room,(phone?vw-2*pad:Math.min(1040,vw*.62))/ratio)), h=H*(phone?.88:.74);
  G={vw:vw,phone:phone,H:H,A:H*ratio,h:h,w:h*rest,gap:24};
  car.style.height=H+'px';
}
function place(){
  var k=SQUASH?K:0, sx=1+k, sy=1/(1+k); // stretch along the travel, area kept
  slides.forEach(function(s,i){
    // focus follows a cosine of the distance, smooth through the centre and at each neighbour.
    // Places use the matching sum, so two neighbours' half widths always add up and slides never overlap or part.
    var d=wrapD(i-P), cd=Math.max(-1,Math.min(1,d)), a=(1+Math.cos(Math.PI*cd))/2;
    var w=G.w+(G.A-G.w)*a, h=G.h+(G.H-G.h)*a;
    var F=(d<0?-1:1)*(1-a)/2, X=d*(G.w+G.gap)+F*(G.A-G.w), left=G.vw/2+X-w/2;
    var off=left>G.vw+40||left+w<-40;
    s.style.visibility=off?'hidden':'visible';
    if(off) return;
    s.style.width=w.toFixed(2)+'px'; s.style.height=h.toFixed(2)+'px';
    s.style.transform='translate3d('+left.toFixed(2)+'px,'+((G.H-h)/2).toFixed(2)+'px,0) scale('+sx.toFixed(4)+','+sy.toFixed(4)+')';
    var f=G.phone?w/860:Math.max(w/1920,h/1080);
    scenes[i].el.style.transform='translate(-50%,-50%) scale('+f.toFixed(5)+')';
    if(G.phone) scenes[i].maxH=Math.min(1500,G.H/(G.A/860)-140); // the column never grows past what the phone frame shows
    scenes[i].el.style.opacity=(.5+.5*a).toFixed(3);
  });
}

function caption(){
  var c=SLIDES[cur]; cap.classList.add('is-swap');
  setTimeout(function(){cap.querySelector('.fx__ct').textContent=c.title; cap.classList.remove('is-swap')},RM?0:300);
}
function bars(fill){[].forEach.call(prog.children,function(p,i){p.firstChild.style.transform='scaleX('+(i<cur?1:i===cur?fill:0)+')'})}

/* the slide in focus moves through:
   travel  : the row moves (no chat yet)
   wait    : a short beat once it lands
   cover   : its poster fades under the panel colour (0.4s); the chat then starts at t=0, under the guide's own fade in
   play    : the guide's timeline runs
   uncover : at the end the poster comes back up (0.4s), holds 1s, then the row moves on */
function setState(s){state=s; stateT=0}
function go(i){
  var sc=scenes[cur];
  var ov=parseFloat(sc.ov.style.opacity)||0;
  // the chat being left keeps the frame it was on (no blink while it moves); any panel cover lifts gently
  if(state==='play'||ov>0) sc.leave={t:0,from:ov,frozen:state==='play'?sc.t:sc.poster};
  cur=((i%N)+N)%N;
  if(paused) setPaused(false);
  slides.forEach(function(s,k){s.classList.toggle('is-on',k===cur); s.setAttribute('aria-current',k===cur?'true':'false')});
  var d=wrapD(cur-P);
  caption(); bars(0);
  if(RM){P=cur; place(); setState('rest'); return}
  // a new move while one is running carries its speed and skips the pull back, so a quick second click never stops dead
  tween=tween?{from:P,to:P+d,t:0,dur:1.1+.3*(Math.abs(d)-1),v0:vel}:{from:P,to:P+d,t:0,dur:1.4+.3*(Math.abs(d)-1)};
  setState('travel');
}

function frame(now){
  var dt=Math.min(.05,(now-(last||now))/1000); last=now;
  var moved=!!tween;
  if(tween){
    tween.t+=dt; var x=clamp01(tween.t/tween.dur), prev=P;
    if(tween.v0===undefined){P=tween.from+(tween.to-tween.from)*travel(x); Kt=stretchAt(x)}
    else{ // a second click mid-move: cubic Hermite from the current speed to rest at the target, no new wind-up
      var x2=x*x, x3=x2*x, m0=tween.v0*tween.dur;
      P=tween.from*(2*x3-3*x2+1)+m0*(x3-2*x2+x)+tween.to*(-2*x3+3*x2);
      Kt=.018*Math.sin(Math.PI*x);
    }
    vel=dt>0?(P-prev)/dt:0;
    if(x>=1){P=((Math.round(tween.to)%N)+N)%N; tween=null; vel=0; Kt=0}
  }
  if(moved||Math.abs(K)>1e-4){
    K+=(Kt-K)*(1-Math.exp(-dt*14)); // the stretch eases toward its target, so a retarget never pops it
    if(!tween&&Math.abs(K)<=1e-4) K=0;
    place();
  }
  scenes.forEach(function(sc){
    if(!sc.leave) return; var L=sc.leave; L.t+=dt;
    var e=clamp01(L.t/.5); e=e*e*(3-2*e);
    sc.render(L.frozen,L.from*(1-e)); if(e>=1) sc.leave=null;
  });
  var sc=scenes[cur];
  if(visible&&!RM){
    stateT+=dt;
    if(state==='rest') setState('cover');
    else if(state==='travel'&&!tween) setState('wait');
    else if(state==='wait'&&stateT>.25&&!sc.leave) setState('cover');
    if(state==='cover'){sc.render(sc.poster,clamp01(stateT/.4)); if(stateT>=.4){sc.t=0; setState('play')}}
    else if(state==='play'){
      if(!paused&&!drag){sc.t+=dt; sc.render(sc.t)} bars(clamp01(sc.t/sc.dur));
      if(sc.t>=sc.dur){sc.render(sc.poster,1); setState('uncover')}
    }
    else if(state==='uncover'){
      sc.render(sc.poster,1-clamp01(stateT/.4));
      if(stateT>=1.4) go(cur+1);
    }
  }
  skShow(sc,state==='play'?sc.t:state==='uncover'?sc.dur:0);
  requestAnimationFrame(frame);
}

function build(){
  SLIDES.forEach(function(c,i){
    var s=document.createElement('div'); s.className='fx__s'; s.tabIndex=0; s.setAttribute('role','button'); s.setAttribute('aria-label',c.title);
    var sc=new Scene(c); s.appendChild(sc.el); s.appendChild(seekBar(sc,c.title));
    var hd=document.createElement('div'); hd.className='hd'; hd.innerHTML='<span class="hd__mk" aria-hidden="true"><svg viewBox="0 0 1080 1080"><use href="#twiga-mark"/></svg></span><span class="hd__t">'+c.name+'</span>'; s.appendChild(hd);
    var k=sc.sk;
    k.el.addEventListener('click',function(e){e.stopPropagation()});
    k.pp.addEventListener('click',function(){if(i===cur) setPaused(!paused)});
    k.tr.addEventListener('pointerdown',function(e){
      if(i!==cur) return; e.preventDefault(); try{k.tr.setPointerCapture(e.pointerId)}catch(_){} drag=e.pointerId; k.el.classList.add('is-drag'); seek(seekAt(sc,e.clientX));
    });
    k.tr.addEventListener('pointermove',function(e){if(drag===e.pointerId) seek(seekAt(sc,e.clientX))});
    function up(e){if(drag===e.pointerId){drag=null; k.el.classList.remove('is-drag')}}
    k.tr.addEventListener('pointerup',up); k.tr.addEventListener('pointercancel',up);
    k.tr.addEventListener('keydown',function(e){
      if(i!==cur) return;
      var step={ArrowLeft:-2,ArrowRight:2,Home:-1e9,End:1e9}[e.key]; if(step===undefined) return;
      e.preventDefault(); e.stopPropagation(); seek((state==='play'?sc.t:0)+step);
    });
    s.addEventListener('click',function(){if(i!==cur) go(i)});
    s.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&i!==cur){e.preventDefault();go(i)}});
    car.appendChild(s); slides.push(s); scenes.push(sc);
    var p=document.createElement('i'); p.appendChild(document.createElement('b')); p.addEventListener('click',function(){if(i!==cur) go(i)}); prog.appendChild(p);
  });
}

build();
slides[0].classList.add('is-on');

var fonts=document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve();
fonts.then(function(){
  scenes.forEach(function(sc){sc.measure(); sc.render(sc.poster,0)});
  geometry(); place(); caption();
  if(G.phone){ // one text size for every chat: the largest at which the tallest message still fits the frame
    var lim=scenes[0].maxH, k=1;
    for(var pass=0;pass<4;pass++){
      var tall=Math.max.apply(null,scenes.map(function(sc){return Math.max.apply(null,sc.heights)+30}));
      if(tall<=lim) break;
      k*=Math.max(.6,lim/tall); sec.style.setProperty('--fxk',k.toFixed(3));
      scenes.forEach(function(sc){sc.measure()});
    }
    scenes.forEach(function(sc){sc.render(sc.poster,0)});
  }
  [].forEach.call(sec.querySelectorAll('.fx__btn--prev'),function(b){b.addEventListener('click',function(){go(cur-1)})});
  [].forEach.call(sec.querySelectorAll('.fx__btn--next'),function(b){b.addEventListener('click',function(){go(cur+1)})});
  addEventListener('resize',function(){geometry(); place()});
  // swipe, for phones where the arrows are hidden
  var sx0=null, sy0=0;
  car.addEventListener('touchstart',function(e){if(e.target.closest('.sk')){sx0=null;return} sx0=e.touches[0].clientX; sy0=e.touches[0].clientY},{passive:true});
  car.addEventListener('touchend',function(e){
    if(sx0===null) return; var dx=e.changedTouches[0].clientX-sx0, dy=e.changedTouches[0].clientY-sy0; sx0=null;
    if(Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)) go(cur+(dx<0?1:-1));
  },{passive:true});
  new IntersectionObserver(function(es){visible=es[0].isIntersecting},{threshold:.5}).observe(car);
  requestAnimationFrame(frame);
});
})();

/* how Twiga helps you teach: the stop. Asked for explicitly, so the section cannot be skipped:
   on wider screens, a scroll by the reader (wheel, trackpad or keys) that crosses the section's top is caught there.
   The page settles onto the section (follow-through: a short ease that passes the mark by a few px and comes back),
   then holds while that gesture's momentum runs out. The next gesture scrolls on as normal. Links and buttons that scroll are never caught. */
(function(){
  var sec=document.querySelector('.fx'); if(!sec) return;
  var html=document.documentElement, wide=matchMedia('(min-width:861px)'), rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
  // arrival: a cue as it nears, the full arrival once a third is in view (once per visit)
  if('IntersectionObserver' in window) new IntersectionObserver(function(es,o){
    var e=es[0]; if(!e.isIntersecting) return;
    sec.classList.add('fx--near');
    if(e.intersectionRatio>=.3){sec.classList.add('fx--in'); o.disconnect()}
  },{threshold:[0,.05,.3]}).observe(sec);
  else sec.classList.add('fx--in');

  var lastInput=-1e9, lastWheel=-1e9, locked=false, lockAt=0, anim=null, prevY=scrollY;
  var KEYS={' ':1,PageDown:1,PageUp:1,ArrowDown:1,ArrowUp:1,Home:1,End:1};
  function now(){return performance.now()}
  function top(){return Math.round(sec.getBoundingClientRect().top+scrollY)}
  function settle(x){var c=.5,c3=c+1;return 1+c3*Math.pow(x-1,3)+c*Math.pow(x-1,2)} // ease out, passes the mark a little, comes back
  addEventListener('wheel',function(e){lastInput=lastWheel=now(); if(locked) e.preventDefault()},{passive:false});
  addEventListener('touchmove',function(e){lastInput=lastWheel=now(); if(locked) e.preventDefault()},{passive:false});
  addEventListener('keydown',function(e){
    if(!KEYS[e.key]||/input|textarea|select/i.test(e.target.tagName)) return;
    lastInput=lastWheel=now(); if(locked) e.preventDefault();
  });
  function release(){locked=false; html.style.scrollSnapType=''; prevY=scrollY}
  function catchAt(from,to){
    locked=true; lockAt=now(); html.style.scrollSnapType='none'; sec.classList.add('fx--near','fx--in');
    var t0=now(), dur=rm?0:Math.min(900,450+Math.abs(from-to)*.4);
    (function step(){
      var x=dur?Math.min(1,(now()-t0)/dur):1;
      scrollTo(0,Math.round(from+(to-from)*settle(x)));
      if(x<1) return requestAnimationFrame(step);
      // hold until this gesture's momentum has run out (no input for 350ms), at most 2.2s
      (function hold(){ if(now()-lastWheel>350||now()-lockAt>2200){scrollTo(0,to); release()} else requestAnimationFrame(hold) })();
    })();
  }
  addEventListener('scroll',function(){
    var y=scrollY; if(locked){return}
    var t=top();
    if(wide.matches&&now()-lastInput<900&&((prevY<t-2&&y>=t-2)||(prevY>t+2&&y<=t+2))){catchAt(y,t); return}
    prevY=y;
  },{passive:true});
})();

/* team marquee: one row drifting left forever; each photo grows as it nears the centre and shrinks on the way out.
   Every change of speed starts from the current speed, so the motion never jumps:
   - start: a small wind-up to the right, then a slow, heavy build to cruise (smooth curves, about 1.7s);
   - hover: the row glides to rest and stays there (it never runs backwards), so a person can be picked;
   - pointer in the right-hand fifth: the row hurries on instead, faster nearer the edge (up to 5x).
   Phones get a still grid instead (see the CSS).
   Squash and stretch: photos stretch along the acceleration (at most 3%, area kept) and settle once speed is steady.
   Positions are measured once (and on resize), never read during a frame. */
function tmTrack(run){
  var ul=run&&run.querySelector('.tm');
  if(!ul) return;
  if(matchMedia('(max-width:760px)').matches||matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  // if the main track fits across the page, hold them still and centred; the marquee only plays when they overflow
  var one=[].slice.call(ul.children).filter(function(li){return !li.hasAttribute('aria-hidden')}),
      wOne=one.reduce(function(w,li){var cs=getComputedStyle(li);return w+li.offsetWidth+parseFloat(cs.marginRight)},0);
  if(wOne<=run.clientWidth){run.classList.add('is-still');return}
  var CRUISE=-44, WIND=14, items=[].slice.call(ul.children).filter(function(li){return !li.classList.contains('tm__more')}), imgs=items.map(function(li){return li.querySelector('.tm__p')});
  var cx=[], half=0, W=0, slot=1, ks=items.map(function(){return 1});
  function measure(){ cx=items.map(function(li){return li.offsetLeft+li.offsetWidth/2}); half=ul.scrollWidth/2; W=run.clientWidth; slot=(cx[1]-cx[0])||1 }
  function sm(u){ u=u<0?0:u>1?1:u; return u*u*u*(u*(u*6-15)+10) } // smootherstep: starts and ends with no jolt
  var x=0, v=0, vPrev=0, s=0, sOut=0, last=0, raf=0, onScreen=false;
  var mode='start', t0=0, v0=0, T=1, boostV=CRUISE;
  function begin(m,now){ mode=m; t0=now; v0=v }
  function frame(now){
    raf=0; if(!onScreen) return;
    if(!half) measure();
    var dt=Math.min(.05,last?(now-last)/1000:0); last=now;
    var e=(now-t0)/1000;
    if(mode==='start'){        // fade out whatever speed it had, push back a little, then build up slowly
      var wind=e<.5?Math.pow(Math.sin(Math.PI*e/.5),2):0;
      v=v0*(1-sm(e/.5))+WIND*wind+CRUISE*sm((e-.15)/1.55);
      if(e>=1.7){ mode='run'; v=CRUISE }
    } else if(mode==='run') v=CRUISE;
    else if(mode==='stop'){    // glide to rest: speed eases away to nothing, always forwards
      v=v0*(1-sm(e/T)); if(e>=T){ v=0; mode='held' }
    } else if(mode==='boost') v+=(boostV-v)*(1-Math.exp(-dt*3));
    else v=0;
    x+=v*dt; if(half){ while(x<=-half) x+=half; while(x>0) x-=half }
    var a=dt?(v-vPrev)/dt:0; vPrev=v;
    s+=(Math.min(.03,Math.abs(a)/1800)-s)*(1-Math.exp(-dt*12));
    ul.style.transform='translate3d('+x.toFixed(2)+'px,0,0)';
    if(Math.abs(s-sOut)>.0005||(s<.0005&&sOut)){ sOut=s<.0005?0:s; ul.style.setProperty('--tm-sx',(1+sOut).toFixed(4)); ul.style.setProperty('--tm-sy',(1/(1+sOut)).toFixed(4)) }
    var mid=W/2-x, R=slot*1.5;
    for(var i=0;i<items.length;i++){
      var d=Math.abs(cx[i]-mid), k=d<R?1+.3*(1+Math.cos(Math.PI*d/R))/2:1;
      if(Math.abs(k-ks[i])>.002||(k===1&&ks[i]!==1)){ ks[i]=k; items[i].style.setProperty('--k',k.toFixed(3)) }
    }
    raf=requestAnimationFrame(frame);
  }
  function go(){ if(!raf){ last=0; raf=requestAnimationFrame(frame) } }
  addEventListener('resize',function(){ half=0 });
  new IntersectionObserver(function(es){
    onScreen=es[0].isIntersecting;
    if(onScreen){ if(mode!=='held'&&mode!=='stop'){ v=0; begin('start',performance.now()) } go() }
  },{threshold:.2}).observe(run);
  function hold(){ if(mode!=='held'&&mode!=='stop'){ begin('stop',performance.now()); T=.9+Math.abs(v)/300 } }
  function release(){ if(mode!=='start'&&mode!=='run') begin('start',performance.now()) }
  function aim(ev){
    var r=run.getBoundingClientRect(), f=(ev.clientX-r.left)/r.width, fast=f>.8;
    run.classList.toggle('is-boost',fast); // the speed zone: no hover effects on the people passing under the pointer
    if(fast){ boostV=CRUISE*(1+4*Math.min(1,(f-.8)/.17)); if(mode!=='boost') begin('boost',performance.now()) } else hold();
  }
  run.addEventListener('pointerenter',aim); run.addEventListener('pointermove',aim);
  run.addEventListener('pointerleave',function(){ run.classList.remove('is-boost'); release() });
  run.addEventListener('focusin',hold);
  run.addEventListener('focusout',function(ev){ if(!run.contains(ev.relatedTarget)) release() });
}
/* two tracks: the main team, and everyone. "Show more" swaps to everyone (which plays as a marquee), "Show less" swaps back.
   Each track sets itself up the first time it is shown, so it can measure whether it fits. */
(function(){
  var main=document.querySelector('.tm-run--main'),all=document.querySelector('.tm-run--all'),b=document.querySelector('.tm-x__b');
  if(!main) return; tmTrack(main);
  if(!all||!b) return; var ready=false;
  b.addEventListener('click',function(){
    var open=b.getAttribute('aria-expanded')!=='true';
    main.hidden=open; all.hidden=!open; b.setAttribute('aria-expanded',String(open));
    b.querySelector('.tm-x__l').textContent=open?b.dataset.less:b.dataset.more;
    b.querySelector('.tm-x__c').textContent=open?'':b.dataset.count;
    if(open&&!ready){ready=true;tmTrack(all)}
  });
})();

/* support form: no server; sending opens the visitor's email app, addressed to the team, with their message and email filled in */
(function(){
  var f=document.querySelector('.sup__f'); if(!f) return;
  f.addEventListener('submit',function(e){
    e.preventDefault(); if(!f.reportValidity()) return;
    var from=f.email.value.trim(), msg=f.message.value.trim(), k=Array.prototype.map.call(f.querySelectorAll('input[name=kind]:checked'),function(i){return i.value}).join(', ');
    location.href='mailto:'+f.dataset.to+'?subject='+encodeURIComponent(f.dataset.subject+(k?': '+k:''))+'&body='+encodeURIComponent(msg+'\n\n'+from);
  });
})();

/* ---------- conditions section, from prototype v2 (proto/conditions_v2.py): right-side footer, the bubblegum tracker (springs, drag, click, keys) and resistive wheel scroll ---------- */

(function(){ // bubblegum indicator + resistive scroll (desktop)
 if(!matchMedia('(min-width:861px)').matches)return;
 const ind=document.getElementById('cn-ind'),cl=document.getElementById('cn-cl'),sec=document.getElementById('ch02'),stage=document.getElementById('cn-stage');
 if(!ind||!cl)return;
 const marks=[...ind.querySelectorAll('i')],sts=[...document.querySelectorAll('.cn__st')];
 const RM=matchMedia('(prefers-reduced-motion:reduce)').matches||document.documentElement.classList.contains('rm');
 const B=28,BH=6;                                   // the drop at rest: 28 x 6
 const blob=document.createElement('b');blob.className='ib';ind.appendChild(blob);
 const active=()=>marks.findIndex(m=>m.classList.contains('on'));   // 0-based, -1 on the map
 const cx=i=>{const m=marks[i],r=ind.getBoundingClientRect(),q=m.getBoundingClientRect();return q.left-r.left+q.width/2};
 // continuous position along the steps, the same lines the site's script uses (1..5)
 const pos=()=>{const start=cl.getBoundingClientRect().top+scrollY+parseFloat(getComputedStyle(sec).getPropertyValue('--lift')||0),step=sts[0].offsetHeight;return (scrollY-(start+innerHeight*.06))/step+1};
 let dropping=null,last=-2,changed=0,py=scrollY,sd=1;
 const set=(left,w,h,o)=>{blob.style.width=w+'px';blob.style.height=h+'px';blob.style.transform=`translate(${left}px,${-h/2}px)`;blob.style.opacity=o};
 const rest=k=>{if(k<0){set(cx(0)-B/2,B,BH,0);return}set(cx(k)-B/2,B,BH,1)};
 // full navigation on the tracker: drag the drop to any condition, click a mark, or use the arrow keys
 let drag=null;
 const goTo=i=>{const start=cl.getBoundingClientRect().top+scrollY+parseFloat(getComputedStyle(sec).getPropertyValue('--lift')||0),st=sts[0].offsetHeight;
  scrollTo({top:start+innerHeight*.06+(i-1)*st+st*.42,behavior:RM?'auto':'smooth'})};          // lands mid-step, where the drop rests
 const near=x=>{let b=0,bd=1e9;marks.forEach((m,i)=>{const d=Math.abs(cx(i)-x);if(d<bd){bd=d;b=i}});return b};
 const lx=e=>e.clientX-ind.getBoundingClientRect().left;
 ind.setAttribute('role','slider');ind.tabIndex=0;ind.setAttribute('aria-label','Conditions');ind.setAttribute('aria-valuemin',1);ind.setAttribute('aria-valuemax',marks.length);
 ind.addEventListener('pointerdown',e=>{e.preventDefault();ind.setPointerCapture(e.pointerId);drag={x:lx(e),x0:lx(e),dir:0};ind.classList.add('drag')});
 ind.addEventListener('pointermove',e=>{if(!drag)return;const x=lx(e);drag.dir=Math.sign(x-drag.x)||drag.dir;drag.x=x});
 const end=e=>{if(!drag)return;const i=near(drag.x);drag=null;ind.classList.remove('drag');goTo(i+1)};
 ind.addEventListener('pointerup',end);ind.addEventListener('pointercancel',end);
 ind.addEventListener('keydown',e=>{const k=Math.max(0,active());if(e.key==='ArrowRight'||e.key==='ArrowDown'){e.preventDefault();goTo(Math.min(marks.length,k+2))}else if(e.key==='ArrowLeft'||e.key==='ArrowUp'){e.preventDefault();goTo(Math.max(1,k))}});
 // spring physics: each edge of the drop chases its target on its own spring. The edge leading the move is stiff and
 // quick, the trailing edge softer, so it lags (the gum stretches), then overshoots (the squash) and settles (the bounce).
 // Height always follows width so the drop keeps its volume: long means thin, short means fat.
 const S={L:{x:0,v:0},R:{x:0,v:0}};let init=false,lead=1;
 const FAST={k:520,c:24},SOFT={k:210,c:11};
 const step=(s,t,p,dt)=>{const a=-p.k*(s.x-t)-p.c*s.v;s.v+=a*dt;s.x+=s.v*dt};
 let prevT=performance.now();
 const frame=()=>{
  const now=performance.now(),dt=Math.min(.032,(now-prevT)/1000);prevT=now;
  const k=active();
  if(k!==last){if(last>=0&&k>=0)lead=Math.sign(k-last);last=k;changed=now}
  if(k<0){blob.style.opacity=0;init=false;return}
  const c=cx(k);let tL=c-B/2,tR=c+B/2;
  if(!RM){
   if(scrollY!==py){sd=Math.sign(scrollY-py);py=scrollY}
   const u=pos()-(k+1),d=sd>0&&u>.5?(u-.5)/.5:sd<0&&u<.35?-(.35-u)/.35:0,n=k+Math.sign(d);
   if(d&&n>=0&&n<marks.length){const m=Math.min(1,Math.abs(d)),e=m*m*(3-2*m),reach=e*Math.abs(cx(n)-c)*.7;
    if(d>0){tR+=reach;lead=1}else{tL-=reach;lead=-1}}
  }
  if(drag){const c2=Math.max(cx(0),Math.min(cx(marks.length-1),drag.x));tL=c2-B/2;tR=c2+B/2;if(drag.dir)lead=drag.dir}   // the drop follows the pointer
  ind.setAttribute('aria-valuenow',k+1);
  if(!init||RM){S.L.x=tL;S.R.x=tR;S.L.v=S.R.v=0;init=true}
  else{const sub=4;for(let i=0;i<sub;i++){step(S.L,tL,lead<0?FAST:SOFT,dt/sub);step(S.R,tR,lead>0?FAST:SOFT,dt/sub)}}
  const w=Math.max(10,S.R.x-S.L.x),h=Math.max(2.5,Math.min(BH*1.6,BH*Math.sqrt(B/w)));
  blob.style.opacity=1;blob.style.width=w+'px';blob.style.height=h+'px';blob.style.transform=`translate(${S.L.x}px,${-h/2}px)`;
 };
 const tick=()=>{frame();requestAnimationFrame(tick)};requestAnimationFrame(tick);

 // resistive scroll: right after a step changes, wheel scrolling inside the pinned section is damped, easing back to normal
 // over 0.7s, so a fast flick lands on the next condition instead of skipping it
 addEventListener('wheel',e=>{
  if(e.ctrlKey)return;
  const t=stage.getBoundingClientRect().top;if(Math.abs(t)>2)return;          // only while the section is pinned
  const since=performance.now()-changed;if(since>700)return;
  const f=Math.max(.15,Math.min(1,since/700))**1.5;
  e.preventDefault();
  const dy=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?innerHeight:1);
  scrollBy(0,dy*f);
 },{passive:false});
})();

(function(){ // right-side footer below the sentences' level
 if(!matchMedia('(min-width:861px)').matches)return;
 const figs=[...document.querySelectorAll('#cn-stage > figure.ch')];
 figs.forEach(f=>{const ft=document.createElement('div');ft.className='ch__ft';f.querySelectorAll(':scope > .ch__c, :scope > .ch__tw').forEach(e=>ft.appendChild(e));f.appendChild(ft)});
 const place=()=>{
  const pts=[...document.querySelectorAll('.cn__pt')];if(!pts.length)return;
  const r=document.getElementById('cn-stage').getBoundingClientRect();
  const bottom=Math.max(...pts.map(p=>p.getBoundingClientRect().bottom))-r.top;   // the stage is pinned, so this holds while it is
  const fy=Math.ceil((bottom+24)/8)*8;
  figs.forEach(f=>{const t=f.offsetTop;f.style.setProperty('--fy',(fy-t)+'px')});
 };
 const run=()=>{const st=document.getElementById('cn-stage'),top=st.getBoundingClientRect().top;if(Math.abs(top)<2)place()};
 addEventListener('scroll',run,{passive:true});addEventListener('resize',()=>requestAnimationFrame(run));run();
})();


/* ---------- chapter rail: the power passes between dots. No separate drop: the dot that holds the power IS the indicator,
   a gold pill. Scrolling toward the next chapter stretches it toward that dot (which leans in, anticipating); past halfway
   the power jumps, the new dot springs up into the pill with a small overshoot, the old one springs back to a circle.
   Every dot runs its own springs, so nothing can fall out of step. Drag moves the power with the pointer. ---------- */
(function(){
 const rail=document.querySelector('.rail');if(!rail)return;
 const as=[...rail.querySelectorAll(':scope > a')],dots=as.map(a=>a.firstElementChild);if(!dots.length)return;
 const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
 const D=5,PL=16,PW=6;                                   // a dot at rest; the pill
 const st=dots.map(()=>({L:{x:D,v:0},W:{x:D,v:0},O:{x:0,v:0},G:{x:0,v:0}}));
 const GAIN={k:420,c:17},LOSE={k:260,c:15},COL={k:120,c:20};
 const sp=(s,t,p,dt)=>{s.v+=(-p.k*(s.x-t)-p.c*s.v)*dt;s.x+=s.v*dt};
 const cy=i=>{const a=as[i];return a.offsetTop+a.offsetHeight/2};
 const starts=()=>as.map((_,i)=>{const e=document.querySelector(`[data-ch="${i+1}"]`);return e?e.getBoundingClientRect().top+scrollY:Infinity});
 let P=0,sP=null,drag=null,py=scrollY,sd=1,prev=performance.now(),init=false;
 const target=()=>{                                       // the power's continuous position along the rail (0..4)
  if(drag){const y=drag.y;let i=0;while(i<as.length-1&&y>cy(i+1))i++;if(i>=as.length-1)return as.length-1;const f=(y-cy(i))/(cy(i+1)-cy(i));return i+Math.max(0,Math.min(1,f))}
  const k=Math.max(0,as.findIndex(a=>a.classList.contains('on')));
  if(scrollY!==py){sd=Math.sign(scrollY-py);py=scrollY}
  const s=starts(),mid=scrollY+innerHeight/2,a=s[k],b=s[k+1],f=b<Infinity?(mid-a)/(b-a):0;
  if(sd>0&&f>.55&&k<as.length-1)return k+Math.min(.49,(f-.55)/.45*.49);   // leaning forward, short of the hand-over
  if(sd<0&&f<.3&&k>0)return k-Math.min(.49,(.3-f)/.3*.49);
  return k;
 };
 const frame=()=>{
  const now=performance.now(),dt=Math.min(.032,(now-prev)/1000);prev=now;
  const t=target();sP=sP===null||RM?t:sP+(t-sP)*(1-Math.exp(-dt*(drag?28:12)));P=sP;
  const own=Math.round(P),lean=P-own,n=own+Math.sign(lean),e=Math.min(1,Math.abs(lean)/.49),ee=e*e*(3-2*e);
  dots.forEach((d,i)=>{
   const gap=i===own&&n!==own&&n>=0&&n<as.length?Math.abs(cy(n)-cy(own)):0;
   let L=D,W=D,O=0,G=0,p=LOSE;
   if(i===own){p=GAIN;G=1;W=PW;L=PL+ee*gap*.75;O=Math.sign(lean)*ee*gap*.375;W=Math.max(4,PW*Math.sqrt(PL/L))}   // stretches toward the next dot, thinning
   else if(i===n){L=D+ee*5;W=D-ee;G=ee*.45;O=-Math.sign(lean)*ee*2}                                                // the next dot leans in
   const s=st[i];
   if(!init||RM){s.L.x=L;s.W.x=W;s.O.x=O;s.G.x=G;s.L.v=s.W.v=s.O.v=s.G.v=0}
   else for(let j=0;j<4;j++){sp(s.L,L,p,dt/4);sp(s.W,W,p,dt/4);sp(s.O,O,p,dt/4);sp(s.G,G,COL,dt/4)}
   const g=Math.max(0,Math.min(1,s.G.x));
   d.style.width=Math.max(2,s.W.x).toFixed(2)+'px';d.style.height=Math.max(2,s.L.x).toFixed(2)+'px';
   d.style.transform=`translate3d(0,${s.O.x.toFixed(2)}px,0)`;
   d.style.background=`color-mix(in srgb,var(--acacia) ${(g*100).toFixed(1)}%,currentColor)`;
   d.style.opacity=(.35+g*.65).toFixed(3);
   // the water-drop head: as the pill leans, its leading end swells into a round head, then shrinks back as it lands
   const q=i===own&&!RM?ee:0;   // a teardrop, not a knob: the leading end swells and rounds, the trailing end tapers
   const lead=(50-q*22).toFixed(1)+'%',tail=(50+q*22).toFixed(1)+'%';
   d.style.borderRadius=lean>0?`50% 50% 50% 50% / ${tail} ${tail} ${lead} ${lead}`:lean<0?`50% 50% 50% 50% / ${lead} ${lead} ${tail} ${tail}`:'999px';
   if(q)d.style.width=(Math.max(2,s.W.x)+q*2).toFixed(2)+'px';
  });
  init=true;requestAnimationFrame(frame);
 };requestAnimationFrame(frame);
 // drag: a press that moves more than 4px becomes a drag; the power follows the pointer; release scrolls to that chapter
 let press=null;const ly=e=>e.clientY-rail.getBoundingClientRect().top;
 rail.addEventListener('pointerdown',e=>{if(e.button)return;press={y:ly(e),id:e.pointerId}});
 rail.addEventListener('pointermove',e=>{if(!press)return;const y=ly(e);if(!drag&&Math.abs(y-press.y)>4){drag={y};rail.setPointerCapture(press.id);rail.classList.add('drag')}if(drag)drag.y=y});
 const end=()=>{if(drag){const i=Math.round(target());drag=null;rail.classList.remove('drag');const t=document.querySelector(as[i].getAttribute('href'));if(t)t.scrollIntoView({behavior:RM?'auto':'smooth'});
   rail.addEventListener('click',ev=>{ev.preventDefault();ev.stopPropagation()},{capture:true,once:true})}press=null};
 rail.addEventListener('pointerup',end);rail.addEventListener('pointercancel',end);
})();

/* partner choices (several allowed): squash and stretch the icon when it is ticked (pop) and unticked (drop) */
(function(){
  var f=document.querySelector('.sup__f'); if(!f) return;
  // several choices allowed; at least one is needed before sending
  var ks=f.querySelectorAll('input[name=kind]'),need=f.closest('[lang]')&&document.documentElement.lang==='sw'?'Chagua angalau njia moja.':'Choose at least one.';
  var check=function(){var any=f.querySelector('input[name=kind]:checked');ks[0].setCustomValidity(any?'':need)};check();
  var play=function(el,c){el.classList.remove('pop','drop');void el.offsetWidth;el.classList.add(c)};
  f.addEventListener('change',function(e){
    if(e.target.name!=='kind')return;
    play(e.target.closest('.sup__o').querySelector('.sup__ic'),e.target.checked?'pop':'drop');check();
  });
  f.addEventListener('animationend',function(e){e.target.classList.remove('pop','drop')});
})();

/* "Bring Twiga to your school" in the footer fills the support form for a school: ticks School partner, starts the
   message with the details the team needs, scrolls to the form and puts the cursor in the email field, ready to send */
(function(){
  var f=document.querySelector('.sup__f'); if(!f) return;
  document.querySelectorAll('a[data-fill=school]').forEach(function(a){
    a.addEventListener('click',function(e){
      e.preventDefault();
      var box=f.querySelectorAll('input[name=kind]')[2];
      if(box&&!box.checked){box.checked=true;box.dispatchEvent(new Event('change',{bubbles:true}))}
      if(!f.message.value.trim())f.message.value=f.dataset.school;
      f.querySelectorAll('[data-reveal]').forEach(function(el){el.style.opacity=1});
      f.closest('section').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'});
      setTimeout(function(){f.email.focus({preventScroll:true})},700);
    });
  });
})();
