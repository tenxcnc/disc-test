/* 회원 · 관리자 · 결제 공통 스크립트 (Supabase + 토스페이먼츠) */
(function(){
  var C=window.TENX_CONFIG||{},ready=!!(C.supabaseUrl&&C.supabaseAnonKey&&window.supabase);
  var db=ready?window.supabase.createClient(C.supabaseUrl,C.supabaseAnonKey):null;
  var $=function(id){return document.getElementById(id)};
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function won(n){return Number(n||0).toLocaleString('ko-KR')+'원'}
  function day(s){return s?new Date(s).toLocaleDateString('ko-KR'):''}
  function msg(t,ok){var m=$('msg');if(!m)return;m.textContent=t;m.hidden=!t;m.className='m-msg'+(ok?' ok':'')}
  function busy(b,on,t){if(!b)return;if(on){b.dataset.t=b.textContent;b.textContent=t||'처리 중…';b.disabled=true}else{b.textContent=b.dataset.t||b.textContent;b.disabled=false}}
  function ko(e){var s=(e&&e.message)||'';
    if(/Invalid login/i.test(s))return'이메일 또는 비밀번호가 맞지 않습니다.';
    if(/already registered/i.test(s))return'이미 가입된 이메일입니다. 로그인해 주세요.';
    if(/Email not confirmed/i.test(s))return'이메일 인증이 끝나지 않았습니다. 받은 편지함의 인증 메일을 확인해 주세요.';
    if(/at least 6|Password should/i.test(s))return'비밀번호는 8자 이상으로 정해 주세요.';
    if(/rate limit/i.test(s))return'요청이 많습니다. 잠시 뒤 다시 시도해 주세요.';
    return'처리하지 못했습니다. 잠시 뒤 다시 시도해 주세요.'+(s?' ('+s+')':'')}
  function session(){return db.auth.getSession().then(function(r){return r.data.session})}
  function next(){var n=new URLSearchParams(location.search).get('next');return n&&/^[a-z0-9\-]+\.html(\?[^#]*)?$/i.test(n)?n:'mypage.html'}
  function needLogin(){location.replace('login.html?next='+encodeURIComponent(location.pathname.split('/').pop()+location.search))}

  if(!ready){var off=$('offline');if(off)off.hidden=false;[].forEach.call(document.querySelectorAll('[data-need]'),function(e){e.hidden=true});return}

  // 상단 메뉴 : 로그인 상태에 따라 글자를 바꾼다
  session().then(function(s){[].forEach.call(document.querySelectorAll('[data-auth-link]'),function(a){if(s){a.textContent='마이페이지';a.href='mypage.html'}})});

  var page=document.body.dataset.page;

  if(page==='signup'){
    $('f').addEventListener('submit',function(e){e.preventDefault();var b=$('go'),pw=$('password').value;
      if(pw.length<8)return msg('비밀번호는 8자 이상으로 정해 주세요.');
      if(pw!==$('password2').value)return msg('비밀번호가 서로 다릅니다.');
      if(!$('agree').checked)return msg('이용약관과 개인정보 수집에 동의해 주세요.');
      busy(b,true);msg('');
      db.auth.signUp({email:$('email').value.trim(),password:pw,options:{data:{name:$('name').value.trim(),phone:$('phone').value.trim(),company:$('company').value.trim(),marketing:$('marketing').checked},emailRedirectTo:location.origin+location.pathname.replace('signup.html','login.html')}})
        .then(function(r){busy(b,false);if(r.error)return msg(ko(r.error));
          if(r.data.session){location.href='mypage.html'}else{$('f').hidden=true;$('done').hidden=false}})});
  }

  if(page==='login'){
    session().then(function(s){if(s)location.replace(next())});
    $('f').addEventListener('submit',function(e){e.preventDefault();var b=$('go');busy(b,true);msg('');
      db.auth.signInWithPassword({email:$('email').value.trim(),password:$('password').value}).then(function(r){busy(b,false);if(r.error)return msg(ko(r.error));location.href=next()})});
    $('reset').addEventListener('click',function(){var em=$('email').value.trim();if(!em)return msg('비밀번호를 다시 정할 이메일을 먼저 입력해 주세요.');
      db.auth.resetPasswordForEmail(em,{redirectTo:location.origin+location.pathname.replace('login.html','mypage.html')}).then(function(r){msg(r.error?ko(r.error):'비밀번호 재설정 메일을 보냈습니다. 받은 편지함을 확인해 주세요.',!r.error)})});
  }

  if(page==='mypage'){
    session().then(function(s){if(!s)return needLogin();
      $('box').hidden=false;$('me-email').textContent=s.user.email;
      db.from('profiles').select('*').eq('id',s.user.id).single().then(function(r){var p=r.data||{};
        $('name').value=p.name||'';$('phone').value=p.phone||'';$('company').value=p.company||'';if(p.is_admin)$('admin-link').hidden=false});
      db.from('orders').select('*').order('created_at',{ascending:false}).then(function(r){var rows=r.data||[];
        $('orders').innerHTML=rows.length?rows.map(function(o){return'<tr><td>'+day(o.created_at)+'</td><td>'+esc(o.product_name)+'</td><td>'+won(o.amount)+'</td><td>'+esc({paid:'결제 완료',pending:'결제 대기',failed:'실패',canceled:'취소'}[o.status]||o.status)+'</td></tr>'}).join(''):'<tr><td colspan="4">결제 내역이 없습니다.</td></tr>'});
      $('f').addEventListener('submit',function(e){e.preventDefault();var b=$('go');busy(b,true);
        db.from('profiles').update({name:$('name').value.trim(),phone:$('phone').value.trim(),company:$('company').value.trim()}).eq('id',s.user.id).then(function(r){busy(b,false);msg(r.error?ko(r.error):'저장했습니다.',!r.error)})});
      $('pw').addEventListener('click',function(){var v=$('newpw').value;if(v.length<8)return msg('새 비밀번호는 8자 이상으로 정해 주세요.');
        db.auth.updateUser({password:v}).then(function(r){msg(r.error?ko(r.error):'비밀번호를 바꿨습니다.',!r.error);if(!r.error)$('newpw').value=''})});
      $('out').addEventListener('click',function(){db.auth.signOut().then(function(){location.href='index-v3.html'})})});
  }

  if(page==='admin'){
    session().then(function(s){if(!s)return needLogin();
      db.from('profiles').select('is_admin').eq('id',s.user.id).single().then(function(r){
        if(!r.data||!r.data.is_admin){$('deny').hidden=false;return}
        $('box').hidden=false;load()})});
    function load(){
      db.from('profiles').select('*').order('created_at',{ascending:false}).then(function(r){var rows=r.data||[];$('n-members').textContent=rows.length;
        $('members').innerHTML=rows.map(function(p){return'<tr><td>'+day(p.created_at)+'</td><td>'+esc(p.name)+'</td><td>'+esc(p.email)+'</td><td>'+esc(p.phone)+'</td><td>'+esc(p.company)+'</td><td>'+(p.marketing?'동의':'')+'</td><td>'+(p.is_admin?'관리자':'')+'</td></tr>'}).join('')||'<tr><td colspan="7">회원이 없습니다.</td></tr>'});
      db.from('orders').select('*').order('created_at',{ascending:false}).then(function(r){var rows=r.data||[],paid=rows.filter(function(o){return o.status==='paid'});
        $('n-orders').textContent=paid.length;$('n-sales').textContent=won(paid.reduce(function(a,o){return a+o.amount},0));
        $('orders').innerHTML=rows.map(function(o){return'<tr><td>'+day(o.created_at)+'</td><td>'+esc(o.buyer_name)+'<br><small>'+esc(o.buyer_email)+'</small></td><td>'+esc(o.product_name)+'</td><td>'+won(o.amount)+'</td><td>'+esc(o.status)+'</td><td><small>'+esc(o.id)+'</small></td></tr>'}).join('')||'<tr><td colspan="6">주문이 없습니다.</td></tr>'});
      db.from('products').select('*').order('created_at',{ascending:false}).then(function(r){var rows=r.data||[];
        $('products').innerHTML=rows.map(function(p){return'<tr><td>'+esc(p.name)+'<br><small>checkout.html?product='+esc(p.id)+'</small></td><td>'+won(p.price)+'</td><td>'+(p.active?'판매 중':'중지')+'</td><td><button type="button" class="m-mini" data-id="'+esc(p.id)+'" data-on="'+(p.active?1:0)+'">'+(p.active?'판매 중지':'판매 시작')+'</button></td></tr>'}).join('')||'<tr><td colspan="4">등록한 상품이 없습니다.</td></tr>'})}
    $('products').addEventListener('click',function(e){var b=e.target.closest('button[data-id]');if(!b)return;
      db.from('products').update({active:b.dataset.on!=='1'}).eq('id',b.dataset.id).then(load)});
    $('pf').addEventListener('submit',function(e){e.preventDefault();var price=parseInt($('p-price').value,10);
      if(!(price>=100))return msg('가격은 100원 이상으로 입력해 주세요.');
      db.from('products').insert({name:$('p-name').value.trim(),description:$('p-desc').value.trim(),price:price,active:true}).then(function(r){msg(r.error?ko(r.error):'상품을 등록했습니다.',!r.error);if(!r.error){e.target.reset();load()}})});
    [].forEach.call(document.querySelectorAll('.m-tabs button'),function(b){b.addEventListener('click',function(){
      [].forEach.call(document.querySelectorAll('.m-tabs button'),function(x){x.setAttribute('aria-selected',x===b)});
      [].forEach.call(document.querySelectorAll('.m-pane'),function(p){p.hidden=p.id!==b.dataset.t})})});
    $('csv').addEventListener('click',function(){var rows=[].map.call(document.querySelectorAll('#members tr'),function(tr){return[].map.call(tr.children,function(td){return'"'+td.textContent.replace(/"/g,'""')+'"'}).join(',')});
      var a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['﻿가입일,이름,이메일,연락처,소속,마케팅,권한\n'+rows.join('\n')],{type:'text/csv'}));a.download='tenx-members.csv';a.click()});
  }

  if(page==='checkout'){
    var pid=new URLSearchParams(location.search).get('product');
    session().then(function(s){if(!s)return needLogin();
      if(!pid){$('none').hidden=false;return}
      db.from('products').select('*').eq('id',pid).eq('active',true).single().then(function(r){var p=r.data;
        if(!p){$('none').hidden=false;return}
        $('box').hidden=false;$('p-name').textContent=p.name;$('p-desc').textContent=p.description||'';$('p-price').textContent=won(p.price);
        db.from('profiles').select('*').eq('id',s.user.id).single().then(function(q){var me=q.data||{};$('b-name').textContent=me.name||'';$('b-email').textContent=s.user.email;
          $('pay').addEventListener('click',function(){var b=$('pay');
            if(!$('agree').checked)return msg('결제 내용과 환불 규정에 동의해 주세요.');
            if(!C.tossClientKey||!window.TossPayments)return msg('결제 연결 전입니다. 관리자에게 문의해 주세요.');
            busy(b,true,'결제창 여는 중…');msg('');
            // 금액은 서버(DB)가 상품 가격으로 정한다. 화면에서 보낸 금액은 쓰지 않는다.
            db.rpc('create_order',{p_product:p.id}).then(function(o){
              if(o.error){busy(b,false);return msg(ko(o.error))}
              var base=location.origin+location.pathname.replace('checkout.html','');
              window.TossPayments(C.tossClientKey).payment({customerKey:s.user.id}).requestPayment({method:'CARD',amount:{currency:'KRW',value:o.data.amount},orderId:o.data.id,orderName:p.name,successUrl:base+'pay-success.html',failUrl:base+'pay-fail.html',customerEmail:s.user.email,customerName:me.name||undefined})
                .catch(function(err){busy(b,false);msg(err&&err.code==='USER_CANCEL'?'결제를 취소했습니다.':'결제창을 열지 못했습니다. '+((err&&err.message)||''))})})})})})});
  }

  if(page==='pay-success'){
    var q=new URLSearchParams(location.search);
    session().then(function(s){if(!s)return needLogin();
      fetch('/.netlify/functions/confirm-payment',{method:'POST',headers:{'Content-Type':'application/json','Authorization':'Bearer '+s.access_token},body:JSON.stringify({paymentKey:q.get('paymentKey'),orderId:q.get('orderId'),amount:Number(q.get('amount'))})})
        .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j}})})
        .then(function(r){$('wait').hidden=true;if(r.ok){$('ok').hidden=false;$('o-name').textContent=r.j.orderName||'';$('o-amount').textContent=won(r.j.amount)}else{$('bad').hidden=false;$('why').textContent=r.j.message||''}})
        .catch(function(){$('wait').hidden=true;$('bad').hidden=false})});
  }

  if(page==='pay-fail'){var f=new URLSearchParams(location.search);$('why').textContent=f.get('message')||'결제가 완료되지 않았습니다.'}
})();
