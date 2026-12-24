#!/usr/bin/env python3
"""버전 3 페이지 생성기.

머리(메뉴)와 꼬리(푸터), 문의 영역이 모든 페이지에 똑같이 들어가므로
여기서 한 번만 고치고 `python3 tools/build_v3.py` 를 실행하면 7개 페이지가 다시 만들어진다.
만들어지는 파일: index-v3.html, corporate.html, coaching.html, career.html, make.html, people.html, books.html, free.html
"""
from urllib.parse import quote
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- 바뀔 수 있는 사실들
BOOK = {
    "title": "스스로 움직이는 팀",
    "authors": "곽자향 지음",
    "publisher": "이담북스 · 2026",
    "award": "한국코치협회 2026 올해의 코칭 도서상 · 비즈니스·리더십 부문 최우수상",
    "cover": "img/book-team.jpg",
}
PHOTO = {  # 사람 사진. 없으면 이름 첫 글자로 대신한다
    "박세연": "img/park.jpg", "이범석": "img/p-lee.jpg", "김영헌": "img/p-kimyh.jpg",
    "곽자향": "img/p-kwak.jpg", "박미선": "img/p-parkms.jpg", "정선미": "img/p-jungsm.jpg", "민선규": "img/p-min.jpg",
}
SCENE = {"career": "", "corp": "img/scene-corp.jpg", "camp": "img/scene-camp.jpg"}  # 현장 사진 (얼굴 가림 처리한 것만)

NAV = [("company.html", "회사 소개"), ("corporate.html", "기업교육"), ("coaching.html", "코칭"), ("certification.html", "코칭 자격 · NLP"), ("career.html", "취업 · 커리어"),
       ("make.html", "제작"), ("lab.html", "TENX LAB"), ("people.html", "사람들"), ("books.html", "도서"), ("free.html", "무료 자료")]
# 상단 메뉴 : 링크스타트처럼 묶고, 마우스를 올리면 아래 메뉴가 열린다. 휴대폰에서는 모두 펼쳐 보인다
NAVG = [("회사 소개", "company.html", [("company.html", "텐엑스 소개"), ("company.html#mission", "미션 · 비전"), ("people.html", "사람들"), ("books.html", "도서"), ("company.html#press", "언론 보도"), ("company.html#map", "오시는 길")]),
        ("서비스", "corporate.html", [("corporate.html", "기업교육"), ("coaching.html", "코칭"), ("certification.html", "코칭 자격 · NLP"), ("career.html", "취업 · 커리어"), ("make.html", "제작")]),
        ("TENX LAB", "lab.html", []), ("무료 자료", "free.html", [])]


def face(name, cls=""):
    p = PHOTO.get(name)
    if p:
        return f'<img src="{p}" alt="{name}" loading="lazy">'
    return f'<span class="ini" aria-hidden="true">{name[0]}</span>'


HOME_LABS = {"free": ("free", "무료 자료"), "corp": ("corp", "기업교육"), "coach": ("coach", "코칭"),
             "career": ("career", "취업 · 커리어"), "make": ("make", "제작"), "people": ("people", "강사진")}
AREA = {"corporate.html": "corp", "coaching.html": "coach", "career.html": "career", "make.html": "make",
        "people.html": "people", "books.html": "people", "free.html": "free",
        "company.html": "people", "lab.html": "coach", "certification.html": "coach", "cert-inquiry.html": "coach",
        "career-inquiry.html": "career"}


def dress(body, home):
    """구역(rail)을 흰색과 옅은 회색으로 번갈아 깔고, 홈에서는 구역 머리에 영역 라벨을 붙인다."""
    import re
    out, i = [], 0
    for part in re.split(r'(<section class="(?:rail wrap|band[^"]*)"[^>]*>)', body):
        if part.startswith('<section class="band'):
            i = 0
        elif part.startswith('<section class="rail wrap"'):
            m = re.search(r'id="([^"]+)"', part)
            lab = HOME_LABS.get(m.group(1)) if (home and m) else None
            part = part.replace('class="rail wrap"', 'class="rail wrap%s%s"' % (" alt" if i % 2 else "", " a-" + lab[0] if lab else ""))
            if lab:
                part += "<!--lab:%s-->" % lab[1]
            i += 1
        out.append(part)
    body = "".join(out)
    body = re.sub(r'<!--lab:([^>]+)-->(\s*<div class="rail-head"><div>)', r'\2<p class="lab"><i></i>\1</p>', body)
    return re.sub(r'<!--lab:[^>]+-->', '', body)


FONT_EXO = '\n<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Exo+2:ital,wght@0,700;0,800;1,500;1,600&display=swap">'


def page(fname, title, desc, body, current=""):
    body = dress(body, fname == "index-v3.html")
    area = AREA.get(current, "")
    def grp(name, href, subs):
        on = current == href or any(h.split("#")[0] == current for h, _ in subs)
        top = f'<a class="ng-top{" free" if href == "free.html" else ""}" href="{href}"{" aria-current=\"page\"" if on else ""}>{name}</a>'
        sub = ('<div class="ng-sub">' + "".join(f'<a href="{h}">{s}</a>' for h, s in subs) + "</div>") if subs else ""
        return f'<div class="ng{" has" if subs else ""}">{top}{sub}</div>'
    nav = "".join(grp(*g) for g in NAVG)
    doc = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/og.jpg">
<link rel="icon" href="img/favicon.png" type="image/png">
<link rel="stylesheet" href="assets/v3.css">{FONT_EXO if ("x-stack" in body or "x-brandtxt" in body) else ""}
</head>
<body class="{("a-" + area) if area else "home"}">
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="index-v3.html" aria-label="텐엑스 코칭컨설팅 홈"><img src="img/logo-mark-light.png" alt="" width="157" height="89"><b>TENX</b></a>
    <nav class="nav" id="nav" aria-label="주 메뉴">{nav}<a class="nav-ig" href="https://www.instagram.com/tenxcnc/" target="_blank" rel="noopener">인스타그램 @tenxcnc</a><a class="nav-cta" href="#ask">문의하기</a></nav>
    <a class="ig-btn" href="https://www.instagram.com/tenxcnc/" target="_blank" rel="noopener" aria-label="텐엑스 인스타그램 (새 창)" title="인스타그램 @tenxcnc"><svg viewBox="0 0 32 32" width="30" height="30" aria-hidden="true"><defs><radialGradient id="igg" cx="0.3" cy="1.07" r="1.2"><stop offset="0" stop-color="#FFDD55"/><stop offset=".1" stop-color="#FFDD55"/><stop offset=".5" stop-color="#FF543E"/><stop offset="1" stop-color="#C837AB"/></radialGradient><radialGradient id="igg2" cx="-0.15" cy="0.05" r="0.6"><stop offset="0" stop-color="#3771C8"/><stop offset=".13" stop-color="#3771C8"/><stop offset="1" stop-color="#6600FF" stop-opacity="0"/></radialGradient></defs><rect width="32" height="32" rx="8" fill="url(#igg)"/><rect width="32" height="32" rx="8" fill="url(#igg2)"/><g fill="none" stroke="#fff" stroke-width="2.3"><rect x="7" y="7" width="18" height="18" rx="5.2"/><circle cx="16" cy="16" r="4.3"/></g><circle cx="21.4" cy="10.6" r="1.3" fill="#fff"/></svg></a>
    <a class="btn btn-blue" href="#ask">문의하기</a>
    <button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="nav">메뉴</button>
  </div>
</header>
<main id="top">
{body}
  <section class="ask" id="ask">
    <div class="wrap">
      <h2>무엇이 필요하신지 알려 주세요</h2>
      <p class="sub">대상과 원하는 시기만 적어 주셔도 됩니다. 1영업일 안에 연락드립니다.</p>
      <div class="ask-grid">
        <a href="inquiry.html?type=ai"><b>AI 교육 문의</b><p>AI 기초, 업무 생산성, 부서별 맞춤 AI.</p><em>문의서 작성하기 →</em></a>
        <a href="inquiry.html?type=biz"><b>리더십 · 코칭 문의</b><p>리더십, 팀장 코칭, 소통 · 협업, 조직문화, 성과관리.</p><em>문의서 작성하기 →</em></a>
        <a href="career-inquiry.html"><b>취업 코칭 문의</b><p>이력서 · 자기소개서, 포트폴리오, 면접 컨설팅.</p><em>문의서 작성하기 →</em></a>
        <div><b>코칭 클래스 · 제작 문의</b><p>클래스 오픈 알림, 소개서 · 홈페이지 제작은 전화나 메일로 연락해 주세요.</p>
          <dl><dt>전화</dt><dd id="c-tel">010-3226-2008</dd><dt>이메일</dt><dd id="c-mail">tenxcnc@gmail.com</dd></dl>
          <button class="copy" type="button" data-copy="c-mail">이메일 주소 복사</button>
        </div>
      </div>
    </div>
  </section>
</main>
<div class="mbar" id="mbar"><a class="tel" href="tel:010-3226-2008">전화</a><a class="go" href="#ask">문의하기</a></div>
<footer>
  <div class="wrap foot">
    <div><img src="img/logo-lockup-light.png" alt="TENX" width="194" height="172" loading="lazy"><p>텐엑스 코칭컨설팅 · 대표 박세연 · 사업자등록번호 567-21-01356</p><p>경기도 부천시 원미구 석천로 13, 광명빌딩 506호</p><p>010-3226-2008 · 0507-1321-2008 · tenxcnc@gmail.com</p><p><a class="sns" href="https://www.instagram.com/tenxcnc/" target="_blank" rel="noopener">인스타그램 @tenxcnc ↗</a></p></div>
    <div><p>{"".join(f'<a href="{h}">{t}</a>' for h, t in NAV)}<a href="profile.html">대표 프로필</a><a href="card.html">웹 명함</a><a href="privacy.html">개인정보처리방침</a><a href="terms.html">이용약관</a><a href="login.html" data-auth-link>로그인</a></p><p>© 2026 TENX Coaching &amp; Consulting</p></div>
  </div>
