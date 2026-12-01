"""박세연 대표 프로필 PPT 생성 : python3 tools/build_profile_ppt.py (tenx 폴더에서 실행)"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
import profile_data as D

INK = RGBColor(0x1B, 0x2A, 0x46); INK2 = RGBColor(0x56, 0x62, 0x7A); INK3 = RGBColor(0x8A, 0x94, 0xA6)
BLUE = RGBColor(0x3D, 0x6B, 0xEF); SOFT = RGBColor(0xF6, 0xF8, 0xFB); LINE = RGBColor(0xE2, 0xE7, 0xEE); WHITE = RGBColor(255, 255, 255)
FONT = "맑은 고딕"
prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
M = 0.6  # 좌우 여백
W = 13.333 - 2 * M


def font(run, size, bold=False, color=INK):
    run.font.size = Pt(size); run.font.bold = bold; run.font.color.rgb = color; run.font.name = FONT
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = rPr.makeelement(qn(tag), {}); rPr.append(el)
        el.set("typeface", FONT)


def text(sl, x, y, w, h, lines, size=12, bold=False, color=INK, gap=0, anchor=MSO_ANCHOR.TOP, align=PP_ALIGN.LEFT, ls=1.2):
    """lines : 문자열 또는 [(문자열, 크기, 굵게, 색)] 목록"""
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame
    tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    if isinstance(lines, str): lines = [lines]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.line_spacing = ls; p.space_after = Pt(gap)
        if isinstance(ln, tuple): t, s, b, c = ln
        else: t, s, b, c = ln, size, bold, color
        font(p.add_run(), s, b, c); p.runs[0].text = t
    return tb


def box(sl, x, y, w, h, fill=SOFT, line=None, radius=0.06):
    s = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.adjustments[0] = radius; s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None: s.line.fill.background()
    else: s.line.color.rgb = line; s.line.width = Pt(0.75)
    s.shadow.inherit = False
    return s


def rule(sl, x, y, w, color=LINE, wt=0.75):
    ln = sl.shapes.add_connector(1, Inches(x), Inches(y), Inches(x + w), Inches(y)); ln.line.color.rgb = color; ln.line.width = Pt(wt)


def label(sl, x, y, t, w=4):
    text(sl, x, y, w, 0.3, t, 11, True, BLUE)


def bullets(sl, x, y, w, h, items, size=11, gap=4, color=INK2):
    text(sl, x, y, w, h, ["· " + i for i in items], size, False, color, gap, ls=1.25)


def frame(title, n):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    text(sl, M, 0.42, 9, 0.5, title, 24, True, INK)
    text(sl, 13.333 - M - 4, 0.52, 4, 0.3, f"{D.NAME} · {D.TITLE}", 10, False, INK3, align=PP_ALIGN.RIGHT)
    rule(sl, M, 1.08, W, INK, 1.25)
    text(sl, M, 7.02, 8, 0.25, f"{D.PHONE}  ·  {D.EMAIL}", 9.5, False, INK3)
    text(sl, 13.333 - M - 2, 7.02, 2, 0.25, f"{n} / 4", 9.5, False, INK3, align=PP_ALIGN.RIGHT)
    return sl


# ── 1. 한눈에 보기
sl = prs.slides.add_slide(prs.slide_layouts[6])
box(sl, 0, 0, 4.5, 7.5, SOFT, radius=0)
sl.shapes.add_picture("img/park.jpg", Inches(M), Inches(0.6), Inches(3.3), Inches(4.125))
text(sl, M, 4.95, 3.3, 0.5, [(D.NAME, 28, True, INK)])
text(sl, M, 5.5, 3.3, 0.3, D.TITLE, 11.5, True, INK2)
rule(sl, M, 5.95, 3.3)
text(sl, M, 6.1, 3.3, 0.6, [D.PHONE, D.EMAIL], 11.5, False, INK, 2)
sl.shapes.add_picture("img/badge-pcc.png", Inches(M), Inches(6.72), Inches(0.52), Inches(0.52))
sl.shapes.add_picture("img/badge-css.png", Inches(M + 0.62), Inches(6.72), Inches(0.52), Inches(0.52))
X = 5.0; CW = 13.333 - X - M
text(sl, X, 0.6, CW, 0.3, "강사 프로필", 11, True, BLUE)
text(sl, X, 0.92, CW, 0.5, D.ONE, 20, True, INK, ls=1.25)
text(sl, X, 1.5, CW, 0.3, D.SUB, 12, False, INK2)
bx = X
for b in D.BADGES:
    w = 0.42 + 0.085 * len(b)
    s = box(sl, bx, 1.98, w, 0.34, WHITE, LINE, 0.5); s.text_frame.margin_left = s.text_frame.margin_right = 0
    p = s.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; font(p.add_run(), 10, True, INK); p.runs[0].text = b
    s.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE; bx += w + 0.1
rule(sl, X, 2.58, CW)
c2 = X + CW / 2 + 0.15; cw = CW / 2 - 0.15
label(sl, X, 2.78, "현직"); bullets(sl, X, 3.1, cw, 1.7, D.NOW)
label(sl, c2, 2.78, "주요 경력"); bullets(sl, c2, 3.1, cw, 1.7, D.PAST)
rule(sl, X, 4.78, CW)
label(sl, X, 4.98, "학력"); bullets(sl, X, 5.3, cw, 1.5, D.EDU)
label(sl, c2, 4.98, "수상"); bullets(sl, c2, 5.3, cw, 1.5, D.AWARDS)
text(sl, X, 7.02, CW, 0.25, "1 / 4", 9.5, False, INK3, align=PP_ALIGN.RIGHT)

# ── 2. 분야별 전문성
sl = frame("분야별 전문성과 출강 이력", 2)
gw = (W - 0.3) / 2; gh = 2.7
for i, (name, one, rows) in enumerate(D.AREAS):
    x = M + (i % 2) * (gw + 0.3); y = 1.26 + (i // 2) * (gh + 0.14)
    box(sl, x, y, gw, gh, WHITE, LINE, 0.04)
    text(sl, x + 0.25, y + 0.2, gw - 0.5, 0.3, name, 15, True, INK)
    text(sl, x + 0.25, y + 0.55, gw - 0.5, 0.3, one, 10.5, False, BLUE)
    ry = y + 0.9
    for org, what, yr in rows:
        text(sl, x + 0.25, ry, gw - 1.45, 0.34, [(org, 11, True, INK), (what, 10, False, INK2)], ls=1.08)
        text(sl, x + gw - 1.15, ry, 0.9, 0.2, yr, 9.5, False, INK3, align=PP_ALIGN.RIGHT)
        ry += 0.35

# ── 3. 자격 · 활동
sl = frame("자격과 활동", 3)
cw4 = (W - 0.6) / 4
for i, (g, items) in enumerate(D.CERTS):
    x = M + i * (cw4 + 0.2)
    box(sl, x, 1.32, cw4, 2.75, SOFT, radius=0.05)
    text(sl, x + 0.2, 1.48, cw4 - 0.4, 0.3, g, 12.5, True, INK)
    bullets(sl, x + 0.2, 1.86, cw4 - 0.4, 2.1, items, 10.5, 3)
cw3 = (W - 0.6) / 3
for i, (g, items) in enumerate([("퍼실리테이션", D.FACIL), ("방송 · 영상", D.MEDIA), ("집필 · 연구", D.WRITING)]):
    x = M + i * (cw3 + 0.3)
    label(sl, x, 4.32, g); rule(sl, x, 4.62, cw3)
    bullets(sl, x, 4.74, cw3, 2.2, items, 10.5, 3)

# ── 4. 출강 기관
sl = frame("주요 출강 기관", 4)
y = 1.4
for g, names in D.CLIENTS:
    h = 0.3 + 0.31 * (len(names) // 66 + 1)
    text(sl, M, y, 2.2, 0.3, g, 13, True, INK)
    text(sl, M + 2.4, y, W - 2.4, h, names, 12, False, INK2, ls=1.45)
    y += h + 0.12; rule(sl, M, y - 0.1, W)
    y += 0.12
text(sl, M, 6.6, W, 0.3, "위 기재 사항은 사실과 다름이 없습니다.  2026년 12월 기준", 10, False, INK3)

prs.save("profile/박세연_강사프로필_2026.12.pptx"); print("saved")
