"""배포용 폴더(dist) 만들기 : tenx 폴더에서 python3 tools/build_deploy.py
공개할 파일만 골라 담는다. 작업 파일, 원본 자료, 예전 버전, 아직 연결 안 된 회원·결제 화면은 넣지 않는다."""
import re, shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent          # tenx
ROOT = SRC.parent                                      # 저장소 루트
DIST = ROOT / "dist"
SITE = "https://tenxcnc.netlify.app"   # 도메인을 연결하면 여기만 바꾼다
# 검색 등록 확인 코드. 구글 서치 콘솔·네이버 서치어드바이저에서 받은 meta 태그의 content 값을 넣는다
VERIFY = {"google-site-verification": "", "naver-site-verification": ""}

PAGES = {"index-v3.html": "index.html", "corporate.html": "corporate.html", "coaching.html": "coaching.html",
         "career.html": "career.html", "make.html": "make.html", "people.html": "people.html", "books.html": "books.html",
         "free.html": "free.html", "inquiry.html": "inquiry.html", "privacy.html": "privacy.html", "terms.html": "terms.html",
         "profile.html": "profile.html", "card.html": "card.html",
         "company.html": "company.html", "lab.html": "lab.html", "career-inquiry.html": "career-inquiry.html", "certification.html": "certification.html", "cert-inquiry.html": "cert-inquiry.html"}
EXTRA = ["assets/v3.css", "assets/v3.js", "assets/profile.css", "fonts/PretendardVariable.woff2",
         "park-seyeon.vcf", "profile/박세연_강사프로필_2026.12.pptx"]


def fix(html, dst=None):
    html = html.replace("index-v3.html", "index.html").replace('href="../index.html"', 'href="disc.html"')
    html = html.replace('content="img/og.jpg"', f'content="{SITE}/img/og.jpg"')
    if dst:
        url = SITE + "/" + ("" if dst == "index.html" else dst)
        tags = f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n'
        tags += "".join(f'<meta name="{k}" content="{v}">\n' for k, v in VERIFY.items() if v)
        html = html.replace("</head>", tags + "</head>", 1)
    html = html.replace('<a href="login.html" data-auth-link>로그인</a>', "")   # 회원 기능 연결 전까지 숨김
    return html


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    used = set()
    for src, dst in PAGES.items():
        html = fix((SRC / src).read_text(encoding="utf-8"), dst)
        (DIST / dst).write_text(html, encoding="utf-8")
        used |= set(re.findall(r'(?:src|href|content)="((?:img|fonts|assets)/[^"?#]+)"', html))
        used |= set(re.findall(r'url\((?:\.\./)?((?:img|fonts)/[^)"\']+)\)', html))
        used |= set(re.findall(r'data-pages="([^"]+)"', html) and [p for v in re.findall(r'data-pages="([^"]+)"', html) for p in v.split(",")])
    for css in ("assets/v3.css", "assets/profile.css"):
        used |= {"img/" + p for p in re.findall(r'url\(\.\./img/([^)"\']+)\)', (SRC / css).read_text(encoding="utf-8"))}
    used |= set(EXTRA)
    missing = []
    for rel in sorted(used):
        f = SRC / rel
        if not f.exists():
            missing.append(rel); continue
        (DIST / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, DIST / rel)
    # DISC 진단 (저장소 루트의 index.html)
    disc = (ROOT / "index.html").read_text(encoding="utf-8")
    (DIST / "disc.html").write_text(disc, encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    nf = fix((SRC / "index-v3.html").read_text(encoding="utf-8")).replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1)
    (DIST / "404.html").write_text(nf, encoding="utf-8")
    urls = "".join(f"  <url><loc>{SITE}/{'' if d == 'index.html' else d}</loc></url>\n" for d in PAGES.values() if d != "card.html")
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n", encoding="utf-8")
    n = sum(1 for _ in DIST.rglob("*") if _.is_file())
    size = sum(f.stat().st_size for f in DIST.rglob("*") if f.is_file()) / 1e6
    print(f"dist: {n} files, {size:.1f} MB")
    if missing:
        print("missing:", missing)


if __name__ == "__main__":
    main()