</footer>
<script src="assets/v3.js"></script>
</body>
</html>
'''
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(doc)


def card(href, tone, thumb, by, h3, p, meta=(), badge="", img="", who=""):
    m = "".join(f'<span{" class=\"" + c + "\"" if c else ""}>{t}</span>' for t, c in meta)
    b = f'<span class="badge{" soon" if badge == "오픈 예정" else ""}">{badge}</span>' if badge else ""
    w = f'<img class="who" src="{PHOTO[who]}" alt="" loading="lazy">' if who and PHOTO.get(who) else ""
    pic = f'<img src="{img}" alt="" loading="lazy">' if img else ""
    t = "" if img else f'<span class="t">{thumb}</span>'
    ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return (f'<a class="card" href="{href}"{ext}><span class="thumb {tone}">{pic}{t}{w}{b}</span><small>{by}</small>'
            f'<h3>{h3}</h3><p>{p}</p><span class="meta">{m}</span></a>')


def rail(id_, h2, sub, cards, more=None, cls=""):
    a = f'<a href="{more[0]}">{more[1]} →</a>' if more else ""
    return (f'  <section class="rail wrap" id="{id_}">\n    <div class="rail-head"><div><h2>{h2}</h2><p>{sub}</p></div>{a}</div>\n'
            f'    <div class="cards {cls}">\n      ' + "\n      ".join(cards) + "\n    </div>\n  </section>\n")


F, S_ = ("무료", "free"), ("오픈 예정", "soon")

# ---------------------------------------------------------------- 카드 묶음
CORP = [
    card("inquiry.html?type=ai", "sky", "하루 만에 끝내는<br>AI 첫걸음", "박세연 · 곽자향", "비전공자도 그날 업무에 붙이는 AI 기초", "ChatGPT, Claude, Gemini를 직접 써 봅니다. 인공지능기본법 내용도 다룹니다.", [("출강", ""), ("4~8시간", "")], who="곽자향"),
    card("inquiry.html?type=ai", "mint", "보고서 · 회의록,<br>AI한테 맡기는 법", "박세연", "AI 업무 생산성 워크숍", "보고서, 회의록, 이메일, 엑셀 정리를 실습으로 끝냅니다. M365 Copilot 과정도 있습니다.", [("출강", ""), ("포레시아코리아", "")], who="박세연"),
    card("inquiry.html?type=ai", "lav", "우리 부서 일로<br>배우는 맞춤 AI", "직무별 전문 강사", "부서 · 직무별 맞춤 AI 교육", "마케팅, 영업, 인사, 재무, 품질, 생산. 부서마다 실제 업무로 실습을 짭니다.", [("출강", ""), ("직무 맞춤", "")]),
    card("inquiry.html?type=ai", "peach", "코딩 몰라도 만드는<br>업무 도구", "박세연", "바이브코딩 · 프로토타입 만들기", "AI와 대화하면서 웹페이지와 간단한 업무 도구를 직접 만들어 봅니다.", [("출강", ""), ("실습형", "")]),
    card("inquiry.html?type=biz", "yel", "팀장이 달라지면<br>팀이 달라집니다", "박세연 · 정선미", "리더십 · 의사소통 · 협업 과정", "승진자와 팀장을 위한 코칭 리더십, 성과관리와 피드백, 세대 간 소통을 다룹니다.", [("출강", ""), ("롯데그룹 인재개발원", "")]),
    card("inquiry.html?type=biz", "sky", "말 꺼내기 편한<br>팀 만들기", "박세연", "조직문화 · 커뮤니케이션 워크숍", "사전 설문으로 소통 상태를 먼저 확인하고, 심리적 안전감과 번아웃 예방을 다룹니다.", [("출강", ""), ("사전 설문", "")]),
    card("inquiry.html?type=biz", "mint", "사내강사,<br>회사 안에서 키웁니다", "박세연", "사내강사 양성 과정 (TTT)", "교안과 진행 스크립트를 넘겨 드리고, 직접 강의할 수 있을 때까지 훈련합니다.", [("출강", ""), ("교안 제공", "")]),
    card("inquiry.html?type=biz", "lav", "신입사원,<br>빨리 자리 잡게", "박세연", "신입사원 온보딩 과정", "자기 이해, 협업 도구, AI 활용까지. 일하는 방식에 빨리 적응하도록 돕습니다.", [("출강", ""), ("신입 · 주니어", "")]),
]
COACH = [
    card("coaching.html#class", "lav", "ICF 핵심 역량,<br>내 코칭에 적용하기", "이범석 교수 · ICF MCC", "핵심 역량으로 다시 보는 코칭 대화", "역량 기준이 실제 대화에서 어떻게 들리는지 사례로 짚습니다.", [S_, ("ICF 핵심 역량 기준", ""), ("온라인", "")], badge="오픈 예정", who="이범석"),
    card("coaching.html#class", "sky", "내 코칭 녹음으로<br>받는 피드백", "박세연 · ICF PCC", "자격 준비를 위한 멘토 코칭", "코칭 녹음을 함께 듣고 역량 기준에 맞춰 무엇을 고칠지 짚습니다.", [S_, ("ICF 자격 준비", ""), ("1:1 · 그룹", "")], badge="오픈 예정", who="박세연"),
    card("coaching.html#class", "mint", "코칭 수퍼비전,<br>처음 받아 보기", "이범석 교수 · 박세연", "활동 중인 코치를 위한 수퍼비전", "혼자 풀기 어려웠던 사례를 함께 돌아봅니다.", [S_, ("활동 코치 대상", ""), ("소그룹", "")], badge="오픈 예정"),
    card("coaching.html#one", "peach", "리더에게 필요한<br>일대일 코칭", "박세연 · ICF PCC", "리더십 · 비즈니스 코칭", "CEO, 임원, 팀장이 스스로 답을 찾도록 돕습니다. 지금 신청할 수 있습니다.", [("1:1", ""), ("상담 후 진행", "")]),
]
CAREER = [
    card("career.html#portfolio", "sky", "끝까지 읽히는<br>포트폴리오", "박세연", "1:1 포트폴리오 컨설팅", "프로젝트를 문제, 내 역할, 과정, 결과 순서로 다시 씁니다. 개발 · 데이터 · AI 기획 · 마케팅.", [("1:1", ""), ("부트캠프 150명 컨설팅", "")], who="박세연"),
    card("career.html#consult", "mint", "IT 직무로<br>옮기고 싶을 때", "박세연", "1:1 커리어 컨설팅", "진로 설정부터 기업 분석, 이력서, 자기소개서까지 순서대로 준비합니다.", [("1:1", ""), ("청년취업사관학교 전담", "")]),
    card("career.html#consult", "lav", "면접위원이 짚어 주는<br>면접 준비", "박세연 · 공공기관 면접위원", "면접 컨설팅", "면접위원으로 앉아 본 사람이 질문의 의도와 답하는 순서를 짚어 줍니다.", [("1:1", ""), ("모의 면접", "")]),
    card("career.html#consult", "peach", "나를 먼저 아는<br>진단과 해석", "박세연 · 버크만 디브리퍼", "자기 탐색 진단", "버크만, MBTI, DISC 결과를 강점과 일하는 방식으로 이어서 해석합니다.", [("1:1 · 그룹", ""), ("진단 포함", "")]),
]
MAKE = [
    card("make.html#profile", "peach", "", "인터뷰 · 원고 · 디자인", "회사소개서 제작", "서초구 로컬혁신기업의 소개서를 인터뷰부터 인쇄 파일까지 만들었습니다. 눌러서 미리 볼 수 있습니다.", [("서초구 10곳", ""), ("미리보기", "free")], img="img/seocho/collage.jpg"),
    card("make.html#web", "sky", "문의가 들어오는<br>홈페이지", "기획 · 문구 · 디자인", "홈페이지 · 랜딩페이지 제작", "소개 페이지, 과정 상세페이지, 문의 접수 폼까지 만듭니다.", [("문의 폼 연동", "")]),
    card("make.html#vod", "mint", "과정 하나를<br>통째로 온라인으로", "기획 · 원고 · 촬영", "이러닝 · VOD 콘텐츠 제작", "교안과 평가 문항까지 온라인 과정 하나를 처음부터 끝까지 만듭니다.", [("KG에듀원 30차시", "")]),
    card("make.html#book", "lav", "귀사 사례가 들어간<br>교안과 워크북", "교안 · 실습 자료", "교안 · 워크북 개발", "실습 워크시트, 연습용 데이터, 강사용 진행 스크립트를 함께 만듭니다.", [("사내강사용", "")]),
]
FREE = [
    card("../index.html", "sky", "3분이면 나오는<br>내 행동 유형", "온라인 진단", "DISC 행동유형 진단", "24문항에 답하면 내 유형과 직장에서의 소통 방식을 바로 보여 줍니다.", [F, ("3분", "")], badge="무료"),
    card("free.html#ai4", "mint", "경기도 기업이라면<br>AI 교육 4시간 무료", "한세대학교 앵커사업단 · 텐엑스 운영", "재직자 AI 실무교육", "회의록, 주간 보고처럼 매주 하는 일로 실습합니다. 교재와 수료증을 드립니다.", [F, ("4시간", ""), ("경기도 소재 기업", "")], badge="무료"),
    card("free.html#class", "lav", "코칭 맛보기 강의<br>준비하고 있습니다", "이범석 교수 · 박세연", "무료 · 990원 입문 강의", "코칭 심화 클래스를 열기 전에 짧은 입문 강의부터 올립니다.", [S_, ("온라인", "")], badge="오픈 예정"),
    card("img/brochure-inside.jpg", "peach", "한 장으로 보는<br>텐엑스 교육", "브로셔", "교육 과정 브로셔", "리더십 · 코칭 과정과 AI 교육 과정을 한 장에 정리했습니다. 사내 공유용으로 쓰세요.", [F, ("이미지", "")], badge="무료"),
]

TEAM = [("코칭 자격 · 역량", "이범석", "이범석 교수", "ICF 최상위 자격 MCC를 가진 코치들의 코치."),
        ("비즈니스 코칭 · 리더십", "김영헌", "김영헌 교수", "한국코치협회 명예회장, 비즈니스 코칭을 가르치는 교수."),
        ("AI 교육 · HRD", "곽자향", "곽자향 교육이사", "AI로 업무 도구를 직접 만들며 가르치는 강사."),
        ("전직지원 · 커리어", "박미선", "박미선 이사", "전직과 재취업 현장에서 20년 넘게 일한 커리어 전문가."),
        ("리더십 · 의사소통", "정선미", "정선미 코치", "승진자와 팀장의 대화를 바꾸는 퍼실리테이터."),
        ("파트너 코치 · 현장 리더십", "민선규", "민선규 코치", "자동차 산업 현장 25년, 경영자이자 코치.")]

# 강사 · 도서 페이지용 : 한 줄 소개, 개조식 이력, 한마디
# 사람들 페이지 : (사진 키, 이름, 직함, 분야, 탭, 대표 이력 2~3줄). 상세 프로필은 넣지 않고 카드 높이를 맞춘다.
CREW = [
    ("박세연", "박세연", "대표 · 대표 코치", "리더십 코칭 · AI 교육 · 취업 컨설팅", ["강사", "코치"],
     ["ICF PCC · CSS, KPC, EMCC Senior Practitioner", "롯데그룹 · 포레시아코리아 리더십 · AI 교육", "서울시 청년취업사관학교 전담 컨설턴트"]),
    ("이범석", "이범석", "교수", "코칭 자격 · 역량", ["강사", "코치"],
     ["ICF MCC · MCS · CSS", "EMCC Senior Practitioner", "ICF 지식 평가(CKA) 해설서 저자"]),
    ("김영헌", "김영헌", "교수", "비즈니스 코칭 · 리더십", ["강사", "코치"],
     ["한국코치협회 명예회장", "경희대 경영대학원 코칭사이언스 주임교수"]),
    ("곽자향", "곽자향", "교육이사", "AI 교육 · HRD", ["강사", "코치"],
     ["ICF PCC, KPC, EMCC Senior Practitioner", "HRD · 커리어 컨설팅 19년", "《스스로 움직이는 팀》 저자"]),
    ("박미선", "박미선", "이사", "전직지원 · 커리어", ["강사"],
     ["제니엘 전직지원팀장, 서초여성가족플라자 경력개발팀장", "고용노동부 구직자 취업역량 · 기업 전직 프로그램"]),
    ("정선미", "정선미", "코치", "리더십 · 의사소통", ["강사", "코치"],
     ["롯데그룹 GL 승진자 과정 퍼실리테이터", "《단단한 삶》 공저"]),
    ("민선규", "민선규", "파트너 코치", "현장 리더십", ["코치", "파트너"],
     ["포레시아(FORVIA) 한국 구매본부장", "ICF PCC, KPC, EMCC Senior Practitioner", "《현장이 말하게 하라》 공저 (2026)"]),
    ("정진희", "정진희", "강사", "콘텐츠 · 라이브커머스", ["강사"],
     ["경영컨설팅 석사", "숏폼 콘텐츠와 크리에이터 양성"]),
    ("김하늘", "김하늘", "강사", "라이브커머스 · MD", ["강사"], []),
    ("신해성", "신해성", "강사", "", ["강사"], []),
    ("지주환", "지주환", "강사", "", ["강사"], []),
]
CREW_TABS = ["전체", "강사", "코치", "파트너"]


def crew_list():
    out = ""
    for k, name, title, field, tags, lines in CREW:
        lis = "".join(f"<li>{l}</li>" for l in lines) or '<li class="tbd">소개를 준비하고 있습니다</li>'
        out += (f'<li data-tags="{" ".join(tags)}">{face(k)}<div><small>{field or " · ".join(tags)}</small>'
                f'<b>{name}<em>{title}</em></b><ul>{lis}</ul></div></li>')
    tabs = "".join(f'<button type="button" data-f="{t}" aria-pressed="{str(i == 0).lower()}">{t}</button>' for i, t in enumerate(CREW_TABS))
    return (f'<div class="ptabs" role="group" aria-label="분류">{tabs}</div><ul class="crew" id="crew">{out}</ul>'
            '<script>(function(){var b=document.querySelectorAll(".ptabs button"),l=document.querySelectorAll("#crew>li");'
            '[].forEach.call(b,function(x){x.addEventListener("click",function(){var f=x.dataset.f;'
            '[].forEach.call(b,function(y){y.setAttribute("aria-pressed",y===x)});'
            '[].forEach.call(l,function(i){i.hidden=!(f==="전체"||i.dataset.tags.split(" ").indexOf(f)>-1)})})})})()</script>')


def people_list(items=TEAM):
    return '<ul class="people">' + "".join(
        f'<li>{face(k)}<div><small>{r}</small><b>{n}</b><p>{d}</p></div></li>' for r, k, n, d in items) + "</ul>"


LEAD = '''<div class="lead">
      <img src="img/park.jpg" alt="박세연 대표" width="640" height="800">
      <div>
        <b>박세연</b><span>텐엑스 코칭컨설팅 대표 · 대표 코치</span>
        <p>기업 교육과 코칭, 취업 컨설팅을 23년째 하는 텐엑스 대표입니다.</p>
        <ul class="tags"><li>ICF PCC</li><li>ICF CSS 코칭 수퍼바이저</li><li>KPC</li><li>EMCC Senior Practitioner</li><li>ICF MCS 심사 중</li><li>경희대 코칭사이언스 석사</li><li>2023 서울특별시장 표창</li></ul>
      </div>
    </div>'''

CLIENTS = ["롯데그룹 인재개발원", "포레시아코리아", "현대차 · 기아", "KB국민은행", "한국투자증권", "BGF리테일", "두산에너빌리티",
           "KG에듀원", "서울경제진흥원", "한국산업인력공단", "대전테크노파크", "한세대학교", "충남대학교", "성동구청", "영등포구청"]
CLIENT_HTML = '<div class="clients" aria-label="함께한 기업과 기관">' + "".join(f"<span>{c}</span>" for c in CLIENTS) + "</div>"


LOGOS = [("lotte.png", "롯데"), ("sba.png", "서울경제진흥원"), ("hansei.png", "한세대학교"), ("hyundai.png", "현대자동차"), ("hrdk.png", "한국산업인력공단"), ("cnu.png", "충남대학교"), ("kia.png", "기아"), ("daejeontp.png", "대전테크노파크"), ("khu.png", "경희대학교"), ("kb.png", "KB"), ("sesac.png", "청년취업사관학교 새싹"), ("dhu.png", "대구한의대학교"), ("koreainvestment.png", "한국투자증권"), ("yeongdeungpo.png", "영등포구"), ("bgf.png", "BGF리테일"), ("seocho.png", "서초구"), ("doosan.png", "두산"), ("ytn.png", "YTN"), ("kgeduone.png", "KG에듀원"), ("hightecher.png", "하이테커"), ("seoul.png", "서울특별시 (서울 매력일자리 · 구 뉴딜일자리)"), ("hyundaihmall.png", "현대홈쇼핑"), ("smuniverse.png", "에스엠유니버스")]  # (파일, 이름). img/logos/ 에 있는 공식 로고만 넣는다. 색을 바꾸지 않는다.


SHOTS = [("suwon", "사회복지사 보수교육", "감성코칭을 통한 번아웃 예방과 극복 · 수원시 평생학습관"),
         ("forvia", "포레시아코리아", "책임매니저 리더십 워크숍"),
         ("coaching2", "관리자 코칭 리더십 특강", "제조업 중소기업 관리자 대상"),
         ("hyundai", "현대자동차 · 기아", "2025 교육 현장"),
         ("coaching", "코칭 리더십 특강", "리더가 통제할수록 조직 역량은 줄어든다"),
         ("ideathon", "경희대 NEXUS 의료특화 아이디어톤", "대상 수상")]
SHOTS_TEAM = [("parkms", "박미선 이사", "직무 탐색 강의"), ("lee", "이범석 교수", "코칭 워크숍")]


def shots(items=SHOTS, cls=""):
    return f'<ul class="shots {cls}">' + "".join(
        f'<li><img src="img/field/{f}.jpg" alt="{t} 현장 사진" loading="lazy" width="1200" height="800"><b>{t}</b><span>{d}</span></li>' for f, t, d in items) + "</ul>"


def logo_marquee():
    if not LOGOS:
        return ""
    one = "".join(f'<li><img src="img/logos/{f}" alt="{n}" loading="lazy"></li>' for f, n in LOGOS)
    hid = "".join(f'<li aria-hidden="true"><img src="img/logos/{f}" alt="" loading="lazy"></li>' for f, n in LOGOS)
    return f'<div class="marq" aria-label="함께한 기업과 기관, 학교"><ul>{one}{hid}</ul></div>'


def book_art():
    return ('<div class="covers">'
            '<figure class="won"><div class="seal">2026<br>올해의 코칭 도서<br>최우수상</div><img src="img/book-team.jpg" alt="스스로 움직이는 팀 표지" width="391" height="457"><figcaption>스스로 움직이는 팀 · 곽자향</figcaption></figure>'
            '<figure><img class="flat" src="img/book-field.jpg" alt="현장이 말하게 하라 표지" width="440" height="651"><figcaption>현장이 말하게 하라 · <b>신간</b></figcaption></figure>'
            '</div>')


def scene(key, alt):
    return f'<div class="photo"><img src="{SCENE[key]}" alt="{alt}"></div>' if SCENE.get(key) else ""


# ---------------------------------------------------------------- 홈 (2026.12 링크스타트형 개편: 큰 사진 화면을 차례로 보여 준다)
FACTS = [("2002년부터", "교육 현장 경력", "23년"), ("박세연 대표", "국제코칭연맹 인증", "ICF PCC"),
         ("2026 올해의 코칭 도서", "곽자향 『스스로 움직이는 팀』", "최우수상")]
MISSION = "일하는 사람이 가진 힘을 더 크게 쓰도록 돕습니다."
VISION = "배운 다음 날 바로 쓰이는 교육과 코칭으로, 사람과 조직이 함께 자라는 곳을 늘려 갑니다."
VALUES = [("img/stock/v-field.jpg", "FIELD", "현장에서 시작합니다", "교안은 그 회사의 실제 업무로 새로 만듭니다. 참가자가 매일 하는 일이 곧 실습 과제입니다."),
          ("img/stock/v-together.jpg", "COACHING", "묻고 끝까지 듣습니다", "강사가 정답을 말하는 시간보다 참가자가 생각하고 말하는 시간을 길게 잡습니다. 스스로 찾은 답이 오래 갑니다."),
          ("img/stock/v-action.jpg", "ACTION", "결과물을 남깁니다", "교육이 끝나면 바로 쓸 문서와 도구가 손에 남게 합니다. 배운 내용은 다음 날 업무에서 확인됩니다.")]
BIZ = [("corporate.html", "기업교육", "AI 실무, 리더십, 조직문화. 회사로 찾아가 귀사 업무로 가르칩니다.", "img/field/forvia.jpg"),
       ("coaching.html", "코칭", "코치를 위한 심화 클래스, 멘토 코칭, 수퍼비전, 리더 코칭.", "img/field/coaching2.jpg"),
       ("career.html", "취업 · 커리어", "포트폴리오, 이력서, 면접. 한 사람씩 만나 같이 준비합니다.", "img/scene-camp.jpg"),
       ("make.html", "제작", "회사소개서, 홈페이지, 온라인 강의, 교안. 생각한 것을 현실로 만듭니다.", "img/seocho/collage.jpg"),
       ("lab.html", "TENX LAB", "텐엑스가 직접 만든 AI 서비스. 오늘의 운세부터 자소서 정리까지.", "img/stock/lab-code.jpg")]
CASES = [("https://www.gosiweek.com/article/1065600921179105", "한세대학교 ANCHOR 사업단 · 2026", "장애인복지시설 종사자 AI 보안 교육", "경기도장애인복지시설연합회 회원시설 종사자와 AI 보안, 개인정보 보호를 다뤘습니다. 이용자 정보를 가린 뒤 AI로 문서를 쓰고 결과를 검증하는 실습을 했습니다. 교육 내용 개발과 강의, 실습을 텐엑스가 맡았습니다.", ("기관 · 재직자", "AI 보안 교육"), "img/stock/v-action.jpg"),
         ("inquiry.html?type=ai", "포레시아코리아 · 2026", "직급에 맞춘 AI 실무 교육", "직급별 · 직무 맞춤형으로 설계했습니다. AI 리터러시, 생성형 AI와 보안, 업무 위임, 리서치 스킬 등 현업에 꼭 필요한 내용을 다뤘습니다.", ("기업 · 재직자", "AI 교육"), SCENE["corp"]),
         ("#ask", "대구한의대학교 GLOCAP · 2026", "펫 시장에서 찾은 창업 아이템", "2026 펫페어에 참가한 뒤, 펫 시장을 바탕으로 창업 아이템을 고르고 피치덱까지 만들었습니다.", ("대학 · 공공", "아이디어 · 창업 캠프"), SCENE["camp"]),
         ("make.html#profile", "서초구 로컬혁신기업 · 2026", "로컬혁신기업 브랜드 컨설팅", "아이온컴퍼니, 베리라이트, 벨레나, 제니의작은도서관 등 로컬혁신기업의 브랜드 컨설팅과 포지셔닝, 홍보 마케팅 실전 교육, 회사소개서 제작 대행을 함께했습니다.", ("기업", "브랜드 컨설팅 · 홍보 대행"), "img/seocho/collage.jpg")]
LABS = [("자시골목", "사주 · 운세", "매일 바뀌는 오늘의 운세를 무료로 봅니다. 하루를 시작할 때 가볍게 들러 보세요.", "연결 준비 중", ""),
        ("자소서뚝딱 (가칭)", "취업", "지원 회사와 내 경험을 적으면 자기소개서 초안을 만들어 줍니다.", "오픈 예정", ""),
        ("포폴뚝딱 (가칭)", "취업", "프로젝트를 문제, 내 역할, 과정, 결과 순서로 정리해 포트폴리오 뼈대를 만듭니다.", "오픈 예정", ""),
        ("김원장 앱", "서비스", "곧 소개합니다.", "오픈 예정", ""),
        ("넣기전에", "서비스", "곧 소개합니다.", "오픈 예정", "")]


PRESS = [("2026.12.22", "피앤피뉴스", "AI 보안교육 실무실습, 한세대 앵커사업단 재직자 맞춤형 AI 교육 성료", "교육", "https://www.gosiweek.com/article/1065600921179105"),
         ("2026.12.22", "한스경제", "한세대 앵커사업단, 장애인복지시설 종사자 AI 역량강화 교육", "교육", "https://www.hansbiz.co.kr/news/articleView.html?idxno=897380"),
         ("2026.12.22", "스페셜타임스", "서울·경기 219명 연구, 전문가와 코치가 현장 목소리로 조직 변혁", "도서", "https://www.specialtimes.co.kr/news/articleView.html?idxno=501091"),
         ("2026.12.17", "베리타스알파", "한세대 ANCHOR 사업단 장애인복지시설 종사자 59명 AI 보안 교육.. 연합회와 협약으로 현장실습/취업 연계", "교육", "https://www.veritas-a.com/news/articleView.html?idxno=643866"),
         ("2026.09.29", "스페셜타임스", "코칭 리더십 300명 실증연구 담은 곽자향 저서, 한국코치협회 최우수상", "도서", "https://www.specialtimes.co.kr/news/articleView.html?idxno=468226"),
         ("2026.09.29", "뉴스와이어", "곽자향 ‘스스로 움직이는 팀’, 2026 올해의 코칭 도서상 최우수상 수상", "도서", "https://www.newswire.co.kr/newsRead.php?no=1043453")]  # 기사 제목은 원문 그대로. 새 기사는 맨 위에 넣는다


def press_html():
    return '<ul class="x-press">' + "".join(
        f'<li><a href="{u}" target="_blank" rel="noopener"><time>{d}</time><span class="x-pk">{k}</span><b>{h}</b><small>{o}</small><em aria-hidden="true">↗</em></a></li>'
        for d, o, h, k, u in PRESS) + "</ul>"


def cases_html():
    return "".join(card(h, "", "", by, t, p, [(m[0], ""), (m[1], "")], img=im) for h, by, t, p, m, im in CASES)


def facts_html(cls="x-facts"):
    return f'<ul class="{cls}">' + "".join(f'<li><span><small>{a}</small><b>{b}</b></span><strong>{c}</strong></li>' for a, b, c in FACTS) + "</ul>"


def values_html():
    return '<ul class="x-values">' + "".join(
        f'<li><img src="{im}" alt="" loading="lazy" width="1000" height="667"><div><b><em>{en[0]}</em>{en[1:]}</b><h3>{h}</h3><p>{p}</p></div></li>'
        for im, en, h, p in VALUES) + "</ul>"


def logo_grid():
    return '<ul class="x-logos">' + "".join(f'<li><img src="img/logos/{f}" alt="{n}" loading="lazy"></li>' for f, n in LOGOS) + "</ul>"


def lab_cards():
    return '<ul class="lab-grid">' + "".join(
        f'<li><small>{k}</small><h3>{n}</h3><p>{d}</p><span class="lab-st">{s}</span>'
        + (f'<a class="btn btn-blue" href="{u}" target="_blank" rel="noopener">바로 가기</a>' if u else "") + "</li>"
        for n, k, d, s, u in LABS) + "</ul>"


def build_home():
    # 첫 장은 세로 명함처럼 검정 · 네온 그린 · 흰색 (아임웹 시절 톤, 2026.12 대표 지정). 나머지 두 장은 사진
    motto = ('<span class="x-code">&lt; / &gt;</span><span class="x-m1">YOU</span><span class="x-m2">MUST</span>'
             '<span class="x-m3">UPGRADE</span><span class="x-pace">Your way, Your pace</span>')
    slides = [(None, "TENX Coaching &amp; Consulting", motto, "10배 그 이상의 성장, 텐엑스. 사람과 조직이 스스로 움직이게 돕는 코칭 · 교육 회사입니다."),
              ("img/stock/hero-city.jpg", "기업교육", "배운 다음 날,<br>바로 씁니다", "회사 업무 사례로 새로 짜는 AI · 리더십 교육"),
              ("img/stock/hero-night.jpg", "코칭 · 취업 · 제작", "혼자 하지 않게,<br>한 팀이 함께합니다", "국제 인증 코치와 각 분야 실무자가 끝까지 같이 갑니다")]
    logo = '<img class="x-logo" src="img/logo-on-dark.png" alt="TENX" width="378" height="304">'
    def slide(i, im, k, h, s):
        if im is None:
            return (f'<div class="x-slide x-black"><div class="wrap x-brandrow">{logo}<div class="x-card">'
                    f'<h1 class="x-stack" aria-label="YOU MUST UPGRADE. Your way, Your pace">{h}</h1>'
                    f'<p class="x-sub">{s}</p></div></div></div>')
        return (f'<div class="x-slide" style="background-image:url({im})"><div class="wrap"><p class="x-kick">{k}</p>'
                f'<h2 class="x-h">{h}</h2><p class="x-sub">{s}</p></div></div>')
    sl = "".join(slide(i, *x) for i, x in enumerate(slides))
    quick = "".join(f'<a href="{h}"><b>{t}</b><span>{d.split(".")[0]}</span></a>' for h, t, d, im in BIZ)
    bg = "".join(f'<i style="background-image:url({im})"{" class=\"on\"" if i == 0 else ""}></i>' for i, (h, t, d, im) in enumerate(BIZ))
    tiles = "".join(f'<a href="{h}" data-i="{i}"{" class=\"on\"" if i == 0 else ""}><b>{t}</b><p>{d}</p><span aria-hidden="true">→</span></a>' for i, (h, t, d, im) in enumerate(BIZ))
    body = f'''  <section class="x-hero" aria-roledescription="carousel" aria-label="텐엑스 소개">
    <div class="x-slides" id="xs">{sl}</div>
    <div class="wrap x-ctl" id="xctl"></div>
    <nav class="x-quick" aria-label="서비스 바로 가기"><div class="wrap">{quick}</div></nav>
  </section>

  <section class="x-about" style="background-image:url(img/stock/about-path.jpg)">
    <div class="wrap">
      <div><p class="x-kick">About us</p><h2>텐엑스</h2><p class="x-lead">10배 그 이상의 성장</p>
        <p>TENX라는 이름은 10배(10X) 그 이상의 성장을 뜻합니다. 기업교육, 코칭, 취업 컨설팅, 제작을 하고, 박세연 대표가 2002년부터 교육 현장에서 일해 왔고, 국제 인증 코치와 각 분야 실무자가 함께 가르칩니다.</p>
        <a class="btn btn-ghost" href="company.html">회사 소개 보기</a></div>
      {facts_html()}
    </div>
  </section>

  <section class="x-sec x-ident" id="mission">
    <div class="wrap">
      <p class="x-kick">Company Identity</p><h2>텐엑스가 일하는 방식</h2>
      <dl class="x-mv"><div><dt>미션</dt><dd>{MISSION}</dd></div><div><dt>비전</dt><dd>{VISION}</dd></div></dl>
      {values_html()}
    </div>
  </section>

  <section class="x-biz" id="biz">
    <div class="x-bg" aria-hidden="true">{bg}</div>
    <div class="wrap">
      <p class="x-kick">Core Business</p><h2>텐엑스가 하는 일</h2>
      <p class="x-lead2">교육, 코칭, 취업, 제작, 그리고 직접 만든 AI 서비스까지. 필요한 곳으로 바로 들어가세요.</p>
      <div class="x-tiles" id="xtiles">{tiles}</div>
    </div>
  </section>

  <section class="x-sec" id="now">
    <div class="wrap">
      <div class="x-head2"><div><p class="x-kick">TENX NOW</p><h2>요즘 현장에서 하는 일</h2></div><a href="corporate.html#case">사례 더 보기 →</a></div>
      <div class="cards stack">{cases_html()}</div>
    </div>
  </section>

