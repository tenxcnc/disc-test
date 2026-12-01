# 회원 · 관리자 · 결제 연결 순서

화면과 코드는 준비되어 있습니다. 아래 계정과 키를 넣어야 실제로 동작합니다.

## 1. Supabase (회원 · 주문 저장)
1. supabase.com 에서 프로젝트를 만듭니다.
2. SQL Editor 에 `setup/supabase.sql` 내용을 통째로 붙여 넣고 실행합니다.
3. Project Settings > API 의 `Project URL` 과 `anon public` 키를 `assets/app-config.js` 에 넣습니다.
4. Authentication > URL Configuration 의 Site URL 에 홈페이지 주소를 넣습니다.
5. 홈페이지에서 대표 이메일로 회원가입한 뒤, SQL Editor 에서 실행합니다.
   `update public.profiles set is_admin = true where email = '대표 이메일';`

## 2. 토스페이먼츠 (결제)
1. 토스페이먼츠에 가입하고 전자결제 계약을 신청합니다. (심사 전에는 테스트 키로 시험할 수 있습니다)
2. 개발자센터의 `클라이언트 키` 를 `assets/app-config.js` 의 `tossClientKey` 에 넣습니다.
3. `시크릿 키` 는 파일에 넣지 않고 Netlify 환경 변수에만 넣습니다.

## 3. Netlify 환경 변수 (Site configuration > Environment variables)
- `SUPABASE_URL` : Supabase Project URL
- `SUPABASE_SERVICE_ROLE_KEY` : Supabase service_role 키 (비밀)
- `TOSS_SECRET_KEY` : 토스페이먼츠 시크릿 키 (비밀)

배포 폴더는 `tenx` 로 지정합니다. `netlify.toml` 이 결제 승인 함수(`netlify/functions/confirm-payment.js`) 위치를 알려 줍니다.

## 4. 상품 등록과 결제 주소
관리자 페이지 > 상품 탭에서 상품을 등록하면 `checkout.html?product=상품번호` 주소가 생깁니다. 이 주소를 강의 카드의 버튼에 연결합니다.

## 5. 공개 전 확인
- 테스트 키로 가입 → 로그인 → 결제 → 마이페이지 결제 내역 → 관리자 주문 목록까지 한 번 돌려 봅니다.
- 유료 판매를 시작하려면 통신판매업 신고가 필요합니다. 신고번호를 `terms.html` 에 적습니다.
