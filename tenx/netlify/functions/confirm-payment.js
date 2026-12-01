// 결제 승인 : 토스 결제창이 끝난 뒤 서버에서 금액을 대조하고 승인한다.
// Netlify 환경 변수 : SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, TOSS_SECRET_KEY
const json = (status, body) => ({ statusCode: status, headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });

exports.handler = async (event) => {
  if (event.httpMethod !== "POST") return json(405, { message: "POST only" });
  const { SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, TOSS_SECRET_KEY } = process.env;
  if (!SUPABASE_URL || !SUPABASE_SERVICE_ROLE_KEY || !TOSS_SECRET_KEY) return json(500, { message: "결제 서버 설정이 끝나지 않았습니다." });

  let body;
  try { body = JSON.parse(event.body || "{}"); } catch { return json(400, { message: "잘못된 요청입니다." }); }
  const { paymentKey, orderId, amount } = body;
  const token = (event.headers.authorization || "").replace(/^Bearer /i, "");
  if (!paymentKey || !orderId || !Number.isFinite(amount) || !token) return json(400, { message: "잘못된 요청입니다." });

  const sb = (path, init = {}) => fetch(`${SUPABASE_URL}${path}`, { ...init, headers: { apikey: SUPABASE_SERVICE_ROLE_KEY, Authorization: `Bearer ${SUPABASE_SERVICE_ROLE_KEY}`, "Content-Type": "application/json", ...(init.headers || {}) } });

  // 1) 로그인한 본인인지 확인
  const who = await fetch(`${SUPABASE_URL}/auth/v1/user`, { headers: { apikey: SUPABASE_SERVICE_ROLE_KEY, Authorization: `Bearer ${token}` } });
  if (!who.ok) return json(401, { message: "로그인이 필요합니다." });
  const user = await who.json();

  // 2) 주문을 DB에서 읽어 주인과 금액을 대조
  const res = await sb(`/rest/v1/orders?id=eq.${encodeURIComponent(orderId)}&select=*`);
  const [order] = res.ok ? await res.json() : [];
  if (!order || order.user_id !== user.id) return json(404, { message: "주문을 찾지 못했습니다." });
  if (order.status === "paid") return json(200, { orderName: order.product_name, amount: order.amount });
  if (order.amount !== amount) return json(400, { message: "결제 금액이 주문 금액과 다릅니다." });

  // 3) 토스페이먼츠 승인
  const toss = await fetch("https://api.tosspayments.com/v1/payments/confirm", {
    method: "POST",
    headers: { Authorization: "Basic " + Buffer.from(TOSS_SECRET_KEY + ":").toString("base64"), "Content-Type": "application/json" },
    body: JSON.stringify({ paymentKey, orderId, amount }),
  });
  const pay = await toss.json();
  if (!toss.ok) {
    await sb(`/rest/v1/orders?id=eq.${encodeURIComponent(orderId)}`, { method: "PATCH", body: JSON.stringify({ status: "failed" }) });
    return json(400, { message: pay.message || "결제 승인에 실패했습니다." });
  }

  // 4) 주문을 결제 완료로 기록
  await sb(`/rest/v1/orders?id=eq.${encodeURIComponent(orderId)}`, { method: "PATCH", body: JSON.stringify({ status: "paid", payment_key: paymentKey, method: pay.method || null, paid_at: pay.approvedAt || new Date().toISOString() }) });
  return json(200, { orderName: order.product_name, amount: order.amount });
};
