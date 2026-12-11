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
