"""Build the On Road Property (道屋物業) concept site. No dependencies.

    python3 _build/pages.py && python3 _build/fonts.py

Traditional Chinese (Hong Kong) at /, English at /en/, as on the official site.
Every string is written as L(english, 中文).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import *  # noqa: E402,F403

BUILD = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BUILD)
V = "3"  # cache-bust: bump on every CSS/JS change
OUTCODES = json.load(open(os.path.join(BUILD, "outcodes.json")))

LANG = "zh"
LANGS = [("zh", "", "中文", "zh-Hant-HK"), ("en", "en/", "EN", "en-GB")]
HTML_LANG = {"zh": "zh-Hant-HK", "en": "en-GB"}


def L(en, zh):
    return zh if LANG == "zh" else en


def money(n):
    return f"£{n:,}"


def roundel(cls="roundel", label=None):
    """The signature: the coral ON ROAD roundel from the firm's logo, used like a road marker."""
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return (f'<svg class="{cls}" viewBox="0 0 100 100" {aria}><circle cx="50" cy="50" r="50" fill="#FF5757"/>'
            '<text x="50" y="47" text-anchor="middle" font-family="Jost, Futura, Century Gothic, sans-serif" font-size="27" font-weight="400" fill="#fff" letter-spacing="1">ON</text>'
            '<text x="50" y="74" text-anchor="middle" font-family="Jost, Futura, Century Gothic, sans-serif" font-size="21" font-weight="400" fill="#fff" letter-spacing="1">ROAD</text></svg>')


ICON = {
    "wa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 20.5 5 16a8.5 8.5 0 1 1 3 3z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.6-2-1-1 .9a4.6 4.6 0 0 1-2.3-2.3l.9-1-1-2z"/></svg>',
    "tel": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18v12H3zM3 7l9 6 9-6"/></svg>',
}


# ------------------------------------------------------------------ shared pieces
def head(prefix, slug, title, desc):
    alts = "".join(
        f'<link rel="alternate" hreflang="{h}" href="{BASE}{d}{slug if slug != "index.html" else ""}">\n'
        for _, d, _, h in LANGS
    )
    return f'''<!doctype html>
<html lang="{HTML_LANG[LANG]}" class="l-{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
{alts}<link rel="alternate" hreflang="x-default" href="{BASE}{slug if slug != "index.html" else ""}">
<link rel="icon" href="{prefix}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{prefix}assets/img/apple-touch-icon.png">
<meta name="theme-color" content="#2e2620">
<link rel="preload" href="{prefix}assets/fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/albert-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/site.css?v={V}">
<script defer src="{prefix}assets/site.js?v={V}"></script>
</head>
'''


def nav_items():
    return [
        ("buy.html", L("Buy", "買樓")),
        ("sell.html", L("Sell", "放盤")),
        ("developers.html", L("Developers", "發展商")),
        ("checks.html", L("Checks", "睇樓清單")),
        ("about.html", L("About Kim", "關於 Kim")),
    ]


def lang_links(prefix, slug, cls):
    target = "" if slug == "index.html" else slug
    out = []
    for code, d, label, h in LANGS:
        cur = ' aria-current="true"' if code == LANG else ""
        out.append(f'<a href="{prefix}{d}{target}" lang="{h}" hreflang="{h}"{cur}>{label}</a>')
    return f'<div class="{cls}">' + "".join(out) + "</div>"


def concept_bar():
    # Copied from templates/concept-bar.html: only {{BUSINESS}}, {{OFFICIAL_URL}}, {{UXC_URL}} filled.
    if LANG == "zh":
        return f'''<div class="concept-bar" role="note">
  <div class="concept-inner">
    <p class="concept-text"><span class="concept-tag">概念</span><span class="concept-long">概念設計展示，並非<a href="{OFFICIAL}" target="_blank" rel="noopener">道屋物業官方網站</a>。</span></p>
    <a class="concept-credit" href="{UXC}" target="_blank" rel="noopener"><span class="concept-by">設計：</span><strong>UX CIRCLES</strong><svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a>
  </div>
</div>'''
    return f'''<div class="concept-bar" role="note">
  <div class="concept-inner">
    <p class="concept-text"><span class="concept-tag">Concept</span><span class="concept-long">Redesign concept. Not the <a href="{OFFICIAL_EN}" target="_blank" rel="noopener">official On Road Property website</a>.</span></p>
    <a class="concept-credit" href="{UXC}" target="_blank" rel="noopener"><span class="concept-by">Designed by </span><strong>UX CIRCLES</strong><svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a>
  </div>
</div>'''


def concept_note():
    if LANG == "zh":
        return f'<p class="concept-note">非官方概念設計：<a href="{UXC}" target="_blank" rel="noopener">UX CIRCLES</a></p>'
    return f'<p class="concept-note">Unofficial redesign concept by <a href="{UXC}" target="_blank" rel="noopener">UX CIRCLES</a></p>'


def header(prefix, pg, slug):
    links = "".join(
        f'<a href="{pg}{h}"{" aria-current=page" if h == slug else ""}>{t}</a>' for h, t in nav_items()
    )
    return f'''<body>
<a class="skip" href="#main">{L("Skip to content", "跳至內容")}</a>
{concept_bar()}
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="{pg}index.html">
      {roundel("brand-mark")}
      <span class="brand-words"><span class="brand-zh" lang="zh-Hant-HK">道屋物業</span><span class="brand-en" lang="en">On Road Property</span></span>
    </a>
    <nav class="nav" aria-label="{L('Main', '主選單')}">{links}</nav>
    {lang_links(prefix, slug, "langs")}
    <a class="head-wa" href="{WA}" target="_blank" rel="noopener">{ICON["wa"]}<span>WhatsApp</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">{L("Menu", "選單")}</button>
  </div>
  <div class="menu" id="menu" hidden>
    <nav class="wrap" aria-label="{L('Menu', '選單')}">
      <a href="{pg}index.html">{L("Home", "主頁")}</a>
      {links}
      <a href="{WA}" target="_blank" rel="noopener">WhatsApp {MOBILE}</a>
      <a href="tel:{TEL}">{L("Call", "致電")} {PHONE}</a>
      {lang_links(prefix, slug, "menu-langs")}
    </nav>
  </div>
</header>
<main id="main">
'''


