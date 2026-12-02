"""텐엑스 제안서 템플릿 3종 생성 : tenx 폴더에서 python3 tools/build_proposals.py"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

H = lambda s: RGBColor.from_string(s)
FONT = "맑은 고딕"
SW, SH, M = 13.333, 7.5, 0.7
W = SW - 2 * M

THEMES = {
    # 홈페이지 기본 톤 : 흰 바탕, 파란 강조
    "A_클린화이트": dict(bg="FFFFFF", ink="1B2A46", ink2="56627A", ink3="8A94A6", ac="3D6BEF", soft="F6F8FB", line="E2E7EE",
                    cover="FFFFFF", cover_ink="1B2A46", cover_sub="56627A", card="FFFFFF", radius=0.05, style="clean"),
    # 프로필 페이지 톤 : 네이비 표지와 간지, 본문은 흰 바탕
    "B_네이비에디토리얼": dict(bg="FFFFFF", ink="101A30", ink2="56627A", ink3="8D99B2", ac="3D6BEF", soft="F5F7FA", line="DDE3EC",
                      cover="101A30", cover_ink="FFFFFF", cover_sub="C9D2E3", card="F5F7FA", radius=0.0, style="navy"),
    # 대상별 카드 톤 : 연한 파스텔 박스
    "C_소프트파스텔": dict(bg="FFFFFF", ink="1B2A46", ink2="56627A", ink3="8A94A6", ac="3D6BEF", soft="F6F8FB", line="E8ECF2",
                    cover="EAF1FF", cover_ink="1B2A46", cover_sub="56627A", card="EAF1FF", radius=0.12, style="pastel"),
}
PASTEL = ["EAF1FF", "F1ECFF", "E6F6EE", "FFF1E5"]
PASTEL_INK = ["2F56C9", "5E43C7", "157A51", "B5591A"]


class Deck:
    def __init__(self, name, t):
        self.t = t; self.name = name; self.n = 0
        self.p = Presentation(); self.p.slide_width = Inches(SW); self.p.slide_height = Inches(SH)

    def font(self, run, size, bold, color):
        run.font.size = Pt(size); run.font.bold = bold; run.font.color.rgb = H(color); run.font.name = FONT
        rPr = run._r.get_or_add_rPr()
        for tag in ("a:ea", "a:cs"):
            el = rPr.find(qn(tag))
            if el is None:
                el = rPr.makeelement(qn(tag), {}); rPr.append(el)
            el.set("typeface", FONT)

    def text(self, sl, x, y, w, h, lines, size=14, bold=False, color=None, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, ls=1.25, gap=0):
        tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame; tf.word_wrap = True
        tf.vertical_anchor = anchor; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        if isinstance(lines, str): lines = [lines]
        for i, ln in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align; p.line_spacing = ls; p.space_after = Pt(gap)
            t_, s_, b_, c_ = ln if isinstance(ln, tuple) else (ln, size, bold, color or self.t["ink"])
            r = p.add_run(); r.text = t_; self.font(r, s_, b_, c_ or self.t["ink"])
        return tb

    def box(self, sl, x, y, w, h, fill, line=None, radius=None):
        r = self.t["radius"] if radius is None else radius
        s = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        if r: s.adjustments[0] = r
        s.fill.solid(); s.fill.fore_color.rgb = H(fill)
        if line: s.line.color.rgb = H(line); s.line.width = Pt(0.75)
        else: s.line.fill.background()
        s.shadow.inherit = False
        return s

    def rule(self, sl, x, y, w, color=None, wt=0.75):
        ln = sl.shapes.add_connector(1, Inches(x), Inches(y), Inches(x + w), Inches(y)); ln.line.color.rgb = H(color or self.t["line"]); ln.line.width = Pt(wt)

    def blank(self, bg=None):
        sl = self.p.slides.add_slide(self.p.slide_layouts[6]); self.n += 1
        f = sl.background.fill; f.solid(); f.fore_color.rgb = H(bg or self.t["bg"])
        return sl

    def logo(self, sl, x, y, h=0.34, on_dark=False):
        if on_dark:  # 로고 색은 바꾸지 않는다. 어두운 바탕에서는 흰 칩 위에 올린다.
            self.box(sl, x - 0.16, y - 0.1, h * 1.77 + 1.2, h + 0.2, "FFFFFF", radius=0.5)
        sl.shapes.add_picture("img/logo-mark-light.png", Inches(x), Inches(y), height=Inches(h))
        self.text(sl, x + h * 1.77 + 0.1, y, 1.2, h, "TENX", 14, True, "1B2A46", anchor=MSO_ANCHOR.MIDDLE)

    def frame(self, no, title, lead=None):
        t = self.t; sl = self.blank()
        if t["style"] == "navy":
            self.box(sl, 0, 0, 0.28, SH, t["cover"], radius=0)
            self.text(sl, M, 0.55, 1, 0.3, no, 13, True, t["ac"])
            self.text(sl, M, 0.85, W, 0.7, title, 30, True)
            self.rule(sl, M, 1.72, W, t["ink"], 1.5)
        elif t["style"] == "pastel":
            b = self.box(sl, M, 0.55, 0.62, 0.62, t["ac"], radius=0.5); tf = b.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf.margin_left = tf.margin_right = 0
            p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = no; self.font(r, 14, True, "FFFFFF")
            self.text(sl, M + 0.85, 0.55, W - 0.85, 0.62, title, 28, True, anchor=MSO_ANCHOR.MIDDLE)
        else:
            self.text(sl, M, 0.5, 3, 0.3, no + "  ·  TENX PROPOSAL", 11, True, t["ac"])
            self.text(sl, M, 0.82, W, 0.7, title, 30, True)
            self.rule(sl, M, 1.7, W)
        if lead: self.text(sl, M, 1.95 if t["style"] != "pastel" else 1.5, W, 0.5, lead, 15, False, t["ink2"])
        self.logo(sl, M, SH - 0.62, 0.26)
        self.text(sl, SW - M - 5, SH - 0.6, 5, 0.26, f"[고객사명] 교육 제안서   {self.n:02d}", 10, False, t["ink3"], align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
        return sl

    def card(self, sl, x, y, w, h, i=0):
        t = self.t
        if t["style"] == "pastel": return self.box(sl, x, y, w, h, PASTEL[i % 4])
        if t["style"] == "navy": return self.box(sl, x, y, w, h, t["card"])
        return self.box(sl, x, y, w, h, "FFFFFF", t["line"])

    def acc(self, i=0):
        return PASTEL_INK[i % 4] if self.t["style"] == "pastel" else self.t["ac"]

    # ── 장표
    def cover(self):
        t = self.t; sl = self.blank(t["cover"]); dark = t["style"] == "navy"
        if t["style"] == "clean": self.box(sl, 0, 0, SW, 0.16, t["ac"], radius=0)
        if t["style"] == "pastel":
            self.box(sl, 8.6, 1.3, 4.0, 4.9, "FFFFFF", radius=0.08)
            for i, (a, b) in enumerate([("대상", "[팀장 30명]"), ("기간", "[2일 16시간]"), ("방식", "[집합 · 실습 중심]")]):
                self.text(sl, 9.0, 1.75 + i * 1.45, 3.2, 1.2, [(a, 12, True, t["ac"]), (b, 20, True, t["ink"])], gap=4)
        self.logo(sl, M, 0.7, 0.4, dark)
        self.text(sl, M, 2.35, 8.5, 0.4, "교육 제안서  ·  PROPOSAL", 13, True, t["ac"] if not dark else "8D99B2")
        self.text(sl, M, 2.8, 7.6 if t["style"] == "pastel" else 10.5, 2.0, ["[고객사명]", "[과정명을 적습니다]"], 40, True, t["cover_ink"], ls=1.15)
        self.text(sl, M, 5.0, 7.6, 0.5, "[한 줄 요약: 누구를 위해, 무엇이 달라지는 과정인지]", 16, False, t["cover_sub"])
        self.rule(sl, M, 6.25, W if t["style"] != "pastel" else 7.4, "3A4763" if dark else t["line"])
        self.text(sl, M, 6.42, 8, 0.5, ["텐엑스 코칭컨설팅  ·  대표 박세연", "[제안일 2026. 00. 00.]  ·  010-3226-2008  ·  tenxcnc@gmail.com"], 11.5, False, t["cover_sub"], gap=2)

    def toc(self):
        sl = self.frame("00", "목차")
        items = ["제안 배경", "교육 목표", "커리큘럼", "진행 방식", "강사 소개", "일정과 견적", "텐엑스 소개"]
        for i, it in enumerate(items):
            x = M + (i % 2) * (W / 2 + 0.2); y = 2.3 + (i // 2) * 1.05
            self.text(sl, x, y, 0.9, 0.6, f"{i+1:02d}", 26, True, self.acc(i))
            self.text(sl, x + 1.0, y + 0.08, 4.5, 0.5, it, 20, True)
            self.rule(sl, x, y + 0.82, W / 2 - 0.2)

    def divider(self, no, title, sub):
        t = self.t
        if t["style"] == "navy":
            sl = self.blank(t["cover"]); self.text(sl, M, 2.2, 4, 1.5, no, 88, True, t["ac"])
            self.text(sl, M, 4.0, W, 0.9, title, 38, True, "FFFFFF"); self.text(sl, M, 4.95, W, 0.5, sub, 17, False, "C9D2E3")
        elif t["style"] == "pastel":
            sl = self.blank(PASTEL[int(no) % 4]); self.box(sl, M, 2.2, W, 3.1, "FFFFFF", radius=0.1)
            self.text(sl, M + 0.6, 2.75, 3, 0.5, "PART " + no, 14, True, self.acc(int(no))); self.text(sl, M + 0.6, 3.2, W - 1.2, 0.9, title, 36, True)
            self.text(sl, M + 0.6, 4.2, W - 1.2, 0.5, sub, 16, False, t["ink2"])
        else:
            sl = self.blank(t["soft"]); self.text(sl, M, 2.6, 3, 0.4, "PART " + no, 14, True, t["ac"])
            self.text(sl, M, 3.05, W, 0.9, title, 38, True); self.rule(sl, M, 4.15, 1.2, t["ac"], 3); self.text(sl, M, 4.4, W, 0.5, sub, 17, False, t["ink2"])

    def background(self):
        sl = self.frame("01", "제안 배경", "[고객사가 지금 겪는 상황을 한두 문장으로 적습니다]"); t = self.t; cw = (W - 0.6) / 3
        for i, (h, b) in enumerate([("현재 상황", "[현장에서 확인한 사실을 적습니다. 사전 설문이나 인터뷰 결과가 있으면 숫자로 씁니다.]"),
                                    ("문제", "[그 상황이 왜 문제인지, 그대로 두면 어떤 일이 생기는지 적습니다.]"),
                                    ("필요한 것", "[이번 교육으로 해결하려는 것을 한 가지로 좁혀 적습니다.]")]):
            x = M + i * (cw + 0.3); self.card(sl, x, 2.75, cw, 3.35, i)
            self.text(sl, x + 0.35, 3.05, cw - 0.7, 0.4, f"0{i+1}", 13, True, self.acc(i))
            self.text(sl, x + 0.35, 3.4, cw - 0.7, 0.5, h, 20, True)
            self.text(sl, x + 0.35, 4.05, cw - 0.7, 1.9, b, 13.5, False, t["ink2"], ls=1.45)

    def goals(self):
        sl = self.frame("02", "교육 목표", "교육이 끝난 뒤 참가자가 할 수 있게 되는 것"); t = self.t
        for i, (h, b) in enumerate([("[목표 1]", "[행동으로 확인할 수 있게 적습니다. 예) 주간 보고서 초안을 AI로 10분 안에 만든다]"),
                                    ("[목표 2]", "[측정 방법을 함께 적습니다. 예) 사후 과제 제출, 4주 뒤 실천 점검]"),
                                    ("[목표 3]", "[조직에 남는 것을 적습니다. 예) 부서별 프롬프트 모음, 실습 결과물]")]):
            y = 2.75 + i * 1.15
            self.card(sl, M, y, W, 0.98, i)
            self.text(sl, M + 0.4, y, 0.8, 0.98, f"0{i+1}", 22, True, self.acc(i), anchor=MSO_ANCHOR.MIDDLE)
            self.text(sl, M + 1.3, y, 3.2, 0.98, h, 18, True, anchor=MSO_ANCHOR.MIDDLE)
            self.text(sl, M + 4.6, y, W - 5.0, 0.98, b, 13.5, False, t["ink2"], anchor=MSO_ANCHOR.MIDDLE, ls=1.35)

    def curriculum(self):
        sl = self.frame("03", "커리큘럼", "[총 0일 00시간 · 대상 00명 · 집합 / 온라인]"); t = self.t
        cols = [("모듈", 2.6), ("주요 내용", 5.6), ("방법", 2.2), ("시간", W - 10.4)]
        y = 2.7; x = M
        self.box(sl, M, y, W, 0.5, t["ink"] if t["style"] != "pastel" else t["ac"], radius=0.0 if t["style"] != "pastel" else 0.2)
        for c, w in cols:
            self.text(sl, x + 0.25, y, w - 0.3, 0.5, c, 12.5, True, "FFFFFF", anchor=MSO_ANCHOR.MIDDLE); x += w
        rows = [("[1. 모듈명]", "[다루는 내용을 두세 가지로 적습니다]", "[강의 · 실습]", "[2H]"), ("[2. 모듈명]", "[귀사 업무 사례로 하는 실습을 적습니다]", "[실습 · 토의]", "[3H]"),
                ("[3. 모듈명]", "[결과물이 무엇인지 적습니다]", "[조별 과제]", "[2H]"), ("[4. 마무리]", "[실천 계획과 사후 과제를 적습니다]", "[발표 · 피드백]", "[1H]")]
        for r, row in enumerate(rows):
            yy = y + 0.5 + r * 0.78; x = M
            if r % 2 == 1: self.box(sl, M, yy, W, 0.78, t["soft"], radius=0.0)
            for k, ((c, w), v) in enumerate(zip(cols, row)):
                self.text(sl, x + 0.25, yy, w - 0.3, 0.78, v, 13.5 if k == 0 else 12.5, k == 0, t["ink"] if k == 0 else t["ink2"], anchor=MSO_ANCHOR.MIDDLE); x += w
            self.rule(sl, M, yy + 0.78, W)

    def method(self):
        sl = self.frame("04", "진행 방식", "기성 과정을 그대로 가져오지 않고, 귀사 업무에 맞춰 새로 만듭니다."); t = self.t; cw = (W - 0.9) / 4
        steps = [("사전 설문", "참가자의 업무와 수준을 먼저 확인합니다"), ("맞춤 설계", "귀사 업무 사례로 교안과 실습 자료를 만듭니다"),
                 ("교육 진행", "강의는 짧게, 직접 해 보는 시간은 길게 잡습니다"), ("사후 정리", "결과 보고서와 실습 자료를 정리해 드립니다")]
        for i, (h, b) in enumerate(steps):
            x = M + i * (cw + 0.3); self.card(sl, x, 2.8, cw, 3.1, i)
            self.text(sl, x + 0.3, 3.1, cw - 0.6, 0.6, f"STEP {i+1}", 12, True, self.acc(i))
            self.text(sl, x + 0.3, 3.5, cw - 0.6, 0.5, h, 19, True)
            self.text(sl, x + 0.3, 4.15, cw - 0.6, 1.6, b, 13, False, t["ink2"], ls=1.45)

    def instructor(self):
        sl = self.frame("05", "강사 소개"); t = self.t
        sl.shapes.add_picture("img/park.jpg", Inches(M), Inches(2.25), Inches(2.9), Inches(3.625))
        x = M + 3.4
        self.text(sl, x, 2.25, 6, 0.5, [("박세연", 26, True, t["ink"])])
        self.text(sl, x, 2.85, W - 3.4, 0.35, "TENX 코칭컨설팅 대표 · 대표 코치  |  ICF PCC · CSS, KPC, EMCC Senior Practitioner", 12, True, t["ac"])
        self.text(sl, x, 3.4, W - 3.4, 2.5, ["· 기업 교육과 코칭, 취업 컨설팅 23년", "· 롯데그룹 사내강사 양성과정, 포레시아코리아 AI 역량강화 워크숍 (2026)",
                                             "· 한국산업인력공단 · KG에듀원 재직자 AI 활용 과정 개발과 강의", "· 서울시 청년취업사관학교 전담 컨설턴트 (2022~)",
                                             "· 경희대 경영대학원 코칭사이언스 석사, 2023 서울특별시장 표창", "[과정에 함께하는 강사가 있으면 아래에 추가합니다]"], 13.5, False, t["ink2"], ls=1.3, gap=5)

    def quote(self):
        sl = self.frame("06", "일정과 견적"); t = self.t; half = W / 2 - 0.2
        self.text(sl, M, 2.2, half, 0.4, "진행 일정", 16, True)
        for i, (a, b) in enumerate([("[D-21]", "사전 미팅, 설문 발송"), ("[D-14]", "커리큘럼 확정"), ("[D-3]", "교안 · 실습 자료 전달"), ("[D-day]", "교육 진행"), ("[D+7]", "결과 보고서 제출")]):
            y = 2.75 + i * 0.6; self.text(sl, M, y, 1.3, 0.5, a, 13, True, t["ac"], anchor=MSO_ANCHOR.MIDDLE)
            self.text(sl, M + 1.4, y, half - 1.4, 0.5, b, 13.5, False, t["ink2"], anchor=MSO_ANCHOR.MIDDLE); self.rule(sl, M, y + 0.55, half)
        x = M + W / 2 + 0.2; self.card(sl, x, 2.2, half, 3.75, 0)
        self.text(sl, x + 0.4, 2.45, half - 0.8, 0.4, "견적", 16, True)
        for i, (a, b) in enumerate([("강의료", "[0,000,000원]"), ("교안 · 자료 개발", "[000,000원]"), ("사전 진단 · 결과 보고", "[포함]"), ("부가세", "[별도]")]):
            y = 3.0 + i * 0.5; self.text(sl, x + 0.4, y, 3, 0.45, a, 13.5, False, t["ink2"], anchor=MSO_ANCHOR.MIDDLE)
            self.text(sl, x + 0.4, y, half - 0.8, 0.45, b, 13.5, True, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
        self.rule(sl, x + 0.4, 5.1, half - 0.8, t["ink"], 1.25)
        self.text(sl, x + 0.4, 5.2, 3, 0.55, "합계", 15, True, anchor=MSO_ANCHOR.MIDDLE)
        self.text(sl, x + 0.4, 5.2, half - 0.8, 0.55, "[0,000,000원]", 22, True, t["ac"], align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
        self.text(sl, M, 6.2, W, 0.3, "[견적 유효 기간과 변경 조건을 적습니다]", 11, False, t["ink3"])

    def about(self):
        sl = self.frame("07", "텐엑스 소개", "기업 교육, 코칭, 취업 컨설팅. 주제마다 그 분야에서 일해 온 사람이 맡습니다."); t = self.t; cw = (W - 0.9) / 4
        for i, (h, b) in enumerate([("AI 실무 교육", "배운 그날 업무에 쓰는 실습형 교육"), ("리더십 · 조직 소통", "팀장 코칭, 의사소통과 협업, 사내강사 양성"),
                                    ("코칭", "국제 인증 코치의 1:1 코칭과 코치 심화 과정"), ("취업 · 커리어", "IT 직무 포트폴리오 컨설팅과 전직지원")]):
            x = M + i * (cw + 0.3); self.card(sl, x, 2.8, cw, 1.9, i)
            self.text(sl, x + 0.3, 3.05, cw - 0.6, 0.5, h, 17, True, self.acc(i) if t["style"] == "pastel" else t["ink"])
            self.text(sl, x + 0.3, 3.6, cw - 0.6, 1.0, b, 12.5, False, t["ink2"], ls=1.4)
        self.text(sl, M, 5.05, W, 0.3, "함께한 곳", 12, True, t["ac"])
        self.text(sl, M, 5.4, W, 0.8, "롯데그룹 · 포레시아코리아 · 현대자동차 · 기아 · LS그룹 · 한국투자증권 · BGF리테일 · 한국산업인력공단 · 서울경제진흥원 · 한국공항공사 외", 13, False, t["ink2"], ls=1.5)

    def closing(self):
        t = self.t; dark = t["style"] == "navy"; sl = self.blank(t["cover"])
        self.logo(sl, M, 0.7, 0.4, dark)
        self.text(sl, M, 2.7, W, 1.6, ["궁금한 점은 편하게 물어봐 주세요.", "귀사 상황에 맞춰 다시 조정하겠습니다."], 32, True, t["cover_ink"], ls=1.3)
        self.rule(sl, M, 5.0, W, "3A4763" if dark else t["line"])
        self.text(sl, M, 5.25, W, 1.0, [("박세연  ·  TENX 코칭컨설팅 대표", 15, True, t["cover_ink"]), ("010-3226-2008  ·  tenxcnc@gmail.com", 14, False, t["cover_sub"]),
                                        ("경기도 부천시 원미구 석천로 13, 광명빌딩 506호", 12, False, t["cover_sub"])], gap=4)

    def build(self):
        self.cover(); self.toc(); self.divider("01", "제안 배경과 목표", "왜 지금 이 교육이 필요한지 정리했습니다")
        self.background(); self.goals(); self.divider("02", "교육 설계", "무엇을, 어떤 순서로, 어떻게 진행하는지")
        self.curriculum(); self.method(); self.instructor(); self.quote(); self.about(); self.closing()
        out = f"proposal/TENX_제안서_템플릿_{self.name}.pptx"; self.p.save(out); return out


if __name__ == "__main__":
    for name, t in THEMES.items(): print(Deck(name, t).build())