{rail("free", "무료로 먼저 써 보세요", "부담 없이 시작할 수 있는 것부터 모았습니다.", FREE, ("free.html", "모두 보기"))}
  <section class="x-sec x-with" id="with">
    <div class="wrap">
      <p class="x-kick">With us</p><h2>텐엑스와 함께한 곳</h2>
      <p class="x-lead2">기업과 공공기관, 학교에서 텐엑스를 찾습니다.</p>
      {logo_grid()}
    </div>
  </section>

  <section class="rail wrap" id="people">
    <div class="rail-head"><div><h2>누가 가르치나요?</h2><p>주제마다 그 분야에서 일해 온 사람이 맡습니다.</p></div><a href="people.html">사람들 모두 보기 →</a></div>
    {people_list(TEAM[:4])}
  </section>

  <section class="x-split">
    <a href="https://www.instagram.com/tenxcnc/" target="_blank" rel="noopener" style="background-image:url(img/stock/split-cafe.jpg)"><b>텐엑스 Instagram</b><p>강의 현장과 새 소식을 인스타그램에 올립니다.</p><span>바로 가기 →</span></a>
    <a href="lab.html" style="background-image:url(img/stock/road.jpg)"><b>TENX LAB</b><p>오늘의 운세부터 자소서 정리까지, 텐엑스가 만든 서비스.</p><span>둘러보기 →</span></a>
  </section>
'''
    page("index-v3.html", "텐엑스 코칭컨설팅", "사람과 조직이 스스로 움직이게 돕는 코칭 · 교육 회사. 기업교육, 코칭, 취업 컨설팅, 제작, TENX LAB.", body)


def build_company():
    rows = "".join(f'<li><a href="{h}"><b>{t}</b><span>{d}</span><em>→</em></a></li>' for h, t, d, im in BIZ)
    addr = "경기도 부천시 원미구 석천로 13"
    body = head("", "회사 소개", "현장에서 배우고,<br>현장으로 돌려줍니다", "텐엑스 코칭컨설팅은 기업교육, 코칭, 취업 컨설팅, 제작을 하는 회사입니다. 2002년부터 교육 현장에서 일해 온 박세연 대표가 이끕니다.",
                [("#ask", "문의하기", "btn-blue"), ("people.html", "사람들 보기", "btn-line")])
    body += f'''  <section class="x-sec" id="about">
    <div class="wrap x-two">
      <div><p class="x-kick">About us</p><h2>텐엑스는 이런 회사입니다</h2>
        <p class="x-body">TENX라는 이름은 10배(10X) 그 이상의 성장을 뜻합니다. 모토는 <b class="x-brandtxt">YOU MUST UPGRADE · Your way, Your pace</b>입니다. 각자의 방식과 속도로, 어제보다 한 단계 올라서도록 돕습니다.</p>
        <p class="x-body">회사에서 실제로 하는 일을 가지고 가르칩니다. 교육 전에 참가자를 먼저 파악하고, 교안과 실습 자료를 그 회사 사례로 새로 만듭니다. 코칭은 국제코칭연맹(ICF) 인증 코치들이 맡고, 취업과 제작은 그 분야에서 일해 온 실무자가 맡습니다.</p></div>
      {facts_html("x-facts light")}
    </div>
  </section>
  <section class="x-sec x-ident" id="mission">
    <div class="wrap">
      <p class="x-kick">Mission &amp; Vision</p><h2>미션과 비전</h2>
      <dl class="x-mv"><div><dt>미션</dt><dd>{MISSION}</dd></div><div><dt>비전</dt><dd>{VISION}</dd></div></dl>
      <h3 class="x-h3">핵심 가치</h3>
      {values_html()}
    </div>
  </section>
  <section class="x-sec" id="biz">
    <div class="wrap"><p class="x-kick">Core Business</p><h2>하는 일</h2><ul class="x-rows">{rows}</ul></div>
  </section>
  <section class="x-sec x-with" id="with">
    <div class="wrap"><p class="x-kick">With us</p><h2>함께한 곳</h2><p class="x-lead2">기업과 공공기관, 학교에서 텐엑스를 찾습니다.</p>{logo_grid()}</div>
  </section>
  <section class="x-sec" id="press">
    <div class="wrap"><p class="x-kick">Press</p><h2>언론 보도</h2><p class="x-lead2">텐엑스의 교육과 책을 다룬 기사입니다. 누르면 기사 원문이 새 창으로 열립니다.</p>{press_html()}</div>
  </section>
  <section class="x-sec" id="map">
    <div class="wrap">
      <p class="x-kick">Location</p><h2>오시는 길</h2>
      <div class="cmap">
        <iframe title="텐엑스 코칭컨설팅 위치 지도" src="https://maps.google.com/maps?q={addr}&amp;z=16&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
        <div><h3>텐엑스 코칭컨설팅</h3>
          <dl><dt>주소</dt><dd>경기도 부천시 원미구 석천로 13, 광명빌딩 506호</dd><dt>전화</dt><dd>010-3226-2008 · 0507-1321-2008</dd><dt>이메일</dt><dd>tenxcnc@gmail.com</dd></dl>
          <p class="cmap-btns"><a class="btn btn-line" href="https://map.naver.com/p/search/{addr}" target="_blank" rel="noopener">네이버 지도</a><a class="btn btn-line" href="https://map.kakao.com/?q={addr}" target="_blank" rel="noopener">카카오맵</a></p>
          <p class="note">방문 상담은 미리 연락 주시면 시간을 맞춰 드립니다.</p></div>
      </div>
    </div>
  </section>
'''
    page("company.html", "회사 소개 | 텐엑스 코칭컨설팅", "텐엑스 코칭컨설팅의 미션과 비전, 핵심 가치, 하는 일, 함께한 곳, 언론 보도, 오시는 길.", body, "company.html")


def build_lab():
    body = head("", "TENX LAB", "TENX LAB<br>텐엑스가 만든 AI 서비스", "매일 들러 보는 오늘의 운세부터 자소서, 포트폴리오 정리까지. 텐엑스가 직접 만들고 운영하는 서비스를 모았습니다.",
                [("#ask", "서비스 제작 문의", "btn-blue"), ("make.html", "제작 보기", "btn-line")])
    body += f'''  <section class="x-sec" id="apps">
    <div class="wrap">
      <p class="x-kick">Services</p><h2>서비스 목록</h2>
      <p class="x-lead2">문을 연 서비스부터 차례로 연결합니다. 이름에 (가칭)이 붙은 것은 이름이 바뀔 수 있습니다.</p>
      {lab_cards()}
    </div>
  </section>
  <section class="x-sec x-ident">
    <div class="wrap x-two">
      <div><p class="x-kick">Make with us</p><h2>필요한 서비스가 있다면</h2>
        <p class="x-body">교육 현장에서 반복되는 일을 덜어 주는 도구를 직접 만들어 왔습니다. 회사나 기관에 필요한 작은 앱, 신청 페이지, 업무 자동화도 같이 기획하고 만듭니다.</p>
        <p style="margin-top:22px"><a class="btn btn-blue" href="#ask">제작 문의하기</a></p></div>
      <img class="x-pic" src="img/stock/v-action.jpg" alt="" loading="lazy" width="1000" height="667">
    </div>
  </section>
