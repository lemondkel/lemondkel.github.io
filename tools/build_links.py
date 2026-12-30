#!/usr/bin/env python3
"""tools/apps.json 하나로 앱 링크 파일을 다시 만든다.  python3 tools/build_links.py

- .well-known/assetlinks.json              Android App Links (sha256 이 있는 앱만)
- .well-known/apple-app-site-association   iOS Universal Links (ios 번들이 있는 앱만)
- go/<slug>/index.html                     managed: true 인 앱의 링크 페이지 (lang 으로 언어, only 로 한쪽 스토어 전용)
- sitemap.xml                              검색 엔진용 주소 목록

paths 를 안 적으면 그 앱의 링크는 /go/<slug>/ 아래만 연결된다.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://lemondkel.github.io"
CFG = json.loads((ROOT / "tools/apps.json").read_text(encoding="utf-8"))

PAGE = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name}</title>
<meta name="description" content="{tagline}">
<meta property="og:title" content="{name}">
<meta property="og:description" content="{tagline}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
{card}<style>
  body{{margin:0;font-family:-apple-system,system-ui,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;background:#f4f5f7;color:#191f28;
       min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:24px;box-sizing:border-box;word-break:keep-all}}
  h1{{font-size:1.35rem;margin:0 0 6px}} p{{color:#4e5968;margin:0 0 24px}}
  a.btn{{display:block;width:260px;margin:8px auto;padding:14px 0;border-radius:12px;background:#3182f6;color:#fff;font-weight:700;text-decoration:none}}
  a.btn.alt{{background:#fff;color:#191f28;border:1px solid #d1d6db}}
  .card{{width:100%;max-width:560px;height:auto;border-radius:16px;margin-bottom:24px}}
</style>
</head>
<body>
{img}<h1>{name}</h1>
<p>{tagline}</p>
{body}
</body>
</html>
"""

# One link for every phone. An installed app opens before this page loads, so this only runs without the app.
SCRIPT = """<script>
  (function () {
    var ua = navigator.userAgent || "";
    var ios = /iPhone|iPad|iPod/i.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    var a = document.getElementById(/Android/i.test(ua) ? "play" : ios ? "ios" : "");
    if (a) location.replace(a.href);
  })();
</script>"""

# apps.json 에 "invite": true 인 앱. 주소의 # 뒤에 초대가 있으면 스토어로 바로 보내지 않고 안내를 보여 준다.
# 초대에는 기록을 여는 열쇠가 있어 어디로도 보내거나 저장하지 않는다.
INVITE = """<style>.btn[hidden]{{display:none!important}}</style>
<section id="invite" hidden>
<p><b>함께 돌보기 초대를 받았어요</b><br>앱을 설치한 뒤 이 링크를 다시 열어 주세요.</p>
<a class="btn" id="open" href="#">앱에서 열기</a>
<a class="btn alt" id="copy" href="#">초대 링크 복사하기</a>
<p>앱이 열리지 않으면 링크를 복사해서 앱의 함께 돌보기에 붙여 넣어 주세요.</p>
</section>
<script>
  if (/^#[0-9a-f]{{64}}\\.[\\w-]{{24}}\\.[\\w-]{{43}}$/.test(location.hash)) (function () {{
    window.hasInvite = true;
    var $ = function (id) {{ return document.getElementById(id); }}, ua = navigator.userAgent || "";
    $("invite").hidden = false;
    if (/Android/i.test(ua)) $("open").href = "intent://" + location.host + location.pathname + location.search + location.hash + "#Intent;scheme=https;package={android};end";
    else $("open").hidden = true;
    $("copy").onclick = function (e) {{
      e.preventDefault();
      var t = document.createElement("textarea"); t.value = location.href; document.body.appendChild(t); t.select(); t.setSelectionRange(0, 9999);
      var ok = document.execCommand("copy"); t.remove(); $("copy").textContent = ok ? "복사했어요" : "주소창의 링크를 복사해 주세요";
    }};
  }})();
</script>"""


# go/<slug>/og.jpg (1200x630) 가 있으면 링크를 공유했을 때 그 그림이 보인다.
CARD = """<meta property="og:image" content="{url}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
"""


def sitemap():
    """검색 엔진에 알려 줄 주소. 출시 전인 앱의 링크 페이지는 뺀다."""
    urls = [f"{SITE}/", f"{SITE}/taranmoa/"]
    urls += [f"{SITE}/go/{p.parent.name}/" for p in sorted((ROOT / "go").glob("*/index.html"))
             if "play.google.com" in (t := p.read_text(encoding="utf-8")) or "apps.apple.com" in t]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")


