텐엑스 홈페이지 배포 안내
================================

[ 이 폴더 구성 ]
- index.html .............. 메인 홈페이지 (회사소개 · 교육영역 · 강의영상 · 수행실적 · 강사진 · 문의)
- img/ .................... 사진/영상/파비콘 폴더 (hero.jpg, about.jpg, park.jpg, favicon.svg 등)
- tenx-ai/index.html ...... AI 교육 문의 페이지 (커리큘럼 · 문의 폼)
- tenx-biz/index.html ..... 직무 · 기업교육 문의 페이지 (커리큘럼 · 문의 폼)

배포는 이 "tenx-site" 폴더를 통째로 올리면 됩니다. (폴더 구조 그대로 유지)


[ 문의 접수 방식 ]
- 메인 홈페이지의 "교육 문의"는 위 두 문의 페이지로 연결됩니다.
- 문의 폼 제출 내역은 구글 시트로 자동 접수됩니다 (구글 앱스스크립트 연동, 이미 설정됨).
- 별도 폼 서비스(Netlify Forms 등) 설정이 필요 없습니다.


[ 사진 · 영상 넣기 ]
- img 폴더 안내 파일(_이미지영상_넣는법.txt)을 참고하세요.
- 강의 현장 영상: img 폴더에 lecture.mp4 를 넣으면 홈페이지 "강의 현장 스케치"에서 재생됩니다.
- 강사 사진: img 폴더에 kwak.jpg, kimyh.jpg 등 파일명에 맞춰 넣으면 자동 표시됩니다.
  (배포 시 img 폴더에 함께 올려야 화면에 나옵니다.)


[ 가장 쉬운 배포 : Netlify Drop (무료, 약 2분) ]
1. 브라우저에서 netlify.com 접속 → 우측 상단 Sign up → 구글 계정으로 가입/로그인
2. app.netlify.com/drop 접속
3. 이 "tenx-site" 폴더를 통째로 브라우저 창 안으로 드래그 앤 드롭
4. 잠시 후 임시 주소 발급 (예: shiny-tenx-1234.netlify.app) → 클릭하면 바로 공개됨
5. 주소 바꾸기 : 상단 Site configuration → Change site name → tenx 입력 → tenx.netlify.app
6. (선택) 자체 도메인 : Domain management → Add a custom domain → 보유 도메인 입력 후
   안내대로 도메인 관리사이트에서 DNS(CNAME) 값 등록


[ 대안 배포 서비스 (모두 무료, 폴더 드래그) ]
- Vercel (vercel.com) : 빠름
- Cloudflare Pages : 안정적, 무료 도메인
- GitHub Pages : 깃허브 저장소 필요
※ 게시판/회원/관리자 편집 같은 운영 기능까지 필요하면 아임웹 · 윅스 같은 빌더(유료)를 고려하세요.


문의 : 텐엑스코칭컨설팅 · 010-3226-2008 · tenxcnc@gmail.com