'''
    page("lab.html", "TENX LAB | 텐엑스 코칭컨설팅", "텐엑스가 만든 AI 서비스 모음. 자시골목 오늘의 운세, 자소서뚝딱, 포폴뚝딱.", body, "lab.html")


# 분야별 헤더 사진 (참가자 얼굴은 흐림 처리된 파일만 쓴다)
HEAD_IMG = {"기업교육": ("img/field/forvia.jpg", "center 35%"), "코칭": ("img/field/coaching2.jpg", "center 30%"),
            "취업 · 커리어": ("img/scene-camp.jpg", "center 40%"), "제작": ("img/seocho/collage.jpg", "center"),
            "사람들": ("img/field/suwon.jpg", "center 30%"), "도서": ("img/hdr-books.jpg", "70% center"), "무료 자료": ("img/hdr-free.jpg", "center"),
            "교육 문의": ("img/scene-corp.jpg", "center 40%"),
            "회사 소개": ("img/stock/biz-office.jpg", "center"), "TENX LAB": ("img/stock/lab-code.jpg", "center 30%")}


def head(tone, crumb, h1, p, btns):
    img = HEAD_IMG.get(crumb)
    b = "".join(f'<a class="btn {c if not (img and c == "btn-line") else "btn-ghost"}" href="{h}">{t}</a>' for h, t, c in btns)
    if img:
        return (f'  <section class="page-head ph-hero" style="background-image:url({img[0]});background-position:{img[1]}"><div class="wrap">'
                f'<p class="crumb"><a href="index-v3.html">홈</a> › <b>{crumb}</b></p>'
                f'<h1>{h1.replace("<br>", "<br><em>", 1) + ("</em>" if "<br>" in h1 else "")}</h1><p>{p}</p><div class="btns">{b}</div></div></section>\n')
    return (f'  <section class="page-head {tone}"><div class="wrap"><p class="crumb"><a href="index-v3.html">홈</a> › {crumb}</p>'
            f'<h1>{h1}</h1><p>{p}</p><div class="btns">{b}</div></div></section>\n')


# ---------------------------------------------------------------- 기업교육
def build_corporate():
    body = head("sky", "기업교육", "회사로 찾아가서,<br>귀사 업무로 가르칩니다", "기성 과정을 그대로 가져오지 않습니다. 사전 설문으로 참가자를 먼저 파악하고 교안과 실습 자료를 새로 만듭니다.",
                [("inquiry.html?type=ai", "AI 교육 문의하기", "btn-blue"), ("inquiry.html?type=biz", "기업교육 문의하기", "btn-line")])
    body += rail("ai", "배운 그날부터 업무에 쓰는 AI 교육", "강의는 짧게, 직접 해 보는 시간은 길게 잡습니다.", CORP[:4], ("inquiry.html?type=ai", "AI 교육 문의"))
    body += rail("lead", "팀장과 신입사원을 위한 과정", "리더십, 소통, 조직문화, 온보딩을 다룹니다.", CORP[4:], ("inquiry.html?type=biz", "기업교육 문의"))
    body += f'''  <section class="rail wrap" id="how">
    <div class="rail-head"><div><h2>교육은 어떻게 진행되나요?</h2><p>문의부터 결과 보고까지 네 단계입니다.</p></div></div>
    <ol class="steps">
      <li><b>진단</b><p>사전 설문과 담당자 인터뷰로 참가자의 직무와 지금 겪는 과제를 파악합니다.</p></li>
      <li><b>설계</b><p>귀사 업무 사례를 넣어 커리큘럼과 교안, 실습 자료를 새로 만듭니다.</p></li>
      <li><b>실습</b><p>차시마다 이메일, 엑셀 표, 보고서 같은 결과물을 하나씩 완성합니다. 보안을 위해 연습용 데이터를 씁니다.</p></li>
      <li><b>결과 보고</b><p>교육 전후 설문을 비교한 보고서로 변화를 확인하고 다음 단계를 제안합니다.</p></li>
    </ol>
  </section>
  <section class="rail wrap" id="case">
    <div class="rail-head"><div><h2>TENX NOW</h2><p>요즘 텐엑스가 현장에서 하고 있는 일입니다.</p></div></div>
    <div class="cards stack">{cases_html()}
    </div>
  </section>
'''
    page("corporate.html", "기업교육 | 텐엑스 코칭컨설팅", "회사로 찾아가는 AI 실무 교육과 리더십 · 조직문화 과정. 귀사 업무 사례로 교안을 새로 만듭니다.", body, "corporate.html")


# ---------------------------------------------------------------- 코칭
def build_coaching():
    body = head("lav", "코칭", "코치가 코치에게 배우는<br>심화 클래스", "자격을 준비하는 분, 이미 활동하는 분 모두를 위한 과정을 이범석 교수와 함께 준비하고 있습니다. 리더를 위한 1:1 코칭은 지금 신청할 수 있습니다.",
                [("#ask", "오픈 알림 신청하기", "btn-blue"), ("certification.html", "코칭 자격 · NLP 안내", "btn-line")])
    body += '''  <div class="tabs wrap" id="tabs" role="tablist" aria-label="코칭 프로그램">
    <button type="button" role="tab" data-t="class" aria-selected="true">곧 열리는 클래스</button>
    <button type="button" role="tab" data-t="one" aria-selected="false">지금 신청할 수 있는 코칭</button>
    <button type="button" role="tab" data-t="ladder" aria-selected="false">여는 순서</button>
  </div>
'''
    body += rail("class", "코치를 위한 심화 클래스", "제목과 일정, 시간, 가격은 준비 중이며 바뀔 수 있습니다.", COACH[:3], ("#ask", "오픈 알림 신청"), "c3")
    body += f'''  <section class="rail wrap" id="ladder">
    <div class="rail-head"><div><h2>어떤 순서로 열리나요?</h2><p>부담 없는 것부터 차례로 엽니다.</p></div></div>
    <ol class="steps">
      <li><b>입문 강의</b><p>30~40분짜리 짧은 강의를 무료 또는 990원으로 먼저 올립니다.</p></li>
      <li><b>무료 라이브 특강</b><p>본 과정을 열기 전에 실시간 특강으로 내용을 먼저 공개합니다.</p></li>
      <li><b>심화 클래스</b><p>핵심 역량, 멘토 코칭, 수퍼비전을 주제별 과정으로 엽니다.</p></li>
      <li><b>1:1 · 소그룹</b><p>녹음 피드백과 사례 수퍼비전은 적은 인원으로 진행합니다.</p></li>
    </ol>
  </section>
  <section class="rail wrap" id="one">
    <div class="rail-head"><div><h2>지금 신청할 수 있는 코칭</h2><p>상담 후 일정과 횟수를 정합니다.</p></div><a href="#ask">코칭 문의 →</a></div>
    <div class="two">
      <div class="box"><small>리더 · 경영자</small><b>리더십 · 비즈니스 코칭</b><p>CEO, 임원, 팀장, 예비 창업자가 스스로 답을 찾도록 돕는 일대일 코칭입니다. 리더십과 멘탈 관리를 함께 다룹니다.</p></div>
      <div class="box"><small>마음 관리</small><b>회복탄력성 · 스트레스 관리</b><p>회복탄력성 검사(KRQ-53)로 지금 상태를 확인하고 색채심리 진단과 코칭으로 이어 갑니다.</p></div>
      <a class="box" href="certification.html"><small>코치 준비생</small><b>코칭 자격 · NLP 과정 →</b><p>한국코치협회 KAC · KPC · KSC, ICF, EMCC 자격과 NLP 과정 요건을 보고 바로 문의할 수 있습니다.</p></a>
      <div class="box"><small>코치</small><b>멘토 코칭 · 코칭 수퍼비전</b><p>ICF Level 2 과정에서 강사 겸 멘토 코치로 활동해 온 경험으로 진행합니다.</p></div>
    </div>
  </section>
  <section class="rail wrap" id="coaches">
    <div class="rail-head"><div><h2>함께하는 코치</h2></div><a href="people.html">사람들 모두 보기 →</a></div>
    {people_list([t for t in TEAM if t[1] in ("이범석", "김영헌", "곽자향", "정선미")])}
  </section>
'''
    page("coaching.html", "코칭 | 텐엑스 코칭컨설팅", "코치를 위한 심화 클래스와 리더를 위한 1:1 코칭. ICF PCC, EMCC Senior Practitioner 코치가 진행합니다.", body, "coaching.html")


# ---------------------------------------------------------------- 취업 · 커리어
def build_career():
    art = scene("career", "취업 컨설팅 현장")
    body = head("mint", "취업 · 커리어", "열심히 한 프로젝트,<br>포트폴리오에서 보이게 만듭니다", "IT 직무 취업과 전환을 준비하는 분을 한 사람씩 만납니다. 2022년부터 서울경제진흥원 청년취업사관학교에서 SW · DT · AI 과정 전담 컨설턴트로 일하고 있습니다.",
                [("career-inquiry.html", "취업 코칭 문의하기", "btn-blue"), ("#portfolio", "포트폴리오 컨설팅 보기", "btn-line")])
    body += f'''  <section class="rail wrap" id="portfolio">
    <div class="rail-head"><div><h2>포트폴리오 컨설팅</h2><p>가장 많이 찾는 서비스입니다. 개발, 데이터, AI 서비스 기획, 마케팅 직무를 주로 봅니다.</p></div></div>
    <div class="two">
      <div>
        <ul class="checks">
          <li>프로젝트를 문제, 내 역할, 과정, 결과 순서로 다시 정리합니다</li>
          <li>지원 직무와 공고에 맞춰 앞에 둘 내용을 고릅니다</li>
          <li>이력서 · 자기소개서와 내용이 이어지는지 봅니다</li>
          <li>포트폴리오를 바탕으로 나올 면접 질문에 대비합니다</li>
        </ul>
      </div>
      {art or '<div class="box"><small>이런 분께 맞습니다</small><b>부트캠프를 마쳤는데 서류에서 자꾸 떨어져요</b><p>프로젝트는 했는데 무엇을 했는지 한눈에 안 보이는 경우가 많습니다. 이미 한 일을 채용 담당자가 읽는 순서로 다시 놓습니다.</p></div>'}
    </div>
  </section>
'''
    body += rail("consult", "함께 준비할 수 있는 것", "필요한 것만 골라서 신청할 수 있습니다.", CAREER, ("career-inquiry.html", "취업 코칭 문의"))
    body += '''  <section class="rail wrap" id="how">
    <div class="rail-head"><div><h2>컨설팅은 어떻게 진행되나요?</h2></div></div>
    <ol class="steps">
      <li><b>자료 보내기</b><p>지금 가진 포트폴리오와 이력서, 지원하려는 공고를 보내 주세요.</p></li>
      <li><b>1:1 상담</b><p>무엇을 앞에 두고 무엇을 뺄지 함께 정합니다.</p></li>
      <li><b>고쳐 쓰기</b><p>고친 내용을 다시 보내 주시면 한 번 더 봅니다.</p></li>
      <li><b>면접 대비</b><p>포트폴리오에서 나올 질문으로 모의 면접을 합니다.</p></li>
    </ol>
  </section>
  <section class="band">
    <div class="wrap">
      <h2>어디에서 취업 준비생을 만났나요?</h2>
      <p class="sub">2026년 12월 기준.</p>
      <ul class="facts">
        <li><b>청년취업사관학교<br><i>금천 1~6기 · 성북 1~5기</i></b><p>SW · DT · AI 과정 전담 코칭과 컨설팅. AI Agent, 풀스택, 안드로이드, 클라우드, 디지털 마케터 과정 등.</p></li>
        <li><b>헬스케어 서비스기획자 부트캠프<br><i>교육생 150명 1:1</i></b><p>성북캠퍼스 AI 융합 과정에서 특강과 1:1 컨설팅, 프로젝트 코칭을 맡았습니다.</p></li>
        <li><b>K-디지털 트레이닝<br><i>데이터 분석 과정 전담</i></b><p>빅데이터 분석가, 오라클 데이터 분석가 양성과정 전담 컨설턴트로 일했습니다.</p></li>
      </ul>
    </div>
  </section>
  <section class="rail wrap" id="org">
    <div class="rail-head"><div><h2>기관 · 대학 담당자라면</h2><p>집단 프로그램과 특강으로도 진행합니다.</p></div><a href="#ask">프로그램 문의 →</a></div>
    <div class="two">
      <div class="box"><small>대학 · 일자리센터</small><b>청년 · 중장년 취업 지원 프로그램</b><p>자기 이해, 기업 분석, 구직 기술을 다루는 집단 프로그램과 전직 지원 교육. 서울시 뉴딜일자리, 국방전직교육원, 고용복지+센터에서 진행했습니다.</p></div>
      <div class="box"><small>채용 기관</small><b>채용 면접 · 평가위원</b><p>공기업과 공공기관 채용에 외부 면접위원으로 참여합니다. NCS 활용 면접관, 채용분석관, 서류전형 평가사정관.</p></div>
    </div>
  </section>
'''
    page("career.html", "취업 · 커리어 | 텐엑스 코칭컨설팅", "1:1 포트폴리오 컨설팅과 IT 직무 커리어 컨설팅. 청년취업사관학교 전담 컨설턴트가 한 사람씩 봅니다.", body, "career.html")


# ---------------------------------------------------------------- 제작
def build_make():
    W = [("생활용품 · 공간디자인", "㈜큐빅미터", "30년의 경험으로 공간과 생활을 디자인합니다"), ("조명 · 가구", "㈜베리라이트", "조명 하나로 저녁이 달라집니다"),
         ("업사이클 주얼리", "셸링주얼리", "버려지던 조개껍데기로 주얼리를 만듭니다"), ("공간 스타일링", "신색애홈스타일링", "집은 삶의 감각을 다시 배우는 가장 사적인 살롱입니다"),
         ("베이커리 카페", "벨레나", "벨레나와 함께한 한 시간이 당신에게 힐링이 됩니다"), ("공익 영어교육", "제니의 작은 도서관", "돈 들이지 않아도 영어를 잘할 수 있습니다"),
         ("청소년 · 환경교육", "뱅카 사회적협동조합", "청소년들이 사는 동네에서 청소년들의 꿈을 찾습니다"), ("화훼 · 플랜테리어", "그레이스가든", "생기를 잃은 공간을 다시 살아나는 공간으로"),
         ("크루즈 여행", "크루즈더베스트", "매일 아침 다른 나라에서 시작합니다"), ("피아노 교육", "라라음악교습소", "피아노를 잘 치는 것을 넘어, 음악을 오래 사랑하도록")]
    works = '<ol class="pf">' + "".join(
        f'<li><button type="button" class="pf-btn" data-title="{b}" data-pages="{",".join(f"img/seocho/{i:02d}-{k}.jpg" for k in range(1, 5))}" aria-label="{b} 소개서 미리보기">'
        f'<img src="img/seocho/{i:02d}-1.jpg" alt="{b} 회사소개서 표지" width="546" height="766" loading="lazy"><span>미리보기</span></button>'
        f'<small>{a}</small><b>{b}</b></li>' for i, (a, b, c) in enumerate(W, 1)) + "</ol>"
    body = head("peach", "제작", "MAKE IT REAL<br>생각한 것을 현실로 만듭니다", "개인, 기업, 기관이 원하는 것이 있으면 무엇이든 만듭니다. 회사소개서, 홈페이지, 온라인 강의, 교안까지 기획과 글, 디자인을 한 번에 맡습니다.",
                [("#ask", "제작 문의하기", "btn-blue")])
    body += rail("kinds", "만드는 것", "필요한 것만 맡기셔도 됩니다.", MAKE, ("#ask", "제작 문의"))
    body += f'''  <section class="rail wrap" id="profile">
    <div class="rail-head"><div><h2>PORTFOLIO</h2><p><b class="pf-group">서초구 로컬혁신기업 브랜드 컨설팅</b>2026 서초구 양성평등기금 사업 · 주관 (사)여성리더네트워크 WEB · 브랜드 컨설팅과 소개서 제작 텐엑스</p></div></div>
    {works}
    <p class="note">대표를 한 분씩 만나 브랜드 방향과 포지셔닝을 같이 정하고, 홍보 마케팅 실전 교육을 했습니다. 업체마다 12쪽 소개서를 만들어 한 권의 책자로 묶었습니다. 표지를 누르면 네 쪽을 미리 볼 수 있습니다.</p>
    <dialog class="viewer" id="viewer" aria-label="소개서 미리보기">
      <div class="vw-top"><b id="vwTitle"></b><span id="vwNum"></span><button type="button" id="vwClose" aria-label="닫기">닫기</button></div>
      <div class="vw-body"><button type="button" class="vw-nav" id="vwPrev" aria-label="이전 쪽">‹</button><img id="vwImg" alt="" src="img/seocho/01-1.jpg"><button type="button" class="vw-nav" id="vwNext" aria-label="다음 쪽">›</button></div>
    </dialog>
  </section>
  <section class="rail wrap" id="web">
    <div class="rail-head"><div><h2>그 밖에 만든 것</h2></div></div>
    <ul class="list">
      <li id="vod"><time>이러닝</time><b>KG에듀원</b><span>재직자 AI 이러닝 30차시. 기획, 원고, 교안, 촬영, 평가 문항</span></li>
      <li><time>VOD</time><b>대전테크노파크</b><span>Gemini AI 활용 10차시</span></li>
      <li id="book"><time>교안</time><b>롯데그룹 인재개발원 · 포레시아코리아</b><span>GL 과정 교안, 워크숍 교보재 묶음</span></li>
      <li><time>교재</time><b>소공인 브랜딩 교재 · 의사소통 협업 도서</b><span>기획안부터 원고 집필, 편집</span></li>
      <li><time>방송</time><b>한국직업방송 · YTN</b><span>「열려라 성공취업」 전문 패널, 특집 다큐멘터리 현장 전문가</span></li>
    </ul>
  </section>
