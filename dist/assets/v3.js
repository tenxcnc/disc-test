(function(){
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 흐르는 큰 배너 : 옆으로 밀려 넘어간다. 점, 이전·다음, 멈춤, 손가락으로 밀기.
  var track=document.getElementById('track');
  if(track){
    var slides=[].slice.call(track.children),box=document.getElementById('dots'),cur=0,timer=null,paused=reduce;
    var btns=slides.map(function(s,i){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label',(i+1)+'번째 안내 보기');b.addEventListener('click',function(){go(i);restart()});box.appendChild(b);return b});
    function ctl(t,fn,label){var b=document.createElement('button');b.type='button';b.className='ctl';b.textContent=t;if(label)b.setAttribute('aria-label',label);b.addEventListener('click',fn);box.appendChild(b);return b}
    var num=document.createElement('span');num.className='num';
    ctl('‹',function(){go(cur-1);restart()},'이전 안내');box.appendChild(num);ctl('›',function(){go(cur+1);restart()},'다음 안내');
    var pb=ctl('',function(){paused=!paused;label();restart()});
    function label(){pb.textContent=paused?'재생':'멈춤'}
    function go(i){cur=(i+slides.length)%slides.length;track.style.transform='translateX('+(-100*cur)+'%)';
      slides.forEach(function(s,k){s.setAttribute('aria-hidden',k!==cur);[].forEach.call(s.querySelectorAll('a,button'),function(a){a.tabIndex=k===cur?0:-1})});
      btns.forEach(function(b,k){b.setAttribute('aria-current',k===cur)});num.textContent=(cur+1)+' / '+slides.length}
    function restart(){clearInterval(timer);if(!paused)timer=setInterval(function(){go(cur+1)},5000)}
    var x0=null;track.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
    track.addEventListener('touchend',function(e){if(x0===null)return;var d=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(d)>40){go(cur+(d<0?1:-1));restart()}});
    track.parentNode.addEventListener('mouseenter',function(){clearInterval(timer)});track.parentNode.addEventListener('mouseleave',restart);
    go(0);label();restart();
  }

  // 홈 첫 화면 : 큰 사진이 천천히 바뀐다. 점, 이전·다음, 멈춤, 손가락으로 밀기
  var xs=document.getElementById('xs');
  if(xs){
    var ss=[].slice.call(xs.children),xc=document.getElementById('xctl'),xk=0,xt=null,xp=reduce;
    var xd=ss.map(function(s,i){var b=document.createElement('button');b.type='button';b.className='dot';b.setAttribute('aria-label',(i+1)+'번째 화면');b.addEventListener('click',function(){xshow(i);xrs()});xc.appendChild(b);return b});
    var xn=document.createElement('span');xn.className='num';xc.appendChild(xn);
    function xmk(t,l,f,cl){var b=document.createElement('button');b.type='button';b.className=cl;b.textContent=t;b.setAttribute('aria-label',l);b.addEventListener('click',f);xc.appendChild(b);return b}
    xmk('‹','이전 화면',function(){xshow(xk-1);xrs()},'arr');xmk('›','다음 화면',function(){xshow(xk+1);xrs()},'arr');
    var xpp=xmk('','자동 넘김 켜고 끄기',function(){xp=!xp;xpl();xrs()},'pp');
    function xpl(){xpp.textContent=xp?'재생':'멈춤'}
    function xshow(i){xk=(i+ss.length)%ss.length;ss.forEach(function(s,j){s.classList.toggle('on',j===xk);s.setAttribute('aria-hidden',j!==xk)});xd.forEach(function(b,j){b.setAttribute('aria-current',j===xk)});xn.textContent='0'+(xk+1)+' / 0'+ss.length}
    function xrs(){clearInterval(xt);if(!xp)xt=setInterval(function(){xshow(xk+1)},6000)}
    var xx=null;xs.addEventListener('touchstart',function(e){xx=e.touches[0].clientX},{passive:true});
    xs.addEventListener('touchend',function(e){if(xx===null)return;var d=e.changedTouches[0].clientX-xx;xx=null;if(Math.abs(d)>40){xshow(xk+(d<0?1:-1));xrs()}});
    xshow(0);xpl();xrs();
  }
  // 하는 일 타일 : 고른 타일에 맞춰 뒤 사진이 바뀐다
  var xti=document.getElementById('xtiles');
  if(xti){
    var xbg=[].slice.call(document.querySelectorAll('.x-bg i')),xts=[].slice.call(xti.children);
    function xact(i){xts.forEach(function(a,j){a.classList.toggle('on',j===i)});xbg.forEach(function(b,j){b.classList.toggle('on',j===i)})}
    xts.forEach(function(a,i){a.addEventListener('mouseenter',function(){xact(i)});a.addEventListener('focus',function(){xact(i)})});
  }

  // 소개서 미리보기 : 표지를 누르면 네 쪽을 넘겨 본다
  var vw=document.getElementById('viewer');
  if(vw&&vw.showModal){
    var vImg=document.getElementById('vwImg'),vNum=document.getElementById('vwNum'),vTit=document.getElementById('vwTitle'),pages=[],pi=0,vt='';
    function show(i){pi=(i+pages.length)%pages.length;vImg.src=pages[pi];vImg.alt=vt+' 소개서 '+(pi+1)+'번째 쪽';vNum.textContent=(pi+1)+' / '+pages.length}
    [].forEach.call(document.querySelectorAll('.pf-btn'),function(b){b.addEventListener('click',function(){pages=b.dataset.pages.split(',');vt=b.dataset.title;vTit.textContent=vt;show(0);vw.showModal()})});
    document.getElementById('vwPrev').addEventListener('click',function(){show(pi-1)});
    document.getElementById('vwNext').addEventListener('click',function(){show(pi+1)});
    document.getElementById('vwClose').addEventListener('click',function(){vw.close()});
    vw.addEventListener('click',function(e){if(e.target===vw)vw.close()});
    vw.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')show(pi-1);if(e.key==='ArrowRight')show(pi+1)});
    var vx=null;vImg.addEventListener('touchstart',function(e){vx=e.touches[0].clientX},{passive:true});
    vImg.addEventListener('touchend',function(e){if(vx===null)return;var d=e.changedTouches[0].clientX-vx;vx=null;if(Math.abs(d)>40)show(pi+(d<0?1:-1))});
  }

  // 탭 : 고른 구역만 보여 준다
  var tabs=document.getElementById('tabs');
  if(tabs){
    var tb=[].slice.call(tabs.querySelectorAll('button'));
    function pick(t){tb.forEach(function(b){var on=b.dataset.t===t;b.setAttribute('aria-selected',on);var sec=document.getElementById(b.dataset.t);if(sec)sec.hidden=!on})}
    tb.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.t)})});
    var h=location.hash.slice(1);pick(tb.some(function(b){return b.dataset.t===h})?h:tb[0].dataset.t);
  }

  // 휴대폰 메뉴
  var mb=document.getElementById('menuBtn'),nav=document.getElementById('nav');
  if(mb&&nav){
    mb.addEventListener('click',function(){var o=nav.classList.toggle('open');mb.setAttribute('aria-expanded',o);mb.textContent=o?'닫기':'메뉴'});
    nav.addEventListener('click',function(e){if(e.target.tagName==='A'){nav.classList.remove('open');mb.setAttribute('aria-expanded',false);mb.textContent='메뉴'}});
  }

  // 주소 복사
  [].forEach.call(document.querySelectorAll('.copy'),function(b){var t=b.textContent;b.addEventListener('click',function(){
    var el=document.getElementById(b.dataset.copy);
    function sel(){var r=document.createRange();r.selectNodeContents(el);var s=getSelection();s.removeAllRanges();s.addRange(r)}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(el.textContent).then(function(){b.textContent='복사했습니다';setTimeout(function(){b.textContent=t},1600)},sel)}else sel();
  })});

  // 휴대폰 하단 문의 바 : 문의 영역에서는 숨긴다
  var mbar=document.getElementById('mbar'),ask=document.getElementById('ask');
  if(mbar&&ask&&'IntersectionObserver' in window){new IntersectionObserver(function(es){mbar.classList.toggle('off',es[0].isIntersecting)},{rootMargin:'0px 0px -20% 0px'}).observe(ask)}
})();