def footer(prefix, pg, slug):
    return f'''</main>
<footer class="site-foot">
  <div class="road" aria-hidden="true"></div>
  <div class="wrap foot-grid">
    <div>
      <p class="foot-name">{roundel("foot-mark")} <span lang="zh-Hant-HK">道屋物業</span> On Road Property</p>
      <p>{L("Estate agent based in Manchester, covering Greater Manchester and the North West.", "以曼徹斯特為基地的英國地產代理，服務大曼徹斯特及英格蘭西北部。")}</p>
      <p class="foot-ways"><a href="{WA}" target="_blank" rel="noopener">WhatsApp {MOBILE}</a><a href="tel:{TEL}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <div>
      <p>{L(f"On Road Property Limited, registered in England and Wales, company number {COMPANY}.", f"On Road Property Limited，於英格蘭及威爾斯註冊，公司編號 {COMPANY}。")}</p>
      <p>{L(f"Member of the Property Redress Scheme ({PRS}). Registered with the Information Commissioner's Office ({ICO}).", f"Property Redress Scheme 會員（{PRS}）。已於資訊專員辦公室（ICO）登記（{ICO}）。")}</p>
      <p class="foot-ways"><a href="{YT}" target="_blank" rel="noopener">YouTube</a><a href="{FB}" target="_blank" rel="noopener">Facebook</a><a href="{IG}" target="_blank" rel="noopener">Instagram</a></p>
    </div>
    <div class="foot-links">
      {"".join(f'<a href="{pg}{h}">{t}</a>' for h, t in nav_items())}
      <a href="{pg}privacy.html">{L("Privacy notice", "私隱聲明")}</a>
      <a href="{pg}accessibility.html">{L("Accessibility", "無障礙聲明")}</a>
      {lang_links(prefix, slug, "foot-langs")}
    </div>
  </div>
  <div class="wrap foot-concept">
    {concept_note()}
  </div>
</footer>
<nav class="mbar" aria-label="{L('Quick actions', '快速聯絡')}">
  <a href="tel:{TEL}">{ICON["tel"]}{L("Call", "致電")}</a>
  <a href="{pg}sell.html#valuation">{roundel("mbar-mark")}{L("Valuation", "免費估價")}</a>
  <a href="{WA}" target="_blank" rel="noopener" class="mbar-main">{ICON["wa"]}WhatsApp</a>
</nav>
</body>
</html>
'''


# ------------------------------------------------------------------ pieces
def home_label(h):
    oc, pen, pzh, beds, ten, tzh, price, sold, year, nen, nzh, img = h
    return L(f"{beds}-bed {ten}", f"{beds} 房{tzh}")


def place(h):
    return L(h[1], h[2])


def map_data(prefix):
    seen = {}
    pts = []
    for i, h in enumerate(HOMES):
        oc = h[0]
        lon, lat, _ = OUTCODES[oc]
        n = seen.get(oc, 0)
        seen[oc] = n + 1
        # fan out homes that share an outcode so every roundel shows
        offs = [(0, 0), (0.012, 0.006), (-0.012, 0.006), (0.0, -0.011), (0.014, -0.008)]
        dx, dy = offs[n % len(offs)]
        pts.append({
            "id": i, "oc": oc, "ll": [round(lon + dx, 4), round(lat + dy, 4)],
            "place": place(h), "what": home_label(h), "price": money(h[6]), "sold": h[7],
            "note": L(h[9], h[10]), "img": (prefix + "assets/img/" + h[11] + ".webp") if h[11] else None,
        })
    return {"homes": pts, "soldLabel": L("Sold", "已售"), "saleLabel": L("For sale", "放售中")}


def hero(prefix, pg):
    first = HOMES[3]
    return f'''
<section class="hero" aria-labelledby="hero-h">
  <div class="hero-map" data-hero-map>
    <img class="hero-fallback" src="{prefix}assets/img/estate-aerial.webp" alt="{L("Aerial view of a new-build estate in the North West", "英格蘭西北部新屋苑鳥瞰")}" width="1600" height="900" fetchpriority="high">
  </div>
  <script type="application/json" id="map-data">{json.dumps(map_data(prefix), ensure_ascii=False)}</script>
  <div class="wrap hero-in">
    <div class="hero-panel">
      <h1 id="hero-h">{L("The estate agent who looks for faults first", "專挑毛病的睇樓師")}</h1>
      <p class="lede">{L("Every roundel is a home Kim has walked through, in Manchester and the North West.", "地圖上每個圓牌，都是 Kim 親身睇過的一間屋。")}</p>
      <p class="hero-act"><a class="btn btn-coral" href="{WA}" target="_blank" rel="noopener">{ICON["wa"]}{L("WhatsApp Kim", "WhatsApp 找 Kim")}</a><a class="btn btn-line" href="{pg}buy.html#homes">{L("See the homes", "看看樓盤")}</a></p>
    </div>
    <figure class="hero-card" id="hero-card" aria-live="polite">
      <img src="{prefix}assets/img/{first[11]}.webp" alt="" width="900" height="507">
      <figcaption><strong>{first[0]} · {money(first[6])}</strong><span>{place(first)}</span></figcaption>
    </figure>
  </div>
</section>'''