'''
    page("make.html", "제작 | 텐엑스 코칭컨설팅", "회사소개서, 홈페이지, 이러닝 콘텐츠, 교안 제작. 인터뷰부터 디자인까지 맡습니다.", body, "make.html")


# ---------------------------------------------------------------- 교육 문의 (한 페이지)
def build_inquiry():
    def opts(xs): return "".join(f"<option>{x}</option>" for x in xs)
    def chips(kind, xs): return "".join(f'<label class="chip" data-k="{kind}"><input type="checkbox" value="{x}"><span>{x}</span></label>' for x in xs)
    body = head("sky", "교육 문의", "교육 문의서를<br>남겨 주세요", "작성해 주시면 영업일 기준 1일 안에 박세연 코치가 연락드립니다. 전화나 이메일이 편하시면 아래 연락처로 주셔도 됩니다.", [])
    body += f"""  <section class="rail wrap inq" id="form">
    <div class="inq-grid">
      <form id="inq" novalidate>
        <fieldset class="seg"><legend>어떤 교육이 필요하신가요?</legend>
          <label><input type="radio" name="type" value="ai" checked><span><b>AI 교육</b>기초, 업무 생산성, 부서별 맞춤</span></label>
          <label><input type="radio" name="type" value="biz"><span><b>리더십 · 코칭</b>팀장 코칭, 소통 · 협업, 조직문화</span></label>
        </fieldset>
        <div class="f2">
          <p class="fld"><label for="company">회사명 <i>필수</i></label><input id="company" type="text" autocomplete="organization" placeholder="(주)회사명" required><small class="err">회사명을 입력해 주세요</small></p>
          <p class="fld"><label for="name">성함 <i>필수</i></label><input id="name" type="text" autocomplete="name" placeholder="홍길동" required><small class="err">성함을 입력해 주세요</small></p>
          <p class="fld"><label for="phone">연락처 <i>필수</i></label><input id="phone" type="tel" autocomplete="tel" placeholder="010-0000-0000" required><small class="err">연락처를 입력해 주세요</small></p>
          <p class="fld"><label for="email">이메일 <i>필수</i></label><input id="email" type="email" autocomplete="email" placeholder="company@email.com" required><small class="err">이메일 주소를 확인해 주세요</small></p>
          <p class="fld"><label for="position">직함 · 부서</label><input id="position" type="text" placeholder="예) 인사팀장, 교육 담당자"></p>
          <p class="fld"><label for="headcount">예상 교육 인원 <i>필수</i></label><select id="headcount" required><option value="">선택해 주세요</option>{opts(["10명 미만", "10~29명", "30~49명", "50~99명", "100명 이상"])}</select><small class="err">교육 인원을 선택해 주세요</small></p>
        </div>
        <div class="fld" id="f-course"><span class="lb">희망 교육 과정 <em>여러 개 고를 수 있습니다</em></span>
          <div class="chips">{chips("ai", ["AI 기초과정", "AI활용 업무 생산성 향상", "부서별 맞춤 AI"])}{chips("biz", ["리더십 역량강화", "팀장/관리자 코칭", "소통·협업 강화", "조직문화 활성화", "심리적 안전감", "번아웃 예방", "성과관리·피드백", "NLP 커뮤니케이션"])}</div>
          <small class="err">교육 과정을 하나 이상 골라 주세요</small></div>
        <div class="f2">
          <p class="fld only-biz"><label for="target">교육 대상</label><select id="target"><option value="">선택해 주세요</option>{opts(["전체 임직원", "팀장/관리자급", "임원급", "신입/주니어", "특정 부서", "협의 필요"])}</select></p>
          <p class="fld"><label for="method">희망 교육 방식</label><select id="method"><option value="">선택해 주세요</option>{opts(["집합교육 (오프라인)", "온라인 라이브", "혼합형 (블렌디드)", "워크숍 형태", "미정 / 협의"])}</select></p>
          <p class="fld"><label for="schedule">희망 교육 일정</label><input id="schedule" type="text" placeholder="예) 2027년 3월, 협의 가능"></p>
          <p class="fld only-biz"><label for="budget">예산 규모</label><select id="budget"><option value="">미정 / 협의</option>{opts(["100만원 미만", "100~300만원", "300~500만원", "500만원 이상"])}</select></p>
        </div>
        <p class="fld"><label for="message">문의 내용</label><textarea id="message" rows="5" placeholder="교육 목적, 조직의 고민, 특별히 요청하실 내용을 편하게 적어 주세요"></textarea></p>
        <div class="consent"><b>개인정보 수집 및 이용 안내</b><p>수집 항목: 회사명, 성함, 연락처, 이메일 · 수집 목적: 교육 상담 및 제안서 발송 · 보유 기간: 문의 처리 완료 후 1년 · 제3자 미제공 · <a href="privacy.html">개인정보처리방침 전문 보기</a></p></div>
        <div class="fld" id="f-privacy"><label class="ck"><input type="checkbox" id="privacy"> 개인정보 수집 및 이용에 동의합니다 <i>필수</i></label><small class="err">필수 동의 항목입니다</small></div>
        <label class="ck"><input type="checkbox" id="marketing"> 교육 프로그램 안내와 세미나 소식을 이메일로 받겠습니다 (선택)</label>
        <button class="btn btn-blue" id="send" type="submit">문의 보내기</button>
        <p class="fail" id="fail" hidden>전송하지 못했습니다. 잠시 뒤 다시 시도하시거나 010-3226-2008로 연락해 주세요.</p>
      </form>
      <div class="done" id="done" hidden tabindex="-1"><h2>문의를 보냈습니다</h2><p>박세연 코치가 영업일 기준 1일 안에 연락드리겠습니다. 급하시면 <a href="tel:01032262008">010-3226-2008</a>로 전화해 주세요.</p><a class="btn btn-line" href="index-v3.html">홈으로 돌아가기</a></div>
      <aside class="inq-side">
        <div><h3>문의하면 이렇게 진행됩니다</h3><ol><li><b>문의 접수</b>문의서를 보내 주십니다</li><li><b>담당자 연락</b>영업일 기준 1일 안에</li><li><b>사전 확인</b>조직 상황과 목표를 듣습니다</li><li><b>제안서 발송</b>커리큘럼과 견적 안내</li><li><b>교육 확정</b>계약 후 진행</li></ol></div>
        <div><h3>직접 연락하기</h3><p>담당 박세연 코치 (ICF PCC)</p><p><a href="tel:01032262008">010-3226-2008</a></p><p><a href="mailto:tenxcnc@gmail.com">tenxcnc@gmail.com</a></p></div>
      </aside>
    </div>
  </section>
  <script>
  (function(){{
    var f=document.getElementById('inq'),q=new URLSearchParams(location.search).get('type');
    function type(){{return f.querySelector('input[name=type]:checked').value}}
    function sync(){{var t=type();
      [].forEach.call(f.querySelectorAll('.chip'),function(c){{var on=c.dataset.k===t;c.hidden=!on;if(!on)c.querySelector('input').checked=false}});
      [].forEach.call(f.querySelectorAll('.only-biz'),function(e){{e.hidden=t!=='biz'}})}}
    if(q==='biz')f.querySelector('input[value=biz]').checked=true;
    [].forEach.call(f.querySelectorAll('input[name=type]'),function(r){{r.addEventListener('change',sync)}});sync();
    function v(id){{return document.getElementById(id).value.trim()}}
    function mark(el,bad){{el.classList.toggle('bad',bad);return bad}}
    f.addEventListener('input',function(e){{var b=e.target.closest('.bad');if(b)b.classList.remove('bad')}});
    f.addEventListener('change',function(e){{var b=e.target.closest('.bad');if(b)b.classList.remove('bad')}});
    f.addEventListener('submit',function(e){{e.preventDefault();var bad=false,t=type();
      ['company','name','phone','email','headcount'].forEach(function(id){{var x=v(id),no=!x||(id==='email'&&!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(x));if(mark(document.getElementById(id).closest('.fld'),no))bad=true}});
      var cs=[].map.call(f.querySelectorAll('.chip input:checked'),function(i){{return i.value}});
      if(mark(document.getElementById('f-course'),t==='ai'&&!cs.length))bad=true;
      if(mark(document.getElementById('f-privacy'),!document.getElementById('privacy').checked))bad=true;
      if(bad){{var first=f.querySelector('.bad');first.scrollIntoView({{block:'center'}});var i=first.querySelector('input,select');if(i)i.focus();return}}
      var d={{type:t==='ai'?'AI 교육':'기업교육',company:v('company'),name:v('name'),phone:v('phone'),email:v('email'),position:v('position'),headcount:v('headcount'),courses:cs.join(', '),schedule:v('schedule'),method:v('method'),message:v('message'),marketing:document.getElementById('marketing').checked?'동의':'미동의',timestamp:new Date().toLocaleString('ko-KR')}};
      if(t==='biz'){{d.target=v('target');d.budget=v('budget')}}
      var b=document.getElementById('send'),fail=document.getElementById('fail');b.disabled=true;b.textContent='보내는 중…';fail.hidden=true;
      fetch('https://script.google.com/macros/s/AKfycbxA_dm77ZgPB2rtZ927a9-bOTX6EAyE_1eGX5wtzBqLB0YdhTe8x-upqI_h3uhveXia/exec',{{method:'POST',mode:'no-cors',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}})
        .then(function(){{f.hidden=true;var dn=document.getElementById('done');dn.hidden=false;dn.focus();dn.scrollIntoView({{block:'center'}})}})
        .catch(function(){{b.disabled=false;b.textContent='문의 보내기';fail.hidden=false}});
    }});
  }})();
  </script>
"""
    page("inquiry.html", "교육 문의 | 텐엑스 코칭컨설팅", "AI 교육, 리더십 · 코칭 과정 문의서. 영업일 기준 1일 안에 연락드립니다.", body, "corporate.html")



# ---------------------------------------------------------------- 취업 코칭 문의 (개인용, 2026.12)
def build_career_inquiry():
    def opts(xs): return "".join(f"<option>{x}</option>" for x in xs)
    def chips(xs): return "".join(f'<label class="chip"><input type="checkbox" value="{x}"><span>{x}</span></label>' for x in xs)
    body = head("mint", "취업 코칭 문의", "취업 코칭 문의서를<br>남겨 주세요", "지금 상황과 필요한 도움을 적어 주시면 영업일 기준 1일 안에 연락드립니다. 처음 상담에서 무엇부터 준비할지 같이 정합니다.", [])
    body += f"""  <section class="rail wrap inq" id="form">
    <div class="inq-grid">
      <form id="cinq" novalidate>
        <div class="f2">
          <p class="fld"><label for="name">성함 <i>필수</i></label><input id="name" type="text" autocomplete="name" placeholder="홍길동" required><small class="err">성함을 입력해 주세요</small></p>
          <p class="fld"><label for="phone">연락처 <i>필수</i></label><input id="phone" type="tel" autocomplete="tel" placeholder="010-0000-0000" required><small class="err">연락처를 입력해 주세요</small></p>
          <p class="fld"><label for="email">이메일 <i>필수</i></label><input id="email" type="email" autocomplete="email" placeholder="name@email.com" required><small class="err">이메일 주소를 확인해 주세요</small></p>
          <p class="fld"><label for="status">지금 상황 <i>필수</i></label><select id="status" required><option value="">선택해 주세요</option>{opts(["대학 재학", "졸업 · 구직 중", "재직 중 · 이직 준비", "경력 단절 후 재취업", "기타"])}</select><small class="err">지금 상황을 선택해 주세요</small></p>
          <p class="fld"><label for="field">희망 분야 · 직무</label><input id="field" type="text" placeholder="예) 공공기관 사무직, IT 기획, 디자인"></p>
          <p class="fld"><label for="deadline">지원 일정</label><input id="deadline" type="text" placeholder="예) 3월 공채 서류 마감, 면접 다음 주"></p>
        </div>
        <div class="fld" id="f-help"><span class="lb">필요한 도움 <em>여러 개 고를 수 있습니다</em></span>
          <div class="chips">{chips(["진로 · 직무 탐색", "이력서 · 자기소개서", "포트폴리오", "면접 컨설팅", "공공기관 · 공기업 면접", "이직 · 커리어 전환"])}</div>
          <small class="err">필요한 도움을 하나 이상 골라 주세요</small></div>
        <div class="f2">
          <p class="fld"><label for="method">희망 방식</label><select id="method"><option value="">선택해 주세요</option>{opts(["대면 (부천)", "온라인 (화상)", "상관없음"])}</select></p>
          <p class="fld"><label for="time">연락 받기 편한 시간</label><input id="time" type="text" placeholder="예) 평일 오후 6시 이후"></p>
        </div>
        <p class="fld"><label for="message">더 알려 주실 내용</label><textarea id="message" rows="5" placeholder="지금 막혀 있는 부분, 준비해 둔 자료, 궁금한 점을 편하게 적어 주세요"></textarea></p>
        <div class="consent"><b>개인정보 수집 및 이용 안내</b><p>수집 항목: 성함, 연락처, 이메일, 지금 상황 · 수집 목적: 취업 코칭 상담과 회신 · 보유 기간: 상담 완료 후 1년 · 제3자 미제공 · <a href="privacy.html">개인정보처리방침 전문 보기</a></p></div>
        <div class="fld" id="f-privacy"><label class="ck"><input type="checkbox" id="privacy"> 개인정보 수집 및 이용에 동의합니다 <i>필수</i></label><small class="err">필수 동의 항목입니다</small></div>
        <button class="btn btn-blue" id="send" type="submit">문의 보내기</button>
        <p class="fail" id="fail" hidden>전송하지 못했습니다. 잠시 뒤 다시 시도하시거나 010-3226-2008로 연락해 주세요.</p>
      </form>
      <div class="done" id="done" hidden tabindex="-1"><h2>문의를 보냈습니다</h2><p>영업일 기준 1일 안에 연락드리겠습니다. 급하시면 <a href="tel:01032262008">010-3226-2008</a>로 전화해 주세요.</p><a class="btn btn-line" href="career.html">취업 · 커리어 페이지로</a></div>
      <aside class="inq-side">
        <div><h3>문의하면 이렇게 진행됩니다</h3><ol><li><b>문의 접수</b>문의서를 보내 주십니다</li><li><b>연락</b>영업일 기준 1일 안에</li><li><b>첫 상담</b>지금 상황과 일정을 듣습니다</li><li><b>준비 계획</b>무엇부터 할지 정합니다</li><li><b>코칭 진행</b>서류, 포트폴리오, 면접</li></ol></div>
        <div><h3>직접 연락하기</h3><p>담당 박세연 코치 (ICF PCC)</p><p><a href="tel:01032262008">010-3226-2008</a></p><p><a href="mailto:tenxcnc@gmail.com">tenxcnc@gmail.com</a></p></div>
      </aside>
    </div>
  </section>
  <script>
  (function(){{
    var f=document.getElementById('cinq');
    function v(id){{return document.getElementById(id).value.trim()}}
    function mark(el,bad){{el.classList.toggle('bad',bad);return bad}}
    ['input','change'].forEach(function(ev){{f.addEventListener(ev,function(e){{var b=e.target.closest('.bad');if(b)b.classList.remove('bad')}})}});
    f.addEventListener('submit',function(e){{e.preventDefault();var bad=false;
      ['name','phone','email','status'].forEach(function(id){{var x=v(id),no=!x||(id==='email'&&!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(x));if(mark(document.getElementById(id).closest('.fld'),no))bad=true}});
      var hs=[].map.call(f.querySelectorAll('.chip input:checked'),function(i){{return i.value}});
      if(mark(document.getElementById('f-help'),!hs.length))bad=true;
      if(mark(document.getElementById('f-privacy'),!document.getElementById('privacy').checked))bad=true;
      if(bad){{var first=f.querySelector('.bad');first.scrollIntoView({{block:'center'}});var i=first.querySelector('input,select');if(i)i.focus();return}}
      var info='[취업 코칭] 상황: '+v('status')+' / 희망 분야: '+(v('field')||'-')+' / 지원 일정: '+(v('deadline')||'-')+' / 연락 시간: '+(v('time')||'-');
      var d={{type:'취업 코칭',company:'개인 (취업 코칭)',name:v('name'),phone:v('phone'),email:v('email'),position:v('status'),headcount:'1명',courses:hs.join(', '),schedule:v('deadline'),method:v('method'),
        message:info+(v('message')?'\\n'+v('message'):''),status:v('status'),field:v('field'),contact_time:v('time'),marketing:'미동의',timestamp:new Date().toLocaleString('ko-KR')}};
      var b=document.getElementById('send'),fail=document.getElementById('fail');b.disabled=true;b.textContent='보내는 중…';fail.hidden=true;
      fetch('https://script.google.com/macros/s/AKfycbxA_dm77ZgPB2rtZ927a9-bOTX6EAyE_1eGX5wtzBqLB0YdhTe8x-upqI_h3uhveXia/exec',{{method:'POST',mode:'no-cors',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}})
        .then(function(){{f.hidden=true;var dn=document.getElementById('done');dn.hidden=false;dn.focus();dn.scrollIntoView({{block:'center'}})}})
        .catch(function(){{b.disabled=false;b.textContent='문의 보내기';fail.hidden=false}});
    }});
  }})();
  </script>
"""
    page("career-inquiry.html", "취업 코칭 문의 | 텐엑스 코칭컨설팅", "이력서 · 자기소개서, 포트폴리오, 면접 컨설팅 등 개인 취업 코칭 문의서. 영업일 기준 1일 안에 연락드립니다.", body, "career.html")


# ---------------------------------------------------------------- 코칭 자격 · NLP 안내와 문의 (2026.12, 각 기관 공식 홈페이지 기준)
CERT_CHECKED = "2026년 12월"
KCA_URL = "https://www.kcoach.or.kr/cms/FrCon/index.do?MENU_ID=290&CONTENTS_NO=1"
CERTS = [
    ("kca", "한국코치협회", "Korea Coach Association", "국내 코칭 현장에서 가장 많이 쓰는 인증코치 자격입니다. 서류, 온라인 필기, 전화 실기 순서로 심사합니다.",
     [("KAC", "Korea Associate Coach", [("코칭 교육", "기초 20시간"), ("코칭 시간", "50시간"), ("멘토 코칭", "없음"), ("시험", "온라인 필기 + 전화 실기"), ("유효기간", "3년 (보수교육 30시간)")]),
      ("KPC", "Korea Professional Coach", [("코칭 교육", "60시간"), ("코칭 시간", "300시간 (유료 100시간)"), ("멘토 코칭", "멘토코칭 5시간 + 코치더코치 5시간"), ("시험", "온라인 필기 + 전화 실기"), ("유효기간", "5년 (보수교육 50시간)")]),
      ("KSC", "Korea Supervisor Coach", [("코칭 교육", "150시간"), ("코칭 시간", "1,500시간 (유료 1,000시간)"), ("멘토 코칭", "멘토코칭 10시간 + 코치더코치 10시간"), ("시험", "에세이 + 전화 실기"), ("유효기간", "5년 (보수교육 50시간)")])],
     "KPC와 KSC 요건은 2027년 1차 서류접수부터 올라갑니다 (KPC 코칭 시간 200 → 300시간, KSC 800 → 1,500시간). 위 표는 바뀐 기준입니다. KPC는 KAC 합격 후 9개월, KSC는 KPC 합격 후 2년이 지나야 응시할 수 있습니다.",
     [(KCA_URL, "자격취득절차 바로가기"), ("https://www.kcoach.or.kr/cms/FrCon/index.do?MENU_ID=210&CONTENTS_NO=1", "시험일정 바로가기")]),
    ("icf", "국제코칭연맹 (ICF)", "International Coaching Federation", "전 세계에서 통하는 국제 코칭 자격입니다. 자격 시험은 한국어로도 볼 수 있습니다.",
     [("ACC", "Associate Certified Coach", [("코칭 교육", "60시간 이상"), ("코칭 경험", "100시간 (유료 75시간, 고객 8명 이상)"), ("멘토 코칭", "10시간 (3개월 이상)"), ("시험", "ICF ACC Exam"), ("갱신", "3년마다 CCE 40시간")]),
      ("PCC", "Professional Certified Coach", [("코칭 교육", "125시간 이상"), ("코칭 경험", "500시간 (유료 450시간, 고객 25명 이상)"), ("멘토 코칭", "10시간"), ("시험", "ICF PCC-MCC Exam"), ("갱신", "3년마다 CCE 40시간")]),
      ("MCC", "Master Certified Coach", [("코칭 교육", "200시간 이상 (PCC 보유)"), ("코칭 경험", "2,500시간 (유료 2,250시간, 고객 35명 이상)"), ("멘토 코칭", "10시간"), ("시험", "ICF PCC-MCC Exam + 녹음 평가"), ("갱신", "3년마다 CCE 40시간")])],
     "2027년 1월 1일부터 새로 받는 멘토 코칭은 ICF 멘토 코치 인증(MCS)을 가진 코치에게 받아야 합니다. 2027년 4월 1일부터 ACC · PCC 포트폴리오 경로의 녹음 평가가 없어지고, 강화된 멘토 코칭으로 바뀝니다. 새 PCC-MCC 시험은 2026년 11월부터 볼 수 있습니다.",
     [("https://coachingfederation.org/credentialing/icf-credentials-overview/compare-credentials/", "세 자격 비교 바로가기"), ("https://coachingfederation.org/credentialing/credential-updates/", "변경 공지 바로가기")]),
    ("emcc", "유럽멘토링코칭협회 (EMCC)", "EMCC Global · European Individual Accreditation", "유럽에서 시작된 코칭 · 멘토링 자격입니다. 경력과 실제 코칭 시간, 꾸준한 수퍼비전과 성찰을 함께 봅니다.",
     [("Foundation", "파운데이션", [("경력", "1년 이상"), ("코칭 시간", "50시간 (고객 5명)")]),
      ("Practitioner", "프랙티셔너", [("경력", "3년 이상"), ("코칭 시간", "100시간 (고객 10명)")]),
      ("Senior Practitioner", "시니어 프랙티셔너", [("경력", "5년 이상"), ("코칭 시간", "250시간 (고객 20명)")]),
      ("Master Practitioner", "마스터 프랙티셔너", [("경력", "7년 이상"), ("코칭 시간", "500시간 (고객 40명)"), ("심사", "전문가 대화")])],
     "모든 등급에서 자격 있는 수퍼바이저와 매년 4시간 이상 1:1 수퍼비전, 꾸준한 자기 계발과 성찰 기록이 필요합니다. 유효기간은 5년입니다. 교육 시간 기준은 등급별 기준 문서에서 확인해야 합니다.",
     [("https://emccglobal.org/home/accreditation/eia/", "EIA 자격 바로가기")]),
]
NLP_LEVELS = [("NLP Practitioner", "프랙티셔너", "NLP의 기본 기법을 배우고 연습하는 첫 전문 과정입니다. INLPTA 기준 130시간, 15일 이상입니다."),
              ("NLP Master Practitioner", "마스터 프랙티셔너", "프랙티셔너를 마친 뒤 더 깊은 기법과 모델링을 다룹니다. INLPTA 기준 130시간, 15일 이상입니다."),
              ("NLP Trainer", "트레이너", "마스터 프랙티셔너를 마친 뒤 NLP를 가르치는 사람이 되는 과정입니다. INLPTA 기준 150시간, 19일 이상입니다.")]
CERT_OPTS = [("한국코치협회", ["KAC", "KPC", "KSC"]), ("ICF", ["ACC", "PCC", "MCC"]),
             ("EMCC", ["Foundation", "Practitioner", "Senior Practitioner", "Master Practitioner"]),
             ("NLP", ["NLP Practitioner", "NLP Master Practitioner", "NLP Trainer"])]


def build_certification():
    body = head("lav", "코칭 자격 · NLP", "코치 자격,<br>어디서부터 준비할지 함께 정합니다",
                f"한국코치협회, 국제코칭연맹(ICF), 유럽멘토링코칭협회(EMCC) 자격과 NLP 과정을 한곳에 모았습니다. 요건은 각 기관 공식 홈페이지 기준이며 {CERT_CHECKED}에 확인했습니다.",
                [("cert-inquiry.html", "자격 과정 문의하기", "btn-blue"), ("#kca", "기관별 요건 보기", "btn-line")])
    body += '  <nav class="ct-jump wrap" aria-label="기관 바로 가기">' + "".join(f'<a href="#{k}">{n}</a>' for k, n, *_ in CERTS) + '<a href="#nlp">NLP</a><a href="#help">텐엑스와 준비하기</a></nav>\n'
    for key, name, en, lead, levels, note, links in CERTS:
        cards = "".join(
            f'<li class="ct-card"><small>{name.split(" (")[0]}</small><h3>{lv}</h3><p class="ct-en">{sub}</p><dl>'
            + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in rows)
            + f'</dl><a class="ct-ask" href="cert-inquiry.html?c={quote(lv)}">이 자격 문의 →</a></li>' for lv, sub, rows in levels)
        btns = "".join(f'<a class="btn btn-line" href="{u}" target="_blank" rel="noopener">{t} ↗</a>' for u, t in links)
        body += f'''  <section class="rail wrap ct-sec" id="{key}">
    <div class="rail-head"><div><p class="x-kick">{en}</p><h2>{name}</h2><p>{lead}</p></div></div>
    <ul class="ct-grid ct-{len(levels)}">{cards}</ul>
    <p class="ct-note">{note}</p>
    <div class="ct-links">{btns}<span>공식 홈페이지가 새 창으로 열립니다</span></div>
  </section>
