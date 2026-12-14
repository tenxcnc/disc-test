"""배포용 폴더(dist) 만들기 : tenx 폴더에서 python3 tools/build_deploy.py
공개할 파일만 골라 담는다. 작업 파일, 원본 자료, 예전 버전, 아직 연결 안 된 회원·결제 화면은 넣지 않는다."""
import re, shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent          # tenx
ROOT = SRC.parent                                      # 저장소 루트
DIST = ROOT / "dist"

PAGES = {"index-v3.html": "index.html", "corporate.html": "corporate.html", "coaching.html": "coaching.html",
         "career.html": "career.html", "make.html": "make.html", "people.html": "people.html", "books.html": "books.html",
         "free.html": "free.html", "inquiry.html": "inquiry.html", "privacy.html": "privacy.html", "terms.html": "terms.html",
         "profile.html": "profile.html", "card.html": "card.html"}
EXTRA = ["assets/v3.css", "assets/v3.js", "assets/profile.css", "fonts/PretendardVariable.woff2",
         "park-seyeon.vcf", "profile/박세연_강사프로필_2026.12.pptx"]


def fix(html):
    html = html.replace("index-v3.html", "index.html").replace('href="../index.html"', 'href="disc.html"')
    html = html.replace('<a href="login.html" data-auth-link>로그인</a>', "")   # 회원 기능 연결 전까지 숨김
    return html


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    used = set()
    for src, dst in PAGES.items():
        html = fix((SRC / src).read_text(encoding="utf-8"))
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
    (DIST / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
    (DIST / "404.html").write_text(fix((SRC / "index-v3.html").read_text(encoding="utf-8")), encoding="utf-8")
    n = sum(1 for _ in DIST.rglob("*") if _.is_file())
    size = sum(f.stat().st_size for f in DIST.rglob("*") if f.is_file()) / 1e6
    print(f"dist: {n} files, {size:.1f} MB")
    if missing:
        print("missing:", missing)


if __name__ == "__main__":
    main()