def door_cards(prefix, pg):
    cards = [
        ("buy.html", "estate-drone", L("Buying", "買樓"),
         L("Resale and new-build homes, found and checked for you. Viewings in person or by video.", "二手樓及新盤，代你搜尋、代你睇。可實地或視像睇樓。"),
         L("No fee on our listings and new builds", "本公司放盤及新盤：買家免佣")),
        ("sell.html", "for-sale-board", L("Selling", "放盤"),
         L("Rightmove, Zoopla, photos, video and a board outside. Buyers in the UK and Hong Kong.", "Rightmove、Zoopla、專業相片、影片及門前廣告牌，接觸英國及香港買家。"),
         L("No sale, no fee. From 1% + VAT", "不成功不收費，佣金低至 1% + VAT")),
        ("developers.html", "home-m3", L("Developers", "發展商"),
         L("A route to Hong Kong and Chinese-speaking buyers, with bilingual video and follow-up.", "為新盤接觸香港及華語買家，提供中英文影片及跟進。"),
         L("Working with 17 UK housebuilders", "與 17 家英國發展商合作")),
    ]
    out = []
    for href, img, title, text, fee in cards:
        out.append(f'''<a class="door" href="{pg}{href}">
  <img src="{prefix}assets/img/{img}.webp" alt="" width="900" height="600" loading="lazy">
  <span class="door-body"><span class="door-title">{title} <span aria-hidden="true">→</span></span><span class="door-text">{text}</span><span class="door-fee">{fee}</span></span>
</a>''')
    return '<div class="doors">' + "".join(out) + "</div>"


def viewing_notes():
    return [
        (L("The street", "街道"), L("Who lives here, how it feels after dark, what is being built next door", "鄰里、入夜後的環境、附近有甚麼工程")),
        (L("Schools and transport", "校網及交通"), L("Catchments such as Great Sankey, the walk to the station or Metrolink", "例如 Great Sankey 校區、步行到火車站或 Metrolink 要多久")),
        (L("The house itself", "屋況"), L("Damp, cracks, snagging on new builds. Kim tells you what he finds", "潮濕、裂痕、新樓執漏，Kim 發現甚麼都會告訴你")),
        (L("The price", "價錢"), L("Sold prices on the same street, before you make an offer", "出價前，先看同一條街的成交紀錄")),
    ]


def viewing(prefix):
    notes = "".join(f'<li><span class="pin-no">{i}</span><strong>{t}</strong><span>{d}</span></li>' for i, (t, d) in enumerate(viewing_notes(), 1))
    return f'''<div class="viewing">
  <figure class="viewing-photo">
    <img src="{prefix}assets/img/viewing-house.webp" alt="{L("Drone photo of a red-brick detached house with a fenced garden", "紅磚獨立屋連圍欄花園的航拍照")}" width="1536" height="1024" loading="lazy">
    <span class="tag tag-1" aria-hidden="true">1</span><span class="tag tag-2" aria-hidden="true">2</span><span class="tag tag-3" aria-hidden="true">3</span><span class="tag tag-4" aria-hidden="true">4</span>
  </figure>
  <ol class="notes">{notes}</ol>
</div>'''


def home_card(prefix, h, idx=None):
    oc, pen, pzh, beds, ten, tzh, price, sold, year, nen, nzh, img = h
    status = f'<span class="st st-sold">{L("Sold", "已售")}</span>' if sold else f'<span class="st st-sale">{L("For sale", "放售中")}</span>'
    pic = (f'<img src="{prefix}assets/img/{img}.webp" alt="{L(f"{home_label(h).capitalize()} in {pen}", f"{pzh}{home_label(h)}")}" width="900" height="600" loading="lazy">'
           if img else f'<span class="no-pic">{roundel("no-pic-mark")}<span>{oc}</span></span>')
    yr = f'<span>{L("Built", "落成")} {year}</span>' if year else ""
    return f'''<li class="home" data-sold="{str(sold).lower()}">
  <div class="home-pic">{pic}{status}</div>
  <div class="home-body">
    <p class="home-price">{money(price)}</p>
    <h3>{place(h)} <span class="oc">{oc}</span></h3>
    <p class="home-what">{home_label(h)}</p>
    <p class="home-note">{L(nen, nzh)}</p>
    <p class="home-meta">{yr}</p>
  </div>
</li>'''


def reviews():
    return [
        (L("Kim followed everything closely, from the first viewing we found on Rightmove to the offer. We got the home we wanted at a reduced price, and he handled the survey and the solicitor too.",
           "Kim 由我們在 Rightmove 看中、睇樓到落 offer 都跟得很貼，最後減價買到心頭好，之後的 survey 和律師也處理得很好。"), "Sing Chan"),
        (L("Buying from Hong Kong felt like buying blind. Even when he was ill, Kim held a live video to help us choose materials. On completion day, in a Manchester storm, he went to collect the keys and arranged the inspection.",
           "人在香港買樓，好像隔山買牛。Kim 病倒了仍然直播幫我們揀新屋物料；收樓日曼城颳大風，他下午就去幫我們收樓、安排驗樓。"), "Jolly Mak"),
        (L("Our whole family is grateful to Kim Wong and Ashley for helping us buy our home.",
           "我們一家都非常感激 Kim Wong 和 Ashley 協助我們成功置業。"), "Sita Wong"),
    ]