'''
    steps = "".join(f'<li class="ct-card"><small>{k}</small><h3>{n}</h3><p>{d}</p><a class="ct-ask" href="cert-inquiry.html?c={quote(n)}">이 과정 문의 →</a></li>' for n, k, d in NLP_LEVELS)
    body += f'''  <section class="rail wrap ct-sec" id="nlp">
    <div class="rail-head"><div><p class="x-kick">Neuro-Linguistic Programming</p><h2>NLP (신경언어프로그래밍)</h2>
      <p>NLP는 1970년대 미국에서 리처드 밴들러와 존 그라인더가 만든 접근법입니다. 생각하는 방식(신경), 말하는 방식(언어), 몸에 밴 행동과 감정 습관(프로그래밍)이 어떻게 이어지는지 살핍니다. 스스로 알아차리지 못한 채 반복하는 무의식의 패턴을 찾아보고, 말과 질문을 바꿔 그 패턴을 다르게 쓰는 연습을 합니다. 코칭 대화, 리더의 소통, 발표와 상담에 많이 씁니다.</p></div></div>
    <ul class="ct-grid ct-3">{steps}</ul>
    <p class="ct-note">NLP는 국가가 정한 자격이 아니고, 기관마다 과정 기준이 조금씩 다릅니다. 앞 단계를 마쳐야 다음 단계로 갈 수 있습니다. 위 시간 기준은 국제NLP트레이너협회(INLPTA) 기준입니다.</p>
    <div class="ct-links"><a class="btn btn-line" href="https://www.inlpta.org/english/inlpta-guidelines/inlpta-practitioner/" target="_blank" rel="noopener">INLPTA 과정 기준 바로가기 ↗</a><a class="btn btn-line" href="https://anlp.org/knowledge-base/what-is-nlp" target="_blank" rel="noopener">NLP란? (영국 NLP협회) ↗</a><span>공식 홈페이지가 새 창으로 열립니다</span></div>
  </section>
  <section class="rail wrap ct-sec" id="help">
    <div class="rail-head"><div><p class="x-kick">With TENX</p><h2>텐엑스와 준비하기</h2><p>박세연 대표는 ICF PCC, 한국코치협회 KPC, EMCC Senior Practitioner 자격을 갖고 있고, ICF 코칭 수퍼바이저 인증(CSS)을 받았습니다. ICF 멘토 코치 인증(MCS)은 심사 중입니다.</p></div></div>
    <div class="two">
      <div class="box"><small>처음 시작하는 분</small><b>자격 준비 상담</b><p>어느 기관, 어느 등급부터 준비할지 지금 경력과 목표에 맞춰 정합니다.</p></div>
      <div class="box"><small>코치 준비생</small><b>KAC 코치 양성 과정</b><p>한국코치협회 인증코치 첫 등급을 준비하는 과정입니다.</p></div>
      <div class="box"><small>상위 자격 준비</small><b>멘토 코칭 · 실기 준비</b><p>녹음 세션을 함께 듣고 역량 기준에 맞춰 피드백합니다. 코칭일지와 서류 준비도 돕습니다.</p></div>
      <div class="box"><small>활동 중인 코치</small><b>코칭 수퍼비전</b><p>EMCC처럼 수퍼비전을 요구하는 자격과 갱신, 사례 고민을 함께 다룹니다.</p></div>
    </div>
    <p class="ct-note">과정 구성, 일정, 비용은 상담 때 안내합니다. 요건은 기관 사정에 따라 바뀌니 신청 전에 공식 홈페이지를 한 번 더 확인해 주세요.</p>
    <div class="ct-links"><a class="btn btn-blue" href="cert-inquiry.html">자격 과정 문의하기</a></div>
  </section>
