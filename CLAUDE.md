# 텐엑스(TENX) 코칭컨설팅 홈페이지 작업 지침

이 저장소에서 텐엑스 회사 홈페이지, 대표 프로필, 제안서를 만든다. 새 세션은 이 파일부터 읽고 시작한다.
대표는 박세연. 대화는 한국어로 한다. 공개 저장소이므로 개인 연락처나 내부 계획을 커밋하지 않는다.

## 폴더 구조

| 경로 | 내용 |
|---|---|
| `index.html` (저장소 루트) | DISC 행동유형 진단. 홈페이지와 별개, 건드리지 않는다 |
| `tenx/index-v3.html` 외 | **현재 메인 버전(밝은 진열형)**. 직접 고치지 말고 생성기로 만든다 |
| `tenx/index.html` | 블랙 버전 (순수 #000, 네온 #B4FF39는 글자·버튼에만, 번짐·그라데이션 금지) |
| `tenx/index-light.html` | 화이트 버전 (강조 #06439E) |
| `tenx/tenx-ai/`, `tenx/tenx-biz/` | 예전 어두운 문의 페이지. 블랙·화이트 버전 전용 |
| `tenx/assets/` | `v3.css` 메인 스타일, `v3.js`, `profile.css`, `app.js`·`app-config.js`(회원·결제) |
| `tenx/img/` | 사이트 이미지. `field/` 현장 사진, `logos/` 고객사 로고, `seocho/` 서초 소개서, `stock/` Unsplash 무료 사진(2026.12 개편 홈·회사 소개·LAB) |
| `tenx/tools/` | 생성기 (아래 명령) |
| `tenx/profile/`, `tenx/proposal/` | 대표 프로필 PPT, 제안서 템플릿 3종 |
| `tenx/setup/` | Supabase SQL, 회원·결제 연결 안내 |
| `tenx/netlify/functions/` | 결제 승인 함수 (토스페이먼츠) |
| `tenx/_source/` | 예전 작업물과 원본 자료 보관. 목록은 `tenx/_source/MANIFEST.md` |
| `skills/homepage-master/` | 홈페이지 제작 마스터 스킬 |

## 구글 드라이브 작업 폴더

결과물과 비공개 원본은 대표 구글 드라이브의 **`_텐엑스_홈페이지_작업실`** 폴더(ID 1no2Uz7yyan43KvteNIAPzvFJdxOMz-eJ)에 저장한다.
- `01_결과물` (1v6AtZL1ZeZJ1rMdOPTgtWy1hOmNetfKk): 새로 만든 PPT, 제안서 등은 여기에도 올린다
- `02_원본자료` (11xfNH4NV0vZHwbTQzGwm-pioCzcR5tD7) 아래 `문서`, `사진`: 개인정보·얼굴이 있는 원본. 공개 저장소에 넣지 않는다
- `03_백업` (1aPZuV8Hy8ZeDu0VryARm-XnOWgb7jfjH): 아임웹 백업
대표가 드라이브에 새 폴더를 만들 때는 이름 앞에 `_`를 붙여 목록 맨 위에 오게 한다.
드라이브 연결 도구는 Claude가 만든 파일만 고칠 수 있다. 10MB 넘는 파일은 내려받을 수 없다.

## 만드는 명령 (모두 `tenx` 폴더에서)

```
python3 tools/build_v3.py                              # 밝은 버전 전 페이지 (index-v3, company, lab, corporate, coaching, certification, cert-inquiry, career, career-inquiry, make, people, free, inquiry, privacy, terms, login, signup, mypage, admin, checkout, pay-*)
PYTHONPATH=tools python3 tools/build_profile_web.py    # profile.html, card.html, park-seyeon.vcf
PYTHONPATH=tools python3 tools/build_profile_ppt.py    # profile/박세연_강사프로필_2026.12.pptx
python3 tools/build_proposals.py                       # proposal/ 제안서 템플릿 3종
python3 tools/build_deploy.py                          # 저장소 루트 dist/ : 배포용 폴더 (공개 파일만)
```
**배포는 반드시 `dist` 폴더만 올린다.** 올린 폴더의 모든 파일이 주소를 갖기 때문이다. `build_deploy.py`가 공개 페이지 20개와 그 페이지가 쓰는 이미지만 담고, `_source`·`setup`·`tools`·`proposal`·블랙/화이트 버전·예전 문의 페이지·회원/결제 화면(연결 전)은 뺀다. 하단 "로그인" 링크도 dist에서는 지운다. 페이지를 고친 뒤에는 생성기 → `build_deploy.py` 순서로 다시 만든다. 회원·결제를 연결하면 `PAGES`에 해당 페이지와 `assets/app*.js`, `netlify/functions`를 추가한다.
대표 프로필 내용은 `tools/profile_data.py` 한 곳에서 고치면 웹·명함·PPT에 모두 반영된다.
강사진은 `build_v3.py`의 `CREW`(사람들 페이지, 이름·직함·분야·탭·대표 이력 2~3줄)와 `TEAM`(다른 페이지의 짧은 카드)을 고친다. 사람들 카드에는 상세 프로필을 넣지 않고 높이를 맞춘다. 도서는 `build_books()`(books.html).

미리보기: https://claude.ai/artifact/V4xjBxZqNm4yi8uiP4jNQd (밝은 버전), https://claude.ai/artifact/6uoB6pfXsmu6W695s687Vt (블랙·화이트)
미리보기용 복사본은 `index-v3.html`을 `index.html`로, `../index.html`을 `free.html`로 바꿔 올린다.

## 반드시 지킬 것

- **로고 색은 절대 바꾸지 않는다.** 배경 제거와 크기 조정만 한다. 어두운 바탕에는 흰 칩 위에 올린다.
- **사진 속 참가자 얼굴은 모두 흐리게 처리한다.** 강사 본인만 예외. 수어 통역사 등 제3자는 잘라낸다.
- **없는 숫자·후기·실적을 만들지 않는다.** 근거 없는 수치(예: 누적 수강생 5,000+)는 빼고, 모르는 것은 "오픈 예정"·"출간 준비 중"처럼 사실대로 적는다.
- 제안·방향 질문은 의견을 먼저 내고 승인 후 진행한다. 직접 지시는 바로 실행한다.
- 새 CSS 클래스는 기존 이름과 겹치는지 먼저 확인한다 (`.band`, `.who`, `.faces` 충돌 전례).
- 글은 쉬운 한국어, AI 티 나는 표현 금지. `word-break: keep-all`.
- **사례(프로젝트) 카드 쓰는 법** (2026.12 대표 지정): 위 작은 글씨는 "기관 · 연도", 제목은 무엇을 했는지, 본문은 다룬 내용, 하단 태그 두 개는 **"대상"과 "분야"**(예: 기업 · 재직자 / AI 교육, 대학 · 공공 / 아이디어 · 창업 캠프, 기업 / 브랜드 컨설팅 · 홍보 대행). **횟수·인원 같은 숫자는 쓰지 않는다.** 홈의 사례 구역 이름은 "TENX NOW".
- 변경 후 `tools` QA(가로 넘침, 깨진 이미지·링크)를 PC 1360px, 모바일 390px에서 확인한다.

## 확정된 사실

- 주소는 **경기도 부천시 원미구 석천로 13, 광명빌딩 506호**로 통일 (브로셔 이미지의 장말로 137은 원본 수정 필요).
- 사업자등록번호 567-21-01356, 연락처 010-3226-2008, tenxcnc@gmail.com
- 박세연 자격: ICF PCC(2027.11까지), **ICF CSS 보유(2026.12 인증, 2029.11까지)**, **ICF MCS 심사 중**, KPC, EMCC Senior Practitioner. 경력 23년(2002~).
- 한국코치협회 2026 올해의 코칭 도서상 비즈니스·리더십 부문 최우수상은 **곽자향 『스스로 움직이는 팀』에만** 해당 (교보 링크).
- 『현장이 말하게 하라 - 침묵하는 조직을 바꾸는 코칭리더십』(민선규·곽자향, 이담북스)은 **2026.12.8 출간**, 교보 S000222193115. 표지는 교보 이미지. 『단단한 삶』(정선미 외)은 알라딘 링크.
- 사람들: 박세연(대표), 이범석 교수, 김영헌 교수, 곽자향 교육이사, 박미선 이사, 정선미 코치, 민선규 파트너 코치, 정진희·김하늘(라이브커머스·MD)·신해성·지주환 강사(사진·이력 대기). 계속 추가된다. **박민욱·전의진·김이화는 목록에서 제외.**
- 헤더 단체 사진은 `img/team.webp` 유지 (가운데 남성은 이범석 교수).
- 고객사 로고 띠에 포레시아(정식 로고 미확보), 성동구, 한국직업방송은 아직 없음.

## 진행 중 · 대표 확인 필요

- 회원·결제: Supabase와 토스페이먼츠 키를 받아야 동작. 비밀 키는 Netlify 환경 변수에만 넣는다. 순서는 `tenx/setup/README.md`.
- 통신판매업 신고번호, 이용약관·환불 규정 확정, 개인정보처리방침에 회원·결제 항목 추가.
- 강사 한마디는 사람들 페이지 개편(2026.12)으로 화면에서 뺐다. 박세연·곽자향·박미선 문구는 아임웹 원문.
- 고객사 로고, 서초 10개사 소개서, 포레시아 사례의 게시 허락.
- 배포: **https://tenxcnc.netlify.app** 공개(2026.12.14). Netlify 사이트 tenxcnc (ID 82eee312-6565-4bbe-9796-dec4345d5b73). 다시 올릴 때는 dist 내용만 임시 폴더에 복사하고 `publish = "."`인 netlify.toml을 넣어 Netlify deploy-site로 올린다. 도메인은 나중에 연결. 첫 화면은 밝은 버전(v3).
- 예전 아임웹 사이트는 호스팅 만료. 내용은 대표가 어사이드로 백업해 올려 주기로 함.