def contact_form(kind="general"):
    topics = [L("Buying a home", "買樓"), L("Selling or a valuation", "放盤／估價"), L("New-build homes", "新盤"), L("Developer partnership", "發展商合作"), L("Something else", "其他")]
    if kind == "valuation":
        topics = [L("Selling or a valuation", "放盤／估價")] + [t for t in topics if t != topics[1]]
    return f'''<form class="form" data-wa-form novalidate>
  <div class="f-row">
    <label for="f-name-{kind}">{L("Your name", "姓名")}</label>
    <input id="f-name-{kind}" name="name" autocomplete="name" required>
  </div>
  <div class="f-row">
    <label for="f-topic-{kind}">{L("What is it about?", "查詢事項")}</label>
    <select id="f-topic-{kind}" name="topic">{"".join(f"<option>{t}</option>" for t in topics)}</select>
  </div>
  <div class="f-row">
    <label for="f-where-{kind}">{L("Postcode or area", "郵區或地區")}</label>
    <input id="f-where-{kind}" name="where" placeholder="{L("e.g. WA5, Bury", "例如 WA5、Bury")}">
  </div>
  <div class="f-row">
    <label for="f-from-{kind}">{L("Where are you now?", "你現在身在")}</label>
    <select id="f-from-{kind}" name="from"><option>{L("UK", "英國")}</option><option>{L("Hong Kong", "香港")}</option><option>{L("Elsewhere", "其他地方")}</option></select>
  </div>
  <div class="f-row f-wide">
    <label for="f-msg-{kind}">{L("Anything else (optional)", "補充（可選填）")}</label>
    <textarea id="f-msg-{kind}" name="msg" rows="3"></textarea>
  </div>
  <p class="f-err" role="alert" hidden>{L("Please add your name.", "請填寫姓名。")}</p>
  <button class="btn btn-coral" type="submit">{ICON["wa"]}{L("Send on WhatsApp", "用 WhatsApp 發送")}</button>
  <p class="f-note">{L("This opens WhatsApp with your answers filled in. Nothing is stored on this website.", "按下後會開啟 WhatsApp 並填好內容，本網站不會儲存任何資料。")}</p>
</form>'''


def ways():
    return f'''<ul class="ways">
  <li><a href="{WA}" target="_blank" rel="noopener">{ICON["wa"]}<span>WhatsApp</span><strong>{MOBILE}</strong></a></li>
  <li><a href="tel:{TEL}">{ICON["tel"]}<span>{L("Office", "辦公室")}</span><strong>{PHONE}</strong></a></li>
  <li><a href="mailto:{EMAIL}">{ICON["mail"]}<span>{L("Email", "電郵")}</span><strong>{EMAIL}</strong></a></li>
</ul>'''


# ------------------------------------------------------------------ pages
def page_home(prefix, pg):
    strip = [HOMES[i] for i in (3, 5, 7, 11, 13, 28)]
    revs = "".join(f'<blockquote class="rev"><p>{t}</p><p class="cite">{who}</p></blockquote>' for t, who in reviews())
    return hero(prefix, pg) + f'''

<section class="sec" id="services">
  <div class="wrap">
    <h2 class="h-sec">{L("Buy, sell or launch a development", "買樓、放盤、推新盤")}</h2>
    {door_cards(prefix, pg)}
  </div>
</section>

<section class="sec sec-sand" id="viewing">
  <div class="wrap">
    <h2 class="h-sec">{L("What Kim checks before you make an offer", "落訂之前，Kim 會先看這四樣")}</h2>
    {viewing(prefix)}
    <blockquote class="kim-quote"><p>{L("“I enjoy finding a house's problems and telling the client, so they know exactly what they are buying.”", "「我最鍾意搵出間屋嘅問題俾客人知道，等客人唔好中伏，清楚知道自己買緊啲乜。」")}</p><p class="cite">Kim Wong{L(", founder", "，創辦人")}</p></blockquote>
  </div>
</section>

<section class="sec" id="homes">
  <div class="wrap">
    <div class="sec-head">
      <h2 class="h-sec">{L("Homes from our books", "近期樓盤")}</h2>
      <a class="more" href="{pg}buy.html#homes">{L(f"All {len(HOMES)} homes", f"全部 {len(HOMES)} 個樓盤")} →</a>
    </div>
    <ul class="homes homes-strip">{"".join(home_card(prefix, h) for h in strip)}</ul>
  </div>
</section>

<section class="sec sec-ink" id="video">
  <div class="wrap video">
    <a class="video-thumb" href="{YT}" target="_blank" rel="noopener">
      <img src="{prefix}assets/img/youtube-area-guide.webp" alt="{L("YouTube thumbnail: which Manchester suburbs are good to live in and not too expensive", "YouTube 影片封面：曼城邊區好住又唔太貴？")}" width="1200" height="675" loading="lazy">
      <span class="play" aria-hidden="true"></span>
    </a>
    <div>
      <h2 class="h-sec">{L("Walk the area before you fly", "未到英國，先看地區")}</h2>
      <p>{L("Kim's YouTube channel, On Road 睇樓師, compares Manchester suburbs, new builds and older homes, in Cantonese.", "Kim 的 YouTube 頻道「On Road 睇樓師」，用廣東話比較曼城各區、新盤與舊樓。")}</p>
      <p><a class="btn btn-light" href="{YT}" target="_blank" rel="noopener">{L("Watch on YouTube", "在 YouTube 觀看")} ↗</a></p>
    </div>
  </div>
</section>

<section class="sec" id="reviews">
  <div class="wrap reviews">
    <figure class="reviews-photo"><img src="{prefix}assets/img/home-m43-a.webp" alt="{L("New-build semi-detached homes in Droylsden", "Droylsden 新建半獨立屋")}" width="900" height="600" loading="lazy"></figure>
    <div>
      <h2 class="h-sec">{L("From clients who got their keys", "收樓客人的話")}</h2>
      {revs}
      {'' if LANG == "zh" else '<p class="small">Translated from the Cantonese originals on the official site.</p>'}
    </div>
  </div>
</section>

<section class="sec sec-sand" id="contact">
  <div class="wrap contact">
    <div>
      <h2 class="h-sec">{L("Message Kim from anywhere", "身在何處，都可以 WhatsApp 找 Kim")}</h2>
      {ways()}
      <img class="contact-photo" src="{prefix}assets/img/manchester-street.webp" alt="{L("Red-brick Victorian buildings on a Manchester street", "曼城街頭的維多利亞式紅磚建築")}" width="1600" height="1200" loading="lazy">
    </div>
    {contact_form()}
  </div>
</section>
'''