'''
    page("certification.html", "코칭 자격 · NLP 안내 | 텐엑스 코칭컨설팅", "한국코치협회 KAC · KPC · KSC, ICF ACC · PCC · MCC, EMCC, NLP 자격 요건을 공식 홈페이지 기준으로 정리했습니다. 자격 준비 상담과 멘토 코칭 문의.", body, "coaching.html")


def build_cert_inquiry():
    def opts(xs): return "".join(f"<option>{x}</option>" for x in xs)
    def chips(xs, cls=""): return "".join(f'<label class="chip"><input type="checkbox" value="{x}"{cls}><span>{x}</span></label>' for x in xs)
    groups = "".join(f'<div class="ct-cg"><b>{g}</b><div class="chips">{chips(xs, " data-g=\"" + g + "\"")}</div></div>' for g, xs in CERT_OPTS)
    body = head("lav", "코칭 자격 문의", "코칭 자격 과정<br>문의서를 남겨 주세요", "관심 있는 자격과 지금 상황을 알려 주시면 영업일 기준 1일 안에 연락드립니다. 어떤 자격부터 준비할지 모르셔도 괜찮습니다.", [("certification.html", "자격 요건 먼저 보기", "btn-line")])
    body += f"""  <section class="rail wrap inq" id="form">
    <div class="inq-grid">
      <form id="ctf" novalidate>
        <div class="f2">
          <p class="fld"><label for="name">성함 <i>필수</i></label><input id="name" type="text" autocomplete="name" placeholder="홍길동" required><small class="err">성함을 입력해 주세요</small></p>
          <p class="fld"><label for="phone">연락처 <i>필수</i></label><input id="phone" type="tel" autocomplete="tel" placeholder="010-0000-0000" required><small class="err">연락처를 입력해 주세요</small></p>
          <p class="fld"><label for="email">이메일 <i>필수</i></label><input id="email" type="email" autocomplete="email" placeholder="name@email.com" required><small class="err">이메일 주소를 확인해 주세요</small></p>
          <p class="fld"><label for="stage">지금 단계 <i>필수</i></label><select id="stage" required><option value="">선택해 주세요</option>{opts(["코칭을 처음 배우려고 합니다", "코칭 교육을 듣고 있습니다", "자격이 있고 상위 자격을 준비합니다", "자격 갱신 · 보수교육이 필요합니다", "NLP를 배우고 싶습니다"])}</select><small class="err">지금 단계를 선택해 주세요</small></p>
        </div>
        <div class="fld" id="f-cert"><span class="lb">관심 있는 자격 · 과정 <i>필수</i> <em>여러 개 고를 수 있습니다</em></span>
          {groups}
          <small class="err">관심 있는 자격을 하나 이상 골라 주세요</small></div>
        <div class="f2">
          <p class="fld"><label for="have">가진 자격</label><input id="have" type="text" placeholder="예) KAC, ICF ACC, 없음"></p>
          <p class="fld"><label for="hours">지금까지 코칭한 시간</label><select id="hours"><option value="">선택해 주세요</option>{opts(["아직 없음", "50시간 미만", "50~100시간", "100~500시간", "500시간 이상"])}</select></p>
        </div>
        <div class="fld"><span class="lb">필요한 도움 <em>여러 개 고를 수 있습니다</em></span>
          <div class="chips" id="needs">{chips(["교육 과정", "멘토 코칭", "코칭 수퍼비전", "실기 · 시험 준비", "서류 · 코칭일지 준비", "어떤 자격이 맞는지 상담"])}</div></div>
        <div class="f2">
          <p class="fld"><label for="method">희망 방식</label><select id="method"><option value="">선택해 주세요</option>{opts(["대면 (부천)", "온라인 (화상)", "상관없음"])}</select></p>
          <p class="fld"><label for="when">희망 시작 시기</label><input id="when" type="text" placeholder="예) 2027년 3월, 빠를수록 좋음"></p>
        </div>
        <p class="fld"><label for="message">더 알려 주실 내용</label><textarea id="message" rows="5" placeholder="목표하는 자격 시험 일정, 궁금한 점을 편하게 적어 주세요"></textarea></p>
        <div class="consent"><b>개인정보 수집 및 이용 안내</b><p>수집 항목: 성함, 연락처, 이메일, 지금 단계, 관심 자격 · 수집 목적: 코칭 자격 과정 상담과 회신 · 보유 기간: 상담 완료 후 1년 · 제3자 미제공 · <a href="privacy.html">개인정보처리방침 전문 보기</a></p></div>
        <div class="fld" id="f-privacy"><label class="ck"><input type="checkbox" id="privacy"> 개인정보 수집 및 이용에 동의합니다 <i>필수</i></label><small class="err">필수 동의 항목입니다</small></div>
        <button class="btn btn-blue" id="send" type="submit">문의 보내기</button>
        <p class="fail" id="fail" hidden>전송하지 못했습니다. 잠시 뒤 다시 시도하시거나 010-3226-2008로 연락해 주세요.</p>
      </form>
      <div class="done" id="done" hidden tabindex="-1"><h2>문의를 보냈습니다</h2><p>영업일 기준 1일 안에 연락드리겠습니다. 급하시면 <a href="tel:01032262008">010-3226-2008</a>로 전화해 주세요.</p><a class="btn btn-line" href="certification.html">자격 안내 페이지로</a></div>
      <aside class="inq-side">
        <div><h3>문의하면 이렇게 진행됩니다</h3><ol><li><b>문의 접수</b>문의서를 보내 주십니다</li><li><b>연락</b>영업일 기준 1일 안에</li><li><b>상담</b>경력과 목표를 듣습니다</li><li><b>준비 계획</b>자격과 순서를 정합니다</li><li><b>과정 진행</b>교육, 멘토 코칭, 수퍼비전</li></ol></div>
        <div><h3>직접 연락하기</h3><p>담당 박세연 코치 (ICF PCC)</p><p><a href="tel:01032262008">010-3226-2008</a></p><p><a href="mailto:tenxcnc@gmail.com">tenxcnc@gmail.com</a></p></div>
      </aside>
    </div>
  </section>
  <script>
  (function(){{
    var f=document.getElementById('ctf'),pre=new URLSearchParams(location.search).get('c');
    if(pre)[].forEach.call(f.querySelectorAll('#f-cert input'),function(i){{if(i.value===pre)i.checked=true}});
    function v(id){{return document.getElementById(id).value.trim()}}
    function mark(el,bad){{el.classList.toggle('bad',bad);return bad}}
    function picked(sel){{return [].map.call(f.querySelectorAll(sel+' input:checked'),function(i){{return (i.dataset.g?i.dataset.g+' ':'')+i.value}})}}
    ['input','change'].forEach(function(ev){{f.addEventListener(ev,function(e){{var b=e.target.closest('.bad');if(b)b.classList.remove('bad')}})}});
    f.addEventListener('submit',function(e){{e.preventDefault();var bad=false;
      ['name','phone','email','stage'].forEach(function(id){{var x=v(id),no=!x||(id==='email'&&!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(x));if(mark(document.getElementById(id).closest('.fld'),no))bad=true}});
      var cs=picked('#f-cert'),ns=picked('#needs');
      if(mark(document.getElementById('f-cert'),!cs.length))bad=true;
      if(mark(document.getElementById('f-privacy'),!document.getElementById('privacy').checked))bad=true;
      if(bad){{var first=f.querySelector('.bad');first.scrollIntoView({{block:'center'}});var i=first.querySelector('input,select');if(i)i.focus();return}}
      var info='[코칭 자격] 단계: '+v('stage')+' / 가진 자격: '+(v('have')||'-')+' / 코칭 시간: '+(v('hours')||'-')+' / 필요한 도움: '+(ns.join(', ')||'-');
      var d={{type:'코칭 자격 문의',company:'개인 (코칭 자격)',name:v('name'),phone:v('phone'),email:v('email'),position:v('stage'),headcount:'1명',courses:cs.join(', '),schedule:v('when'),method:v('method'),
        message:info+(v('message')?'\\n'+v('message'):''),marketing:'미동의',timestamp:new Date().toLocaleString('ko-KR')}};
      var b=document.getElementById('send'),fail=document.getElementById('fail');b.disabled=true;b.textContent='보내는 중…';fail.hidden=true;
      fetch('https://script.google.com/macros/s/AKfycbxA_dm77ZgPB2rtZ927a9-bOTX6EAyE_1eGX5wtzBqLB0YdhTe8x-upqI_h3uhveXia/exec',{{method:'POST',mode:'no-cors',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}})
        .then(function(){{f.hidden=true;var dn=document.getElementById('done');dn.hidden=false;dn.focus();dn.scrollIntoView({{block:'center'}})}})
        .catch(function(){{b.disabled=false;b.textContent='문의 보내기';fail.hidden=false}});
    }});
  }})();
  </script>
"""
    page("cert-inquiry.html", "코칭 자격 문의 | 텐엑스 코칭컨설팅", "한국코치협회, ICF, EMCC 자격과 NLP 과정 문의서. 영업일 기준 1일 안에 연락드립니다.", body, "coaching.html")


# ---------------------------------------------------------------- 개인정보처리방침
def build_privacy():
    body = head("gray", "개인정보처리방침", "개인정보처리방침", "텐엑스 코칭컨설팅은 교육 문의를 처리하는 데 필요한 최소한의 개인정보만 받습니다.", [])
    body += """  <section class="rail wrap policy" id="policy">
    <p class="note">시행일 2026년 12월 1일</p>
    <h2>1. 수집하는 항목과 방법</h2>
    <ul><li>교육 문의 필수: 회사명, 성함, 연락처, 이메일, 예상 교육 인원</li><li>교육 문의 선택: 직함 · 부서, 희망 교육 과정 · 방식 · 일정, 교육 대상, 예산 규모, 문의 내용</li><li>취업 코칭 문의 필수: 성함, 연락처, 이메일, 지금 상황, 필요한 도움</li><li>코칭 자격 문의 필수: 성함, 연락처, 이메일, 지금 단계, 관심 자격</li><li>코칭 자격 문의 선택: 가진 자격, 코칭 시간, 필요한 도움, 희망 방식 · 시기, 문의 내용</li><li>취업 코칭 문의 선택: 희망 분야 · 직무, 지원 일정, 희망 방식, 연락 받기 편한 시간, 문의 내용</li><li>수집 방법: 홈페이지 교육 문의서, 취업 코칭 문의서, 코칭 자격 문의서에 직접 입력</li></ul>
    <h2>2. 이용 목적</h2>
    <ul><li>교육 상담, 제안서와 견적 발송, 취업 코칭 상담, 코칭 자격 과정 상담, 문의에 대한 회신</li><li>마케팅 정보 수신에 따로 동의하신 경우에 한해 교육 프로그램과 세미나 안내 발송</li></ul>
    <h2>3. 보유 기간</h2>
    <p>문의 처리가 끝난 날부터 1년간 보관한 뒤 지체 없이 파기합니다. 마케팅 정보 수신 동의는 철회하실 때까지 유지하며, 철회하시면 바로 발송을 멈춥니다.</p>
    <h2>4. 제3자 제공</h2>
    <p>수집한 개인정보를 제3자에게 제공하지 않습니다. 법령에 따라 수사기관 등이 적법한 절차로 요구하는 경우는 예외입니다.</p>
    <h2>5. 처리 위탁과 국외 이전</h2>
    <p>문의서 내용은 Google LLC가 제공하는 스프레드시트 서비스에 저장됩니다. 이 과정에서 정보가 Google의 국외 서버에 보관될 수 있습니다.</p>
    <ul><li>이전받는 자: Google LLC</li><li>이전 항목: 문의서에 입력한 항목 전체</li><li>이전 목적과 보유 기간: 문의 접수와 보관, 위 3항의 보유 기간과 같음</li></ul>
    <h2>6. 파기 방법</h2>
    <p>전자 파일은 복구할 수 없는 방법으로 삭제하고, 출력물은 분쇄하거나 소각합니다.</p>
    <h2>7. 정보주체의 권리</h2>
    <p>본인의 개인정보를 열람, 정정, 삭제, 처리 정지를 언제든지 요청하실 수 있습니다. 아래 연락처로 요청하시면 지체 없이 처리합니다.</p>
    <h2>8. 쿠키</h2>
    <p>이 홈페이지는 방문자를 추적하는 쿠키나 분석 도구를 쓰지 않습니다. 사용하게 되면 이 방침에 먼저 알립니다.</p>
    <h2>9. 안전성 확보 조치</h2>
    <p>문의 내용에는 대표와 담당 코치만 접근하며, 접근 계정에 2단계 인증을 사용합니다.</p>
    <h2>10. 개인정보 보호책임자</h2>
    <ul><li>박세연 (텐엑스 코칭컨설팅 대표)</li><li>전화 010-3226-2008 · 이메일 tenxcnc@gmail.com</li></ul>
    <p>개인정보 침해에 대한 상담은 개인정보침해신고센터(국번 없이 118), 개인정보분쟁조정위원회(1833-6972)에서도 받으실 수 있습니다.</p>
    <h2>11. 방침의 변경</h2>
    <p>내용이 바뀌면 시행 7일 전부터 홈페이지에 알립니다.</p>
  </section>
"""
    page("privacy.html", "개인정보처리방침 | 텐엑스 코칭컨설팅", "텐엑스 코칭컨설팅 개인정보처리방침.", body, "")



# ---------------------------------------------------------------- 회원 · 관리자 · 결제
SB = '<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.min.js"></script>'
TOSS = '<script src="https://js.tosspayments.com/v2/standard"></script>'
OFF = '<p class="m-off" id="offline" hidden>아직 회원 기능을 연결하기 전입니다. 문의는 <a href="inquiry.html">교육 문의서</a>나 010-3226-2008로 부탁드립니다.</p>'


def mpage(fname, key, title, inner, wide=False, toss=False):
    body = (f'  <section class="m-wrap{" wide" if wide else ""}"><script>document.body.dataset.page="{key}"</script>\n{OFF}\n{inner}\n  </section>\n'
            f'  {SB}{TOSS if toss else ""}<script src="assets/app-config.js"></script><script src="assets/app.js"></script>\n')
    page(fname, f"{title} | 텐엑스 코칭컨설팅", f"텐엑스 코칭컨설팅 {title}", body, "")


def build_member():
    mpage("login.html", "login", "로그인", """    <div class="m-card" data-need>
      <h1>로그인</h1><p class="m-sub">가입하신 이메일로 로그인해 주세요.</p>
      <form id="f" novalidate>
        <p class="fld"><label for="email">이메일</label><input id="email" type="email" autocomplete="email" required></p>
        <p class="fld"><label for="password">비밀번호</label><input id="password" type="password" autocomplete="current-password" required></p>
        <p class="m-msg" id="msg" role="alert" hidden></p>
        <button class="btn btn-blue" id="go" type="submit">로그인</button>
      </form>
      <p class="m-foot"><button type="button" class="m-link" id="reset">비밀번호를 잊으셨나요?</button><a href="signup.html">회원가입</a></p>
    </div>""")
    mpage("signup.html", "signup", "회원가입", """    <div class="m-card" data-need>
      <h1>회원가입</h1><p class="m-sub">강의 신청과 결제 내역 확인에 쓰입니다.</p>
      <form id="f" novalidate>
        <p class="fld"><label for="name">이름 <i>필수</i></label><input id="name" type="text" autocomplete="name" required></p>
        <p class="fld"><label for="email">이메일 <i>필수</i></label><input id="email" type="email" autocomplete="email" required></p>
        <p class="fld"><label for="password">비밀번호 <i>필수</i></label><input id="password" type="password" autocomplete="new-password" required><small class="hint">8자 이상</small></p>
        <p class="fld"><label for="password2">비밀번호 확인 <i>필수</i></label><input id="password2" type="password" autocomplete="new-password" required></p>
        <p class="fld"><label for="phone">연락처</label><input id="phone" type="tel" autocomplete="tel" placeholder="010-0000-0000"></p>
        <p class="fld"><label for="company">소속</label><input id="company" type="text" autocomplete="organization" placeholder="회사 또는 학교"></p>
        <label class="ck"><input type="checkbox" id="agree"> <span><a href="terms.html" target="_blank">이용약관</a>과 <a href="privacy.html" target="_blank">개인정보 수집 · 이용</a>에 동의합니다 <i>필수</i></span></label>
        <label class="ck"><input type="checkbox" id="marketing"> <span>교육 안내와 소식을 이메일로 받겠습니다 (선택)</span></label>
        <p class="m-msg" id="msg" role="alert" hidden></p>
        <button class="btn btn-blue" id="go" type="submit">가입하기</button>
      </form>
      <div id="done" hidden><h2>인증 메일을 보냈습니다</h2><p class="m-sub">받은 편지함에서 인증 링크를 누르면 가입이 끝납니다. 메일이 보이지 않으면 스팸함도 확인해 주세요.</p><a class="btn btn-line" href="login.html">로그인으로</a></div>
      <p class="m-foot"><span>이미 회원이신가요?</span><a href="login.html">로그인</a></p>
    </div>""")
    mpage("mypage.html", "mypage", "마이페이지", """    <div id="box" hidden data-need>
      <h1>마이페이지</h1><p class="m-sub"><b id="me-email"></b> 계정으로 로그인했습니다. <a id="admin-link" href="admin.html" hidden>관리자 페이지 →</a></p>
      <p class="m-msg" id="msg" role="alert" hidden></p>
      <div class="m-two">
        <form class="m-card" id="f" novalidate><h2>내 정보</h2>
          <p class="fld"><label for="name">이름</label><input id="name" type="text" autocomplete="name"></p>
          <p class="fld"><label for="phone">연락처</label><input id="phone" type="tel" autocomplete="tel"></p>
          <p class="fld"><label for="company">소속</label><input id="company" type="text" autocomplete="organization"></p>
          <button class="btn btn-blue" id="go" type="submit">저장</button>
        </form>
        <div class="m-card"><h2>비밀번호 변경</h2>
          <p class="fld"><label for="newpw">새 비밀번호</label><input id="newpw" type="password" autocomplete="new-password"><small class="hint">8자 이상</small></p>
          <button class="btn btn-line" id="pw" type="button">비밀번호 바꾸기</button>
          <button class="btn btn-line" id="out" type="button" style="margin-top:28px">로그아웃</button>
        </div>
      </div>
      <div class="m-card"><h2>결제 내역</h2><div class="m-scroll"><table class="m-table"><thead><tr><th>날짜</th><th>상품</th><th>금액</th><th>상태</th></tr></thead><tbody id="orders"></tbody></table></div></div>
    </div>""", wide=True)
    mpage("admin.html", "admin", "관리자", """    <p class="m-off" id="deny" hidden>관리자 권한이 없는 계정입니다.</p>
    <div id="box" hidden data-need>
      <h1>관리자</h1>
      <ul class="m-stats"><li><b id="n-members">0</b><span>회원</span></li><li><b id="n-orders">0</b><span>결제 완료 주문</span></li><li><b id="n-sales">0원</b><span>결제 완료 금액</span></li></ul>
      <p class="m-msg" id="msg" role="alert" hidden></p>
      <div class="m-tabs" role="tablist"><button type="button" role="tab" data-t="t-members" aria-selected="true">회원</button><button type="button" role="tab" data-t="t-orders" aria-selected="false">주문 · 결제</button><button type="button" role="tab" data-t="t-products" aria-selected="false">상품</button></div>
      <div class="m-pane m-card" id="t-members"><div class="m-bar"><h2>회원 목록</h2><button type="button" class="m-mini" id="csv">CSV로 받기</button></div>
        <div class="m-scroll"><table class="m-table"><thead><tr><th>가입일</th><th>이름</th><th>이메일</th><th>연락처</th><th>소속</th><th>마케팅</th><th>권한</th></tr></thead><tbody id="members"></tbody></table></div></div>
      <div class="m-pane m-card" id="t-orders" hidden><h2>주문 · 결제</h2>
        <div class="m-scroll"><table class="m-table"><thead><tr><th>날짜</th><th>구매자</th><th>상품</th><th>금액</th><th>상태</th><th>주문번호</th></tr></thead><tbody id="orders"></tbody></table></div>
        <p class="hint">환불과 취소는 토스페이먼츠 상점관리자에서 처리합니다.</p></div>
      <div class="m-pane m-card" id="t-products" hidden><h2>상품</h2>
        <div class="m-scroll"><table class="m-table"><thead><tr><th>상품 · 결제 주소</th><th>가격</th><th>상태</th><th></th></tr></thead><tbody id="products"></tbody></table></div>
        <form id="pf" class="m-add" novalidate><h3>상품 등록</h3>
          <p class="fld"><label for="p-name">상품명</label><input id="p-name" type="text" required></p>
          <p class="fld"><label for="p-desc">설명</label><input id="p-desc" type="text"></p>
          <p class="fld"><label for="p-price">가격(원)</label><input id="p-price" type="text" inputmode="numeric" required></p>
          <button class="btn btn-blue" type="submit">등록</button></form></div>
    </div>""", wide=True)
    mpage("checkout.html", "checkout", "결제", """    <p class="m-off" id="none" hidden>판매 중인 상품을 찾지 못했습니다. <a href="index-v3.html">홈으로</a></p>
    <div class="m-card" id="box" hidden data-need>
      <h1>결제</h1>
      <dl class="m-dl"><div><dt>상품</dt><dd><b id="p-name"></b><span id="p-desc"></span></dd></div><div><dt>구매자</dt><dd><b id="b-name"></b><span id="b-email"></span></dd></div><div><dt>결제 금액</dt><dd><b class="m-price" id="p-price"></b></dd></div></dl>
      <label class="ck"><input type="checkbox" id="agree"> <span>결제 내용을 확인했고 <a href="terms.html#refund" target="_blank">환불 규정</a>에 동의합니다 <i>필수</i></span></label>
      <p class="m-msg" id="msg" role="alert" hidden></p>
      <button class="btn btn-blue" id="pay" type="button">카드로 결제하기</button>
    </div>""", toss=True)
    mpage("pay-success.html", "pay-success", "결제 완료", """    <div class="m-card" data-need>
      <div id="wait"><h1>결제를 확인하고 있습니다</h1><p class="m-sub">창을 닫지 말고 잠시만 기다려 주세요.</p></div>
      <div id="ok" hidden><h1>결제가 완료되었습니다</h1><dl class="m-dl"><div><dt>상품</dt><dd><b id="o-name"></b></dd></div><div><dt>결제 금액</dt><dd><b id="o-amount"></b></dd></div></dl><a class="btn btn-blue" href="mypage.html">결제 내역 보기</a></div>
      <div id="bad" hidden><h1>결제를 완료하지 못했습니다</h1><p class="m-sub" id="why"></p><p class="m-sub">금액이 빠져나갔다면 010-3226-2008로 연락해 주세요.</p><a class="btn btn-line" href="mypage.html">마이페이지로</a></div>
    </div>""")
    mpage("pay-fail.html", "pay-fail", "결제 실패", """    <div class="m-card"><h1>결제가 완료되지 않았습니다</h1><p class="m-sub" id="why"></p><a class="btn btn-line" href="mypage.html">마이페이지로</a></div>""")
    body = head("gray", "이용약관", "이용약관", "회원 가입과 유료 강의 결제에 적용되는 약관입니다.", [])
    body += """  <section class="rail wrap policy" id="policy">
    <p class="note">시행일 2026년 12월 1일 · 초안입니다. 공개 전에 내용을 확인해 주세요.</p>
    <h2>1. 목적</h2><p>이 약관은 텐엑스 코칭컨설팅(이하 회사)이 홈페이지에서 제공하는 회원 서비스와 유료 강의 이용 조건을 정합니다.</p>
    <h2>2. 회원 가입과 탈퇴</h2><p>이메일 인증을 마치면 가입이 완료됩니다. 탈퇴는 아래 연락처로 요청하시면 지체 없이 처리하며, 법령상 보관 의무가 있는 거래 기록을 제외한 정보는 삭제합니다.</p>
    <h2>3. 결제</h2><p>결제는 토스페이먼츠로 합니다. 회사는 카드 번호 등 결제 수단 정보를 저장하지 않습니다.</p>
    <h2 id="refund">4. 청약철회와 환불</h2>
    <ul><li>결제일부터 7일 이내이고 강의를 시작하지 않은 경우 전액 환불합니다.</li><li>온라인 강의를 일부 수강했거나 자료를 내려받은 경우, 이용한 부분을 뺀 금액을 환불합니다.</li><li>일정이 정해진 실시간 강의는 시작 3일 전까지 전액 환불합니다.</li><li>환불 요청: 010-3226-2008 · tenxcnc@gmail.com</li></ul>
    <h2>5. 저작권</h2><p>강의 영상과 자료의 저작권은 회사와 강사에게 있습니다. 허락 없이 복제하거나 배포할 수 없습니다.</p>
    <h2>6. 사업자 정보</h2><ul><li>텐엑스 코칭컨설팅 · 대표 박세연 · 사업자등록번호 567-21-01356</li><li>경기도 부천시 원미구 석천로 13, 광명빌딩 506호</li><li>통신판매업 신고번호: 신고 후 기재</li></ul>
  </section>
"""
    page("terms.html", "이용약관 | 텐엑스 코칭컨설팅", "텐엑스 코칭컨설팅 이용약관과 환불 규정.", body, "")



# ---------------------------------------------------------------- 강사 · 도서
def build_people():
    body = head("gray", "사람들", "현장에서 일해 온 사람이<br>직접 가르칩니다", "국제 인증 코치와 각 분야에서 일해 온 실무자가 가르칩니다. 과정의 주제와 대상에 맞춰 강사진을 짭니다.",
                [("#ask", "강의 문의하기", "btn-blue"), ("books.html", "도서 보기", "btn-line")])
    body += f'''  <section class="rail wrap" id="team">
    <div class="rail-head"><div><h2>함께하는 사람들</h2><p>강사, 코치, 파트너를 분야별로 모았습니다.</p></div></div>
    {crew_list()}
  </section>
  <section class="rail wrap" id="field">
    <div class="rail-head"><div><h2>강의 현장</h2></div></div>
    {shots(SHOTS_TEAM + SHOTS[:1], "c3")}
  </section>
