// 회원 · 결제 연결 설정. 값이 비어 있으면 회원가입, 로그인, 결제가 동작하지 않습니다.
// 여기에 넣는 값은 모두 "공개용" 키입니다. 비밀 키(service_role, 토스 시크릿 키)는 절대 넣지 마세요.
window.TENX_CONFIG = {
  supabaseUrl: "",      // 예) https://abcdefgh.supabase.co
  supabaseAnonKey: "",  // Supabase > Project Settings > API > anon public
  tossClientKey: ""     // 토스페이먼츠 > 개발자센터 > API 키 > 클라이언트 키
};