def page_head(title, lede, img=None, prefix=""):
    pic = f'<img class="ph-img" src="{prefix}assets/img/{img[0]}.webp" alt="{img[1]}" width="1600" height="900" fetchpriority="high">' if img else ""
    return f'''<section class="page-head{' page-head-img' if img else ''}">
  {pic}
  <div class="wrap">
    <h1>{title}</h1>
    <p class="lede">{lede}</p>
  </div>
</section>'''


def page_buy(prefix, pg):
    services = [
        L("Search by budget, area and needs", "按預算及需要搜尋物業"),
        L("Resale, new-build and investment homes", "精選新盤、二手及投資物業"),
        L("Off-market homes", "非公開市場（off-market）物業"),
        L("Area, school, transport and price research", "地區、校網、交通及樓價分析"),
        L("Rental yield and investment checks", "投資回報及租務潛力評估"),
        L("Viewings in person or by video", "實地及視像睇樓"),
        L("Video, photos and an honest opinion", "樓盤影片、相片及詳細意見"),
        L("Offer strategy and negotiation", "出價策略及議價"),
        L("Solicitor, mortgage and developer liaison", "協調律師、按揭及發展商"),
        L("Follow-up to completion and key handover", "跟進交易直至收樓"),
    ]
    fees = [
        (L("Our own listings", "本公司二手放盤"), L("No fee for buyers", "買家免佣")),
        (L("Developer new builds we represent", "代理發展商新盤"), L("No fee for buyers", "買家免佣")),
        (L("Sourcing any other home", "代尋其他樓盤（Sourcing）"), L("Fixed fee, quoted for your search", "定額收費，按搜尋需要報價")),
    ]
    filt = f'''<div class="filter" role="group" aria-label="{L("Show", "顯示")}">
  <button type="button" data-f="all" aria-pressed="true">{L("All", "全部")} <span>{len(HOMES)}</span></button>
  <button type="button" data-f="false" aria-pressed="false">{L("For sale", "放售中")} <span>{sum(not h[7] for h in HOMES)}</span></button>
  <button type="button" data-f="true" aria-pressed="false">{L("Sold", "已售")} <span>{sum(h[7] for h in HOMES)}</span></button>
</div>'''
    return page_head(L("Find a home, with someone checking it for you", "找樓，有人替你先睇清楚"),
                     L("Property sourcing in Manchester and the North West for buyers in the UK, Hong Kong and abroad.", "為身在英國、香港及海外的買家，在曼城及英格蘭西北部搜尋物業。"),
                     ("estate-aerial", L("Aerial view of a new-build estate", "新屋苑鳥瞰")), prefix) + f'''
<section class="sec">
  <div class="wrap split">
    <div>
      <h2 class="h-sec">{L("What sourcing covers", "物業搜尋服務包括")}</h2>
      <ol class="steps">{"".join(f"<li>{s}</li>" for s in services)}</ol>
    </div>
    <div>
      <h2 class="h-sec">{L("What buyers pay", "買家收費")}</h2>
      <dl class="fees">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in fees)}</dl>
      <p>{L("Overseas? Kim can view for you, film the home, and keep the developer, agent and solicitor moving until you have the keys.", "身在海外？Kim 可以代你實地睇樓、拍片，並與發展商、地產代理及律師聯絡，一直跟進到收樓。")}</p>
      <p><a class="btn btn-coral" href="{WA}" target="_blank" rel="noopener">{ICON["wa"]}{L("Tell Kim what you need", "告訴 Kim 你的需要")}</a></p>
    </div>
  </div>
</section>
<section class="sec sec-sand" id="homes">
  <div class="wrap">
    <div class="sec-head">
      <h2 class="h-sec">{L("Homes from our books", "樓盤")}</h2>
      {filt}
    </div>
    <ul class="homes" id="homes-list">{"".join(home_card(prefix, h) for h in HOMES)}</ul>
    <p class="small">{L("Listings as shown on the official site in December 2026. Ask for the latest availability.", "樓盤資料取自 2026 年 12 月官方網站，最新情況請查詢。")}</p>
  </div>
</section>
'''


