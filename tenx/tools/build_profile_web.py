"""웹 프로필(profile.html)과 웹 명함(card.html, park-seyeon.vcf) 생성 : tenx 폴더에서 PYTHONPATH=tools python3 tools/build_profile_web.py"""
import profile_data as D

TEL = D.PHONE.replace("-", "")
HEAD = '''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/park.jpg">
<link rel="icon" href="img/favicon.png" type="image/png">
<link rel="stylesheet" href="assets/v3.css">
<link rel="stylesheet" href="assets/profile.css">
</head>
'''
li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)

# ── 웹 프로필
areas = ""
for name, one, rows in D.AREAS:
    r = "".join(f"<li><b>{o}</b><span>{w}</span><time>{y}</time></li>" for o, w, y in rows)
    areas += f'<article><h3>{name}</h3><p>{one}</p><ul>{r}</ul></article>'
certs = "".join(f"<div><h3>{g}</h3><ul>{li(xs)}</ul></div>" for g, xs in D.CERTS)
clients = "".join(f"<div><dt>{g}</dt><dd>{n}</dd></div>" for g, n in D.CLIENTS)
acts = "".join(f"<div><h3>{g}</h3><ul>{li(xs)}</ul></div>" for g, xs in [("퍼실리테이션", D.FACIL), ("방송 · 영상", D.MEDIA), ("집필 · 연구", D.WRITING)])
html = HEAD.format(title=f"{D.NAME} 프로필 | 텐엑스 코칭컨설팅", desc=f"{D.NAME} {D.TITLE}. {D.SUB}") + f'''<body class="pf-page">
<header class="top"><div class="wrap top-in">
  <a class="brand" href="index-v3.html" aria-label="텐엑스 코칭컨설팅 홈"><img src="img/logo-mark-light.png" alt="" width="157" height="89"><b>TENX</b></a>
  <span class="pf-top"><a class="btn btn-line" href="profile/박세연_강사프로필_2026.12.pptx" download>PPT 받기</a><a class="btn btn-blue" href="inquiry.html">강의 문의</a></span>
</div></header>
<main>
  <section class="pf-hero"><div class="wrap">
    <img src="img/park.jpg" alt="{D.NAME} 대표" width="640" height="800">
    <div>
      <p class="pf-eye">강사 프로필</p>
      <h1>{D.NAME}<small>{D.TITLE}</small></h1>
      <p class="pf-one">{D.ONE}</p>
      <p class="pf-sub">{D.SUB}</p>
      <ul class="tags">{li(D.BADGES)}</ul>
      <p class="pf-contact"><a href="tel:{TEL}">{D.PHONE}</a><a href="mailto:{D.EMAIL}">{D.EMAIL}</a><a href="card.html">웹 명함 보기</a></p>
    </div>
  </div></section>
  <section class="wrap pf-sec"><h2>약력</h2>
    <div class="pf-4"><div><h3>현직</h3><ul>{li(D.NOW)}</ul></div><div><h3>주요 경력</h3><ul>{li(D.PAST)}</ul></div><div><h3>학력</h3><ul>{li(D.EDU)}</ul></div><div><h3>수상</h3><ul>{li(D.AWARDS)}</ul></div></div>
  </section>
  <section class="wrap pf-sec"><h2>분야별 전문성과 출강 이력</h2><div class="pf-areas">{areas}</div></section>
  <section class="wrap pf-sec"><h2>자격</h2><div class="pf-4 soft">{certs}</div></section>
  <section class="wrap pf-sec"><h2>활동</h2><div class="pf-3">{acts}</div></section>
  <section class="wrap pf-sec"><h2>주요 출강 기관</h2><dl class="pf-clients">{clients}</dl></section>
</main>
<footer class="foot"><div class="wrap"><p>텐엑스 코칭컨설팅 · {D.ADDR} · {D.PHONE} · {D.EMAIL}</p><p>2026년 12월 기준</p></div></footer>
</body>
</html>
'''
open("profile.html", "w", encoding="utf-8").write(html)

# ── 웹 명함
vcf = f"""BEGIN:VCARD
VERSION:3.0
N;CHARSET=UTF-8:박;세연;;;
FN;CHARSET=UTF-8:{D.NAME}
ORG;CHARSET=UTF-8:TENX 코칭컨설팅
TITLE;CHARSET=UTF-8:대표 · 대표 코치 (ICF PCC · CSS)
TEL;TYPE=CELL:{D.PHONE}
EMAIL;TYPE=WORK:{D.EMAIL}
ADR;TYPE=WORK;CHARSET=UTF-8:;;{D.ADDR};;;;대한민국
END:VCARD
""".replace("\n", "\r\n")
open("park-seyeon.vcf", "w", encoding="utf-8", newline="").write(vcf)
card = HEAD.format(title=f"{D.NAME} | TENX 코칭컨설팅", desc=f"{D.NAME} {D.TITLE} 웹 명함") + f'''<body class="vc-page">
<main class="vc">
  <div class="vc-card">
    <img class="vc-logo" src="img/logo-mark-light.png" alt="TENX" width="157" height="89">
    <img class="vc-face" src="img/park.jpg" alt="{D.NAME} 대표" width="640" height="800">
    <h1>{D.NAME}<small>{D.NAME_EN}</small></h1>
    <p class="vc-title">{D.TITLE}</p>
    <ul class="tags">{li(D.BADGES)}</ul>
    <p class="vc-one">{D.SUB}</p>
    <div class="vc-acts">
      <a class="btn btn-blue" href="tel:{TEL}">전화</a>
      <a class="btn btn-line" href="sms:{TEL}">문자</a>
      <a class="btn btn-line" href="mailto:{D.EMAIL}">이메일</a>
    </div>
    <a class="btn btn-dark vc-save" href="park-seyeon.vcf" download>연락처에 저장하기</a>
    <dl class="vc-info"><div><dt>휴대폰</dt><dd>{D.PHONE}</dd></div><div><dt>이메일</dt><dd>{D.EMAIL}</dd></div><div><dt>주소</dt><dd>{D.ADDR}</dd></div></dl>
    <div class="vc-links"><a href="profile.html">강사 프로필 보기 →</a><a href="index-v3.html">홈페이지 →</a><a href="inquiry.html">교육 문의 →</a></div>
    <button class="vc-share" id="share" type="button">이 명함 공유하기</button>
  </div>
</main>
<script>
document.getElementById('share').addEventListener('click',function(){{var b=this,d={{title:document.title,url:location.href}};
  if(navigator.share){{navigator.share(d).catch(function(){{}})}}
  else if(navigator.clipboard){{navigator.clipboard.writeText(location.href).then(function(){{b.textContent='주소를 복사했습니다';setTimeout(function(){{b.textContent='이 명함 공유하기'}},1600)}})}}}});
</script>
</body>
</html>
'''
open("card.html", "w", encoding="utf-8").write(card)
print("profile.html, card.html, park-seyeon.vcf")