# 버튼 글. apps.json 의 "lang" 으로 고른다(없으면 ko).
TEXT = {
    "ko": {"play": "Google Play에서 받기", "ios": "App Store에서 받기", "soon": "출시를 준비하고 있어요. 스토어에 올라가면 이 링크에서 바로 받을 수 있어요.",
           "other": "{os}용은 준비하고 있어요.", "only": "지금은 {os}에서 쓸 수 있어요."},
    "id": {"play": "Dapatkan di Google Play", "ios": "Unduh di App Store", "soon": "Segera hadir.", "other": "Versi {os} segera hadir.", "only": "Saat ini tersedia di {os}."},
    "vi": {"play": "Tải trên Google Play", "ios": "Tải về trên App Store", "soon": "Sắp ra mắt.", "other": "Phiên bản {os} sắp ra mắt.", "only": "Hiện có trên {os}."},
    "pt-BR": {"play": "Disponível no Google Play", "ios": "Baixar na App Store", "soon": "Em breve.", "other": "Versão para {os} em breve.", "only": "Disponível para {os}."},
}


def page(a):
    t = TEXT[a.get("lang", "ko")]
    rows = []
    if a["play"]:
        rows.append(f'<a class="btn" id="play" href="https://play.google.com/store/apps/details?id={a["android"]}">{t["play"]}</a>')
    if a["appstore"]:
        # 나라 코드가 없으면 웹에서 미국 스토어로 열려, 그 나라에서만 파는 앱은 "찾을 수 없음"이 된다. 페이지 언어의 나라로 보낸다.
        store = {"ko": "kr", "id": "id", "vi": "vn", "pt-BR": "br"}[a.get("lang", "ko")]
        rows.append(f'<a class="btn alt" id="ios" href="https://apps.apple.com/{store}/app/id{a["appstore"]}">{t["ios"]}</a>')
    if not rows:
        rows = [f"<p>{t['soon']}</p>"]
    elif len(rows) == 1:
        # "only": 한쪽 스토어에만 내는 앱. 다른 쪽을 준비한다고 말하지 않는다.
        rows.append("<p>" + (t["only"].format(os="Android" if a["play"] else "iPhone") if a.get("only")
                             else t["other"].format(os="iPhone" if a["play"] else "Android")) + "</p>")
    if a.get("invite"):
        rows.insert(0, INVITE.format(android=a["android"]))
    script = SCRIPT.replace("if (a)", "if (a && !window.hasInvite)") if a.get("invite") else SCRIPT
    if a.get("support"):
        # 앱스토어 지원 주소로도 쓰는 페이지. 문의 안내를 볼 수 있게 스토어로 자동 이동하지 않는다.
        script = ""
        rows.append(f'<p>문의: <a href="mailto:{a["support"]}">{a["support"]}</a></p>')
        if a.get("privacy"):
            rows.append(f'<p><a href="{a["privacy"]}">개인정보처리방침</a></p>')
    body = "\n".join(rows + ([script] if script and (a["play"] or a["appstore"]) else []))
    url = f"{SITE}/go/{a['slug']}/"
    og = (ROOT / "go" / a["slug"] / "og.jpg").exists()
    return PAGE.format(lang=a.get("lang", "ko"), name=escape(a["name"]), tagline=escape(a["tagline"]), url=url, body=body,
                       card=CARD.format(url=url) if og else "",
                       img='<img class="card" src="og.jpg" alt="" width="1200" height="630">\n' if og else "")


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    apps = CFG["apps"]
    for key in ("slug", "android", "ios"):
        vals = [a[key] for a in apps if a.get(key)]
        assert len(vals) == len(set(vals)), f"{key} 중복"
    assert all(len(f) == 95 for a in apps for f in a["sha256"]), "지문 형식"
    dump(ROOT / ".well-known/assetlinks.json", [
        {"relation": ["delegate_permission/common.handle_all_urls"],
         "target": {"namespace": "android_app", "package_name": a["android"], "sha256_cert_fingerprints": a["sha256"]}}
        for a in apps if a.get("android") and a["sha256"]])
    dump(ROOT / ".well-known/apple-app-site-association", {"applinks": {"details": [
        {"appIDs": [f"{CFG['team']}.{a['ios']}"],
         "components": [{"/": p} for p in a.get("paths", [f"/go/{a['slug']}/*"])]}
        for a in apps if a.get("ios")]}})
    for a in apps:
        if a.get("managed"):
            d = ROOT / "go" / a["slug"]
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(page(a), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")


if __name__ == "__main__":
    main()