def page_sell(prefix, pg):
    perks = [
        L("No upfront fees", "無前期費用"),
        L("Rightmove and Zoopla listing", "刊登 Rightmove 及 Zoopla"),
        L("Professional photos and video", "專業相片及影片"),
        L("A For Sale board", "門前廣告牌"),
        L("Accompanied viewings", "帶客睇樓"),
        L("Offer negotiation and sales progression", "議價及成交跟進"),
        L("Key handover and meter readings", "交收鎖匙及抄錶"),
        L("No sale, no fee", "不成功不收費"),
    ]
    gallery = ["sell-36", "sell-41", "sell-38", "sell-47", "sell-45", "sell-49"]
    return page_head(L("Sell with photos people stop scrolling for", "放盤，要讓買家停下來看"),
                     L("No sale, no fee. Commission from 1% + VAT. Buyers in the UK, Hong Kong and overseas.", "不成功不收費，佣金低至 1% + VAT。接觸英國、香港及海外買家。"),
                     ("viewing-house", L("Drone photo of a detached house marketed by On Road Property", "道屋物業拍攝的獨立屋航拍照")), prefix) + f'''
<section class="sec">
  <div class="wrap split">
    <div>
      <h2 class="h-sec">{L("Included when you sell with us", "放盤包括")}</h2>
      <ul class="ticks">{"".join(f"<li>{p}</li>" for p in perks)}</ul>
    </div>
    <div class="facts">
      <p class="fact"><strong>14</strong><span>{L("days: our fastest sale so far", "日：最快成交紀錄")}</span></p>
      <p class="fact"><strong>1%</strong><span>{L("+ VAT: commission from", "+ VAT：佣金低至")}</span></p>
      <p class="fact"><strong>£0</strong><span>{L("if the home does not sell", "未能售出，不收分文")}</span></p>
    </div>
  </div>
</section>
<section class="sec sec-sand">
  <div class="wrap">
    <h2 class="h-sec">{L("Photos we took for our listings", "我們拍攝的放盤相片")}</h2>
    <div class="gallery">{"".join(f'<img src="{prefix}assets/img/{g}.webp" alt="{L("Interior or garden photographed for a listing", "為放盤拍攝的室內或花園")}" width="900" height="600" loading="lazy">' for g in gallery)}</div>
  </div>
</section>
<section class="sec" id="valuation">
  <div class="wrap contact">
    <div>
      <h2 class="h-sec">{L("Ask for a free valuation", "免費估價")}</h2>
      <p>{L("Tell us the postcode and we will come back with a price based on what has sold nearby.", "告訴我們郵區，我們會按附近成交紀錄給你估價。")}</p>
      <img class="contact-photo" src="{prefix}assets/img/for-sale-board.webp" alt="{L("On Road Property For Sale board on a red-brick house", "紅磚屋外的道屋物業放售廣告牌")}" width="900" height="1070" loading="lazy">
    </div>
    {contact_form("valuation")}
  </div>
</section>
'''


def page_dev(prefix, pg):
    helps = [
        (L("Buyer enquiries and viewings", "買家查詢及睇樓安排"), L("We answer, qualify and bring buyers to site or on video.", "回覆及篩選查詢，安排實地或視像睇樓。")),
        (L("Bilingual content", "中英文內容"), L("Video tours and write-ups in English and Chinese, on YouTube and social media.", "中英文樓盤影片及介紹，發佈於 YouTube 及社交媒體。")),
        (L("Hong Kong and Chinese-speaking buyers", "香港及華語買家"), L("An active network of buyers relocating or investing from abroad.", "活躍的移居及海外投資買家網絡。")),
        (L("Follow-up to completion", "跟進至成交"), L("Mortgage, solicitor and handover questions answered in the buyer's language.", "以買家的語言解答按揭、律師及收樓問題。")),
    ]
    return page_head(L("A second route to market for new homes", "為新盤多開一條銷售渠道"),
                     L("Sales and marketing support for housebuilders and new-homes teams in the North West.", "為英格蘭西北部的發展商及新盤銷售團隊提供推廣及銷售支援。"),
                     ("home-m1", L("Red-brick apartment building in Manchester city centre", "曼城市中心紅磚公寓大樓")), prefix) + f'''
<section class="sec">
  <div class="wrap">
    <h2 class="h-sec">{L("What we do for a development", "我們可以為新盤做甚麼")}</h2>
    <ol class="cards4">{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in helps)}</ol>
  </div>
</section>
<section class="sec sec-sand">
  <div class="wrap split">
    <figure><img class="round-img" src="{prefix}assets/img/home-m4-a.webp" alt="{L("Victoria House towers and the Manchester skyline", "Victoria House 及曼城天際線")}" width="900" height="600" loading="lazy"></figure>
    <div>
      <h2 class="h-sec">{L("Housebuilders we work with", "合作發展商")}</h2>
      <ul class="devs">{"".join(f"<li>{d}</li>" for d in DEVELOPERS)}</ul>
      <p><a class="btn btn-coral" href="mailto:{EMAIL}?subject={L('Development%20partnership', '%E7%99%BC%E5%B1%95%E5%95%86%E5%90%88%E4%BD%9C')}">{ICON["mail"]}{L("Talk about your scheme", "洽談合作")}</a></p>
    </div>
  </div>
</section>
'''


def page_about(prefix, pg):
    return page_head(L("Kim calls himself a 睇樓師, not a salesman", "Kim 說自己是睇樓師，不是 Sales"),
                     L("On Road Property was set up in Manchester to be the person on your side when you buy in the UK.", "道屋物業在曼城成立，希望成為你在英國置業時的「自己人」。"),
                     ("manchester-street", L("Victorian red-brick buildings on a Manchester street", "曼城街頭的紅磚建築")), prefix) + f'''
<section class="sec">
  <div class="wrap split">
    <div class="prose">
      <h2 class="h-sec">{L("From lecturer to estate agent", "由講師到地產代理")}</h2>
      <p>{L("Before property, Kim Wong was a lecturer in Hong Kong, and was named best staff member at two institutions.", "創辦人 Kim Wong 曾在香港任講師，陪伴學生成長、升學，曾於兩間院校獲頒最佳員工獎。")}</p>
      <p>{L("He moved into UK property to help families avoid the traps in a complicated process, using data, site visits and plain answers.", "他投身英國地產，是想以實地考察、客觀數據和坦白的意見，幫大家在繁複的買賣過程中避免中伏。")}</p>
      <p>{L("Clients mention Ashley, who works alongside him.", "客人亦常提到與他並肩工作的 Ashley。")}</p>
    </div>
    <blockquote class="kim-quote kim-quote-big"><p>{L("“The best part of the job is the moment a client collects their keys, feels at ease, and says thank you.”", "「做呢行最大嘅滿足感，就係親眼見到客人收樓嗰刻嗰種安心、滿足，仲有一句發自內心嘅多謝。」")}</p><p class="cite">Kim Wong</p></blockquote>
  </div>
</section>
<section class="sec sec-sand">
  <div class="wrap split">
    <figure><img class="round-img" src="{prefix}assets/img/estate-drone.webp" alt="{L("Drone view over a new-build estate", "新屋苑航拍")}" width="1200" height="800" loading="lazy"></figure>
    <div>
      <h2 class="h-sec">{L("Registered and accountable", "註冊及監管")}</h2>
      <dl class="fees">
        <div><dt>Property Redress Scheme</dt><dd>{PRS}</dd></div>
        <div><dt>{L("Information Commissioner's Office", "資訊專員辦公室 ICO")}</dt><dd>{ICO}</dd></div>
        <div><dt>{L("Companies House", "公司註冊處")}</dt><dd>{COMPANY}</dd></div>
      </dl>
    </div>
  </div>
</section>
'''