'''
    page("people.html", "사람들 | 텐엑스 코칭컨설팅", "텐엑스 코칭컨설팅과 함께하는 강사, 코치, 파트너.", body, "people.html")


def build_books():
    body = head("gray", "도서", "현장에서 가르치는 내용을<br>책으로 냈습니다", "한국코치협회 2026 올해의 코칭 도서상 최우수상 수상작과 신간, 기사와 연재 글을 모았습니다.",
                [("#books", "도서 보기", "btn-blue"), ("people.html", "저자 만나 보기", "btn-line")])
    body += f'''  <section class="rail wrap" id="books">
    <div class="rail-head"><div><h2>도서</h2></div></div>
    <ul class="books">
      <li><p class="rib win">한국코치협회 2026 올해의 코칭 도서상 · 비즈니스·리더십 부문 최우수상</p>
        <a class="cv" href="https://product.kyobobook.co.kr/detail/S000219855375" target="_blank" rel="noopener" aria-label="스스로 움직이는 팀 구매 페이지로 이동"><img class="mock" src="img/book-team.jpg" alt="스스로 움직이는 팀 표지" loading="lazy"></a>
        <div class="bk"><b>스스로 움직이는 팀</b><small>곽자향 지음 · 이담북스 · 2026</small>
        <p>지시 없이도 굴러가는 조직의 비밀. 20년 가까이 인재개발과 코칭 현장에서 일한 저자가 팀이 스스로 움직이게 되는 조건을 풀어 씁니다.</p>
        <a class="buy" href="https://product.kyobobook.co.kr/detail/S000219855375" target="_blank" rel="noopener">교보문고에서 구매하기 →</a></div></li>
      <li><p class="rib soon">신간 · 2026년 12월 출간</p>
        <a class="cv" href="https://product.kyobobook.co.kr/detail/S000222193115" target="_blank" rel="noopener" aria-label="현장이 말하게 하라 구매 페이지로 이동"><img src="img/book-field.jpg" alt="현장이 말하게 하라 표지" loading="lazy"></a>
        <div class="bk"><b>현장이 말하게 하라</b><small>민선규 · 곽자향 지음 · 이담북스 · 2026</small>
        <p>침묵하는 조직을 바꾸는 코칭리더십. 회의에서 의견을 물으면 "없습니다"가 돌아오는 이유를, 자동차 부품 중소기업 구성원 219명의 데이터로 찾았습니다. 신뢰가 심리적 안정감으로, 다시 건설적 발언으로 이어지는 과정과 팀장이 바로 쓸 질문과 대화를 담았습니다.</p>
        <a class="buy" href="https://product.kyobobook.co.kr/detail/S000222193115" target="_blank" rel="noopener">교보문고에서 구매하기 →</a></div></li>
      <li><p class="rib none">공저</p>
        <a class="cv" href="https://aladin.kr/p/PE638" target="_blank" rel="noopener" aria-label="단단한 삶 구매 페이지로 이동"><img src="img/book-life.jpg" alt="단단한 삶 표지" loading="lazy"></a>
        <div class="bk"><b>단단한 삶</b><small>정선미 외 10명 지음 · 그린씨드 · 2025</small>
        <p>일과 삶 속에서 나답게 살아가는 법. 각 분야에서 20년 넘게 일한 여성 11명이 후배들의 고민에 경험으로 답합니다.</p>
        <a class="buy" href="https://aladin.kr/p/PE638" target="_blank" rel="noopener">알라딘에서 구매하기 →</a></div></li>
    </ul>
    <ul class="list" style="margin-top:26px">
      <li><time>곽자향</time><b>올 어바웃 커리어</b><span>2022년 출간</span></li>
      <li><time>이범석 교수</time><b>CKA 해설서</b><span>ICF 코치 자격 지식 평가(CKA) 준비를 위한 해설서</span></li>
      <li><time>박세연</time><b>학술 논문</b><span>코칭 리더십, ESG 경영, 조직 몰입과 조직 성과의 관계 연구 외</span></li>
    </ul>
  </section>
  <section class="rail wrap" id="press">
    <div class="rail-head"><div><h2>기사로 만나기</h2><p>책과 저자를 다룬 글입니다.</p></div></div>
    <div class="two">
      <a class="bb" href="https://www.newswire.co.kr/newsRead.php?no=1043453" target="_blank" rel="noopener"><img src="img/book-team.jpg" alt="" loading="lazy" style="box-shadow:none"><div><small>뉴스와이어 · 2026.09.29</small><b>곽자향 ‘스스로 움직이는 팀’, 2026 올해의 코칭 도서상 최우수상 수상</b><p>한국코치협회가 주관하는 올해의 코칭 도서상에서 비즈니스·리더십 부문 최우수상을 받았습니다. 300명 실증 연구를 바탕으로 쓴 코칭 리더십 실천서입니다.</p><em>기사 읽기 →</em></div></a>
      <a class="bb" href="https://woman.donga.com/culture/article/all/12/6118723/1" target="_blank" rel="noopener"><img src="img/book-life.jpg" alt="" loading="lazy"><div><small>여성동아 · 인터뷰</small><b>《단단한 삶》 저자 인터뷰</b><p>정선미 코치가 함께 쓴 《단단한 삶》을 다룬 여성동아 인터뷰 기사입니다.</p><em>기사 읽기 →</em></div></a>
    </div>
  </section>
  <section class="rail wrap" id="brunch">
    <div class="rail-head"><div><h2>글로 만나기</h2><p>브런치에서 연재하는 글입니다.</p></div></div>
    <div class="two">
      <a class="bb" href="https://brunch.co.kr/brunchbook/gossip" target="_blank" rel="noopener"><img src="img/brunch-gossip.jpg" alt="소통인 줄 알았는데, 뒷담화였다 브런치북 표지" loading="lazy"><div><small>연재 브런치북 · 박세연 · 19화</small><b>소통인 줄 알았는데, 뒷담화였다.</b><p>잘해줬는데 당연해지고, 소통인 줄 알았는데 뒷담화였던 순간들. 관계의 불편한 진실을 심리학과 뇌과학으로 들여다봅니다.</p><em>브런치북 읽기 →</em></div></a>
      <a class="bb" href="https://brunch.co.kr/brunchbook/homeplan" target="_blank" rel="noopener"><img src="img/brunch-home.jpg" alt="이건 누가 할래? 기획노동 브런치북 표지" loading="lazy"><div><small>브런치북 · 곽자향 · 26화</small><b>이건 누가 할래? 기획노동</b><p>집이 잘 돌아가는 날, 아무도 공을 돌리지 않습니다. 가정을 움직이는 보이지 않는 노동, 기획노동을 다룬 에세이입니다.</p><em>브런치북 읽기 →</em></div></a>
    </div>
  </section>
'''
    page("books.html", "도서 | 텐엑스 코칭컨설팅", "텐엑스 코칭컨설팅 강사들의 책. 한국코치협회 2026 올해의 코칭 도서상 최우수상 수상작 『스스로 움직이는 팀』.", body, "books.html")


# ---------------------------------------------------------------- 무료 자료
def build_free():
    body = head("mint", "무료 자료", "부담 없이,<br>무료로 먼저 써 보세요", "진단, 무료 교육, 브로셔를 모았습니다. 코칭 입문 강의도 곧 올립니다.", [("../index.html", "DISC 진단 시작하기", "btn-blue")])
    body += rail("now", "지금 바로 쓸 수 있는 것", "", [FREE[0], FREE[1], FREE[3]], cls="c3")
    body += f'''  <section class="rail wrap" id="ai4">
    <div class="rail-head"><div><h2>재직자 AI 실무교육 4시간 무료</h2><p>경기 앵커사업 · 주관 한세대학교 경영학과 · 앵커사업단 · 운영 텐엑스코칭컨설팅</p></div><a href="#ask">신청 문의 →</a></div>
    <ol class="steps">
      <li><b>AI와 일 잘하는 4가지 기본 설정</b><p>맞춤 지침, 메모리, 학습 제외, 프로젝트. 결과물: 내 직무용 맞춤 지침</p></li>
      <li><b>요청문 쓰기와 다시 요청하기</b><p>엑셀 데이터로 현황 보고, 회의 기록으로 공유 메일 만들기</p></li>
      <li><b>출처 있는 자료 조사와 보고서 초안</b><p>기관명, 발행연도, 원문 링크까지 확인하고 초안 작성</p></li>
      <li><b>보고서를 슬라이드 3장으로</b><p>회사 양식에 옮기고 다음 주에 AI로 해 볼 업무 정하기</p></li>
    </ol>
    <p class="note">대상은 경기도 소재 기업 재직자입니다. 20명 이상 단체는 회사로 방문하고, 개인과 소규모는 합동 회차로 진행합니다. 모집 일정은 문의해 주세요.</p>
  </section>
'''
    body += rail("class", "곧 올라오는 강의", "코칭 심화 클래스를 열기 전에 짧은 입문 강의부터 올립니다. 제목과 가격은 바뀔 수 있습니다.", [
        card("#ask", "lav", "코칭이 처음인<br>분을 위한 첫 강의", "이범석 교수", "코칭 입문 강의", "코칭이 상담이나 컨설팅과 어떻게 다른지부터 짚습니다.", [S_, ("무료 예정", "free")], badge="오픈 예정", who="이범석"),
        card("#ask", "sky", "자격 준비,<br>어디서부터 할까", "박세연", "코치 자격 로드맵", "KAC, KPC, ICF 자격의 순서와 준비 방법을 정리합니다.", [S_, ("990원 예정", "")], badge="오픈 예정", who="박세연"),
        card("#ask", "peach", "포트폴리오,<br>이것부터 고치세요", "박세연", "포트폴리오 점검 강의", "서류에서 자주 떨어지는 포트폴리오의 공통점을 짚습니다.", [S_, ("무료 예정", "free")], badge="오픈 예정"),
    ], ("#ask", "오픈 알림 신청"), "c3")
    page("free.html", "무료 자료 | 텐엑스 코칭컨설팅", "DISC 진단, 재직자 AI 실무교육 4시간 무료, 교육 과정 브로셔. 텐엑스 코칭컨설팅의 무료 자료.", body, "free.html")


if __name__ == "__main__":
    for fn in (build_home, build_company, build_lab, build_corporate, build_coaching, build_career, build_make, build_people, build_books, build_free, build_inquiry, build_career_inquiry, build_certification, build_cert_inquiry, build_privacy, build_member):
        fn()
    print("built 20 pages")
