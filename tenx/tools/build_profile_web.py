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
def chips(text):
    return "".join(f"<li>{x.strip()}</li>" for x in text.replace(" 외", "").replace(" 다수", "").split(","))

areas = ""
for i, (name, one, rows) in enumerate(D.AREAS, 1):
    r = "".join(f"<li><div><b>{o}</b><span>{w}</span></div><time>{y}</time></li>" for o, w, y in rows)
    areas += f'<article><header><i>0{i}</i><h3>{name}</h3><p>{one}</p></header><ul>{r}</ul></article>'
certs = "".join(f"<div><h3>{g}</h3><ul>{li(xs)}</ul></div>" for g, xs in D.CERTS)
clients = "".join(f"<div><h3>{g}</h3><ul>{chips(n)}</ul></div>" for g, n in D.CLIENTS)
acts = "".join(f"<div><h3>{g}</h3><ul>{li(xs)}</ul></div>" for g, xs in [("퍼실리테이션", D.FACIL), ("방송 · 영상", D.MEDIA), ("집필 · 연구", D.WRITING)])
FACTS = [("23년", "기업 교육 · 코칭 · 컨설팅 경력"), ("PCC · CSS", "국제코칭연맹(ICF) 인증"), ("2022~", "서울시 청년취업사관학교 전담 컨설턴트"), ("2023", "서울특별시장 표창")]
facts = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in FACTS)
html = HEAD.format(title=f"{D.NAME} 프로필 | 텐엑스 코칭컨설팅", desc=f"{D.NAME} {D.TITLE}. {D.SUB}") + f"""<body class="pf2">
<header class="pf2-top"><div class="pf2-w">
  <a class="pf2-brand" href="index-v3.html" aria-label="텐엑스 코칭컨설팅 홈"><img src="img/logo-mark-light.png" alt="" width="157" height="89"><b>TENX</b></a>
  <nav><a href="#areas">전문 분야</a><a href="#career">약력</a><a href="#certs">자격</a><a href="#clients">출강 기관</a><a class="pf2-cta" href="inquiry.html">강의 문의</a></nav>
</div></header>
<main>
  <section class="pf2-hero"><div class="pf2-w">
    <div class="pf2-hero-t">
      <p class="pf2-eye">INSTRUCTOR PROFILE</p>
      <h1>{D.NAME}<span>{D.NAME_EN}</span></h1>
      <p class="pf2-role">{D.TITLE}</p>
      <p class="pf2-one">도구와 시장은 빠르게 바뀌어도,<br>한 사람의 이야기를 귀 기울여 듣는 일의 본질은 바뀌지 않습니다.</p>
      <ul class="pf2-badges">{li(D.BADGES)}</ul>
      <div class="pf2-btns"><a class="b1" href="inquiry.html">강의 문의하기</a><a class="b2" href="tel:{TEL}">{D.PHONE}</a><a class="b2" href="mailto:{D.EMAIL}">{D.EMAIL}</a></div>
    </div>
    <figure><img src="img/park.jpg" alt="{D.NAME} 대표" width="640" height="800"></figure>
  </div></section>
  <section class="pf2-facts"><ul class="pf2-w">{facts}</ul></section>

  <section class="pf2-sec" id="areas"><div class="pf2-w">
    <div class="pf2-h"><span>01</span><h2>전문 분야와 출강 이력</h2><p>{D.SUB}</p></div>
    <div class="pf2-areas">{areas}</div>
  </div></section>

  <section class="pf2-sec" style="padding-top:0"><div class="pf2-w"><ul class="pf2-shots"><li><img src="img/field/suwon.jpg" alt="사회복지사 보수교육 현장 사진" loading="lazy" width="1200" height="800"><b>사회복지사 보수교육</b><span>수원시 평생학습관</span></li><li><img src="img/field/forvia.jpg" alt="포레시아코리아 현장 사진" loading="lazy" width="1200" height="800"><b>포레시아코리아</b><span>책임매니저 리더십 워크숍</span></li><li><img src="img/field/coaching2.jpg" alt="관리자 코칭 리더십 특강 현장 사진" loading="lazy" width="1200" height="800"><b>관리자 코칭 리더십 특강</b><span>제조업 중소기업 관리자 대상</span></li><li><img src="img/field/hyundai.jpg" alt="현대자동차 · 기아 현장 사진" loading="lazy" width="1200" height="800"><b>현대자동차 · 기아</b><span>2025 교육 현장</span></li><li><img src="img/field/coaching.jpg" alt="코칭 리더십 특강 현장 사진" loading="lazy" width="1200" height="800"><b>코칭 리더십 특강</b><span>리더 대상</span></li><li><img src="img/field/ideathon.jpg" alt="경희대 NEXUS 아이디어톤 현장 사진" loading="lazy" width="1200" height="800"><b>경희대 NEXUS 아이디어톤</b><span>대상 수상</span></li></ul></div></section>

  <section class="pf2-sec tint" id="career"><div class="pf2-w">
    <div class="pf2-h"><span>02</span><h2>약력</h2></div>
    <div class="pf2-cv">
      <div><h3>현직</h3><ul>{li(D.NOW)}</ul></div>
      <div><h3>주요 경력</h3><ul>{li(D.PAST)}</ul></div>
      <div><h3>학력</h3><ul>{li(D.EDU)}</ul></div>
      <div><h3>수상</h3><ul>{li(D.AWARDS)}</ul></div>
    </div>
  </div></section>

  <section class="pf2-sec" id="certs"><div class="pf2-w">
    <div class="pf2-h"><span>03</span><h2>자격</h2></div>
    <div class="pf2-certs">{certs}</div>
  </div></section>

  <section class="pf2-sec tint"><div class="pf2-w">
    <div class="pf2-h"><span>04</span><h2>활동</h2></div>
    <div class="pf2-acts">{acts}</div>
  </div></section>

  <section class="pf2-sec" id="clients"><div class="pf2-w">
    <div class="pf2-h"><span>05</span><h2>주요 출강 기관</h2></div>
    <div class="pf2-clients">{clients}</div>
  </div></section>

  <section class="pf2-end"><div class="pf2-w">
    <h2>강의와 코칭이 필요하시면<br>편하게 연락 주세요.</h2>
    <div class="pf2-btns"><a class="b1" href="inquiry.html">강의 문의하기</a><a class="b2" href="card.html">웹 명함 보기</a><a class="b2" href="profile/박세연_강사프로필_2026.12.pptx" download>PPT 프로필 받기</a></div>
    <p>{D.PHONE} · {D.EMAIL} · {D.ADDR}</p><p><a href="https://www.instagram.com/tenxcnc/" target="_blank" rel="noopener" style="color:inherit">인스타그램 @tenxcnc ↗</a></p><p>2026년 12월 기준</p>
  </div></section>
</main>
</body>
</html>
"""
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
    <div class="vc-links"><a href="profile.html">강사 프로필 보기 →</a><a href="index-v3.html">홈페이지 →</a><a href="inquiry.html">교육 문의 →</a><a href="https://www.instagram.com/tenxcnc/" target="_blank" rel="noopener">인스타그램 @tenxcnc →</a></div>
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