def CHECKS():
    return [
    ("own", L("Ownership and history", "業權及紀錄"), [
        (L("Who owns the property", "查業權"), "https://www.gov.uk/search-property-information-land-registry"),
        (L("What it sold for before", "查成交紀錄"), "https://landregistry.data.gov.uk/app/ppd/"),
        (L("Is the agent registered?", "查地產代理是否註冊"), "https://www.nationaltradingstandards.uk/property-agent-checker/"),
    ]),
    ("place", L("The area", "地區"), [
        (L("Check the postcode", "查郵區"), "https://www.royalmail.com/find-a-postcode"),
        (L("Street profile", "街道資料"), "https://www.streetcheck.co.uk"),
        (L("Flood risk", "水浸風險"), "https://www.gov.uk/check-flooding"),
        (L("Radon risk", "氡氣風險"), "https://www.ukradon.org/information/ukmaps"),
        (L("Water quality in the North West", "西北部水質"), "https://www.unitedutilities.com/help-and-support/your-water-supply/"),
        (L("Planning applications nearby", "附近規劃申請"), "https://www.planningportal.co.uk/find-your-local-planning-authority"),
    ]),
    ("home", L("The building", "樓宇"), [
        (L("Energy certificate (EPC)", "能源證書 EPC"), "https://www.gov.uk/find-energy-certificate"),
        (L("Council Tax band", "市政稅級別"), "https://www.gov.uk/council-tax-bands"),
        (L("Leasehold: cost of buying the freehold", "Leasehold 轉 Freehold 費用"), "https://www.freeholdcalculator.com/freehold_choose.php"),
    ]),
    ("money", L("Money and professionals", "費用及專業人士"), [
        (L("Stamp Duty rates", "印花稅率"), "https://www.gov.uk/stamp-duty-land-tax/residential-property-rates"),
        (L("Is the adviser FCA-regulated?", "顧問是否受 FCA 監管"), "https://register.fca.org.uk/s/"),
        (L("Find a RICS surveyor", "查 RICS 測量師"), "https://www.ricsfirms.com/"),
    ]),
]


def page_checks(prefix, pg):
    total = sum(len(items) for _, _, items in CHECKS())
    groups = []
    for gid, title, items in CHECKS():
        rows = "".join(
            f'<li><label><input type="checkbox" data-check="{gid}-{i}"><span>{t}</span></label><a href="{u}" target="_blank" rel="noopener" aria-label="{t}: {L("open", "開啟")}">{L("Open", "開啟")} ↗</a></li>'
            for i, (t, u) in enumerate(items))
        groups.append(f'<section class="check-group"><h2>{title}</h2><ul>{rows}</ul></section>')
    return page_head(L("Fifteen checks before you buy", "買樓前，十五項要查"),
                     L("The official sources Kim uses, as a list you can tick off. Your ticks stay on this device.", "Kim 常用的官方查詢網站，查完一項剔一項，記錄只保存在你的裝置。"),
                     ("home-wa5-d", L("Detached red-brick house with a garage in Warrington", "Warrington 紅磚獨立屋連車房")), prefix) + f'''
<section class="sec">
  <div class="wrap checks">
    <div class="check-progress" aria-live="polite"><span class="meter"><span id="check-bar"></span></span><span><strong id="check-n">0</strong> / {total} {L("checked", "已查")}</span><button type="button" class="link-btn" id="check-reset">{L("Clear", "清除")}</button></div>
    <div class="check-groups">{"".join(groups)}</div>
    <p class="small">{L("Links go to the official sites listed on On Road Property's Useful Links page. General information, not advice.", "連結取自道屋物業「有用連結」頁面，只供一般參考，並非專業意見。")}</p>
  </div>
</section>
'''


def page_privacy(prefix, pg):
    return page_head(L("Privacy notice", "私隱聲明"), L("Draft for On Road Property to review.", "供道屋物業審閱的草稿。")) + f'''
<section class="sec"><div class="wrap prose">
<h2>{L("Who we are", "我們是誰")}</h2>
<p>{L(f"On Road Property Limited (company {COMPANY}) is the controller of the personal information you give us. We are registered with the Information Commissioner's Office ({ICO}).", f"On Road Property Limited（公司編號 {COMPANY}）是你所提供個人資料的控制者，並已於資訊專員辦公室登記（{ICO}）。")}</p>
<h2>{L("What this website collects", "本網站收集甚麼資料")}</h2>
<p>{L("Nothing. The forms open WhatsApp on your own device; we only receive what you choose to send. The site sets no cookies and uses no analytics. The map loads tiles from OpenFreeMap, and the checklist keeps your ticks in your own browser.", "沒有。表格只會在你的裝置開啟 WhatsApp，我們只會收到你選擇發送的內容。本網站不使用 Cookie 或分析工具。地圖從 OpenFreeMap 載入，清單的剔選只保存在你的瀏覽器。")}</p>
<h2>{L("When you instruct us", "委託我們之後")}</h2>
<p>{L("We use your details to market or find property, arrange viewings, pass offers, and meet our legal duties, including anti-money-laundering checks. We share them only as the sale needs: with buyers or sellers, solicitors, mortgage advisers, surveyors and portals such as Rightmove and Zoopla.", "我們會用你的資料推廣或搜尋物業、安排睇樓、轉達出價，並履行法律責任（包括反洗錢查核）。只會按交易需要分享給買賣雙方、律師、按揭顧問、測量師及 Rightmove、Zoopla 等平台。")}</p>
<h2>{L("Your rights", "你的權利")}</h2>
<p>{L(f'You can ask for a copy of your information, ask us to correct it, and in some cases ask us to delete it. Email <a href="mailto:{EMAIL}">{EMAIL}</a>. You can also complain to the ICO at ico.org.uk.', f'你可以要求取得資料副本、要求更正，並在某些情況下要求刪除。請電郵 <a href="mailto:{EMAIL}">{EMAIL}</a>。你亦可向 ICO（ico.org.uk）投訴。')}</p>
</div></section>
'''


def page_access(prefix, pg):
    return page_head(L("Accessibility", "無障礙聲明"), L("How this concept is built for everyone.", "此概念網站的無障礙設計。")) + f'''
<section class="sec"><div class="wrap prose">
<p>{L("This concept is built to WCAG 2.2 AA: it works with a keyboard and screen readers, text can be enlarged to 200%, colours meet contrast guidelines, and motion is reduced if your device asks for it.", "此概念網站按 WCAG 2.2 AA 標準製作：可用鍵盤及屏幕閱讀器操作，文字可放大至 200%，顏色符合對比度要求，並會按你裝置的設定減少動畫。")}</p>
<p>{L("The map is an extra: every home on it is also listed as text on the Buy page.", "地圖只屬輔助：地圖上每個樓盤，在買樓頁都有文字列表。")}</p>
<p>{L(f'If something does not work for you, WhatsApp <a href="{WA}">{MOBILE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.', f'如有任何不便，請 WhatsApp <a href="{WA}">{MOBILE}</a> 或電郵 <a href="mailto:{EMAIL}">{EMAIL}</a>。')}</p>
</div></section>
'''


def page_404(prefix, pg):
    return f'''
<section class="lost">
  <div class="wrap">
    <div class="sign" aria-hidden="true"><span lang="zh-Hant-HK">此路不通</span><span>No through road</span></div>
    <h1>{L("This road doesn't go anywhere", "這一頁找不到")}</h1>
    <p class="lede">{L("The link may be old. Kim is still on WhatsApp:", "連結可能已失效，但 Kim 仍在 WhatsApp：")} <a href="{WA}">{MOBILE}</a></p>
    <p><a class="btn btn-coral" href="{pg}index.html">{L("Back to the home page", "返回主頁")}</a> <a class="btn btn-line" href="{pg}en/index.html">English</a></p>
  </div>
</section>
'''


PAGES = [
    ("index.html", page_home,
     lambda: L("On Road Property · Manchester estate agent, in English and Cantonese", "道屋物業 On Road Property · 曼城英國地產代理"),
     lambda: L("Buying, selling and new-build homes across Greater Manchester and the North West. No sale, no fee for sellers.", "香港人的英國地產顧問：曼城及英格蘭西北部買樓、放盤及新盤。")),
    ("buy.html", page_buy, lambda: L("Buy · On Road Property", "買樓 · 道屋物業"),
     lambda: L("Property sourcing and homes for sale in Manchester and the North West.", "曼城及西北部物業搜尋及樓盤。")),
    ("sell.html", page_sell, lambda: L("Sell · On Road Property", "放盤 · 道屋物業"),
     lambda: L("No sale, no fee. Commission from 1% + VAT. Free valuation.", "不成功不收費，佣金低至 1% + VAT，免費估價。")),
    ("developers.html", page_dev, lambda: L("Developers · On Road Property", "發展商合作 · 道屋物業"),
     lambda: L("New homes sales and marketing for developers, with Hong Kong and Chinese-speaking buyers.", "為發展商接觸香港及華語買家的新盤推廣。")),
    ("checks.html", page_checks, lambda: L("Checks before you buy · On Road Property", "睇樓清單 · 道屋物業"),
     lambda: L("Fifteen official checks before you buy a UK home.", "買英國物業前要查的十五項官方資料。")),
    ("about.html", page_about, lambda: L("About Kim Wong · On Road Property", "關於 Kim Wong · 道屋物業"),
     lambda: L("Founder Kim Wong and how On Road Property works.", "創辦人 Kim Wong 及道屋物業的理念。")),
    ("privacy.html", page_privacy, lambda: L("Privacy notice · On Road Property", "私隱聲明 · 道屋物業"), lambda: L("Privacy notice.", "私隱聲明。")),
    ("accessibility.html", page_access, lambda: L("Accessibility · On Road Property", "無障礙聲明 · 道屋物業"), lambda: L("Accessibility statement.", "無障礙聲明。")),
]


def build():
    global LANG
    for code, d, _, _ in LANGS:
        LANG = code
        prefix = "../" if d else ""
        for slug, fn, title, desc in PAGES:
            out = head(prefix, slug, title(), desc()) + header(prefix, "", slug) + fn(prefix, "") + footer(prefix, "", slug)
            os.makedirs(os.path.join(ROOT, d), exist_ok=True)
            open(os.path.join(ROOT, d, slug), "w", encoding="utf-8").write(out)
    # 404: served from any path, so absolute links
    LANG = "zh"
    abs_ = "/onroadproperty/"
    out = head(abs_, "404.html", "找不到頁面 · 道屋物業", "Page not found.") + header(abs_, abs_, "404.html") + page_404(abs_, abs_) + footer(abs_, abs_, "404.html")
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(out)
    open(os.path.join(ROOT, "robots.txt"), "w").write("User-agent: *\nDisallow: /\n")
    print("built")


if __name__ == "__main__":
    build()
