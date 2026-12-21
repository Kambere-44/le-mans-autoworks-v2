"""Generate the Le Mans Autoworks static site into ../site from data.py."""
import json
import os
import re
from html import escape as esc

from data import *  # noqa: F401,F403

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
LUCIDE = os.path.join(HERE, "..", "npmw", "node_modules", "lucide-static", "icons")
SI = os.path.join(HERE, "..", "npmw", "node_modules", "simple-icons", "icons")
_icons = {}


def icon(name, cls=""):
    if name not in _icons:
        raw = open(os.path.join(LUCIDE, name + ".svg"), encoding="utf-8").read()
        raw = re.sub(r"<!--.*?-->", "", raw, flags=re.S).strip()
        raw = re.sub(r'\s(class|width|height)="[^"]*"', "", raw)
        raw = re.sub(r"\s+", " ", raw).replace("> <", "><")
        _icons[name] = raw.replace("<svg", '<svg aria-hidden="true" focusable="false"', 1)
    svg = _icons[name]
    return svg.replace("<svg", f'<svg class="{cls}"', 1) if cls else svg


def brand_icon(name):
    raw = open(os.path.join(SI, name + ".svg"), encoding="utf-8").read()
    return raw.replace("<svg", '<svg aria-hidden="true" focusable="false" fill="currentColor"', 1)


def initials(name):
    parts = name.split()
    return (parts[0][0] + (parts[1][0] if len(parts) > 1 else "")).upper()


STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6L2.5 9.4l6.6-.8z"/></svg>'


def stars(n=5):
    return f'<div class="stars" role="img" aria-label="{n} out of 5 stars">' + STAR * n + "</div>"


# ------------------------------------------------------------------ shell
EARLY_JS = "<script>/* image fallbacks: a photo that fails to load shows a local still; an empty logo/photo slot shows the wordmark or initials */\ndocument.addEventListener('error',function(e){var i=e.target;if(!i||i.tagName!=='IMG')return;if(i.hasAttribute('data-slot')){var h=i.closest('.client,.tech-photo,.av');if(h)h.classList.add('no-logo');i.remove();return}if(!i.dataset.fellback){i.dataset.fellback='1';i.src='assets/img/fallback.jpg'}},true);</script>"

NAV = [
    ("fleets", "corporate.html", "Fleets"),
    ("facility", "facility.html", "Facility"),
    ("team", "team.html", "Team"),
    ("reviews", "testimonials.html", "Reviews"),
    ("about", "about.html", "About"),
    ("contact", "contact.html", "Contact"),
]


def header(active, over_hero=False):
    cols = ""
    for key, label in CATS.items():
        links = "".join(f'<a href="{s["slug"]}.html">{esc(s["name"])}</a>' for s in SERVICES if s["cat"] == key)
        cols += f'<div class="drop-col"><h5>{esc(label)}</h5>{links}</div>'
    cols += '<div class="drop-col"><h5>Free with every visit</h5><a href="health-check.html">20-point health check</a></div>'
    links = "".join(
        '<a href="%s"%s>%s</a>' % (href, ' aria-current="page"' if key == active else '', label) for key, href, label in NAV)
    mob_svc = "".join(f'<a href="{s["slug"]}.html">{esc(s["name"])}</a>' for s in SERVICES)
    mob = "".join(f'<a href="{href}">{label}</a>' for key, href, label in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header{' is-over-hero' if over_hero else ''}">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="Le Mans Autoworks home">
      <img src="assets/img/lemans-logo-crop.png" alt="" width="46" height="46">
      <span>Le Mans Autoworks<small>Lugogo, Kampala</small></span>
    </a>
    <nav class="nav" aria-label="Main">
      <a href="index.html"{' aria-current="page"' if active == 'home' else ''}>Home</a>
      <div class="nav-drop"><button type="button" aria-expanded="false"{' aria-current="page"' if active == 'services' else ''}>Services {icon('chevron-down')}</button>
        <div class="drop-panel">{cols}<div class="drop-foot"><a class="text-link" href="services.html">See all services</a><span class="muted">Standard, 4WD and 4x4 vehicles</span></div></div>
      </div>
      {links}
    </nav>
    <a class="btn btn--red header-cta" href="book-service.html">Book a service</a>
    <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false">{icon('menu')}</button>
  </div>
</header>
<div class="mobile-menu" role="dialog" aria-label="Menu">
  <a href="index.html">Home</a>
  <details><summary>Services</summary><a href="services.html">All services</a><a href="health-check.html">Free 20-point health check</a>{mob_svc}</details>
  {mob}
  <a class="btn btn--red" href="book-service.html">Book a service</a>
</div>'''


def footer():
    svc = "".join(f'<li><a href="{s["slug"]}.html">{esc(s["name"])}</a></li>' for s in SERVICES[:8])
    return f'''<div class="chequer" aria-hidden="true"></div>
<footer class="site-footer">
  <div class="wrap footer-top">
    <div class="footer-brand">
      <a class="brand" href="index.html"><img src="assets/img/lemans-logo-crop.png" alt="" width="46" height="46"><span style="color:#fff">Le Mans Autoworks</span></a>
      <p class="slogan">{SLOGAN[0]}<br>{SLOGAN[1]}</p>
      <p>Independent car workshop in Lugogo, Kampala, for standard, 4WD and 4x4 vehicles.</p>
      <div class="socials">
        <a href="{SOCIAL['instagram']}" aria-label="Instagram" rel="noopener" target="_blank">{brand_icon('instagram')}</a>
        <a href="{SOCIAL['tiktok']}" aria-label="TikTok" rel="noopener" target="_blank">{brand_icon('tiktok')}</a>
        <a href="{SOCIAL['x']}" aria-label="X" rel="noopener" target="_blank">{brand_icon('x')}</a>
        <a href="https://wa.me/{WA}" aria-label="WhatsApp" rel="noopener" target="_blank">{brand_icon('whatsapp')}</a>
      </div>
    </div>
    <div><h4>Services</h4><ul>{svc}<li><a href="services.html">All services</a></li></ul></div>
    <div><h4>Workshop</h4><ul>
      <li><a href="health-check.html">Free 20-point health check</a></li><li><a href="corporate.html">Corporate fleets</a></li>
      <li><a href="facility.html">Explore the facility</a></li><li><a href="team.html">Meet the team</a></li>
      <li><a href="testimonials.html">Reviews</a></li><li><a href="about.html">About us</a></li></ul></div>
    <div><h4>Visit us</h4><ul>
      <li><a href="tel:{PHONE_LINK}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li>{ADDRESS}</li><li>Monday to Saturday<br>Sunday by appointment</li></ul></div>
  </div>
  <div class="wrap footer-bottom"><span>© <span data-year></span> Le Mans Autoworks Uganda</span><a href="book-service.html">Book a service</a></div>
</footer>
<a class="wa-float" href="https://wa.me/{WA}" aria-label="Chat with the workshop on WhatsApp" rel="noopener" target="_blank">{brand_icon('whatsapp')}</a>'''


def page(name, title, desc, body, active="", over_hero=False, extra_js="", data=None):
    data_tag = f'<script type="application/json" id="lm-data">{json.dumps(data)}</script>' if data else ""
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="assets/video2/night-poster.jpg">
<meta name="theme-color" content="#1c1f23">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/favicon.png">
<link rel="stylesheet" href="assets/css/fonts.css">
<link rel="stylesheet" href="assets/css/brands.css">
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="stylesheet" href="assets/css/site.css">
{EARLY_JS}
</head>
<body>
{header(active, over_hero)}
<main id="main">
{body}
</main>
{footer()}
<div class="lightbox" role="dialog" aria-label="Photo viewer"><button class="lb-close" type="button" aria-label="Close">{icon('x')}</button><button class="lb-prev" type="button" aria-label="Previous photo">{icon('chevron-left')}</button><button class="lb-next" type="button" aria-label="Next photo">{icon('chevron-right')}</button><figure><img alt=""><p></p></figure></div>
{data_tag}
<script src="assets/js/site.js"></script>
{extra_js}
</body>
</html>
'''
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(html)


# ------------------------------------------------------------------ shared blocks
def vid(name, cls="bg", eager=False):
    """Background video: JS picks the HD or phone file and loads it only when near the screen."""
    return (f'<video class="{cls}" muted loop playsinline preload="none" poster="assets/video2/{name}-poster.jpg" '
            f'data-hd="assets/video2/{name}-hd.mp4" data-sd="assets/video2/{name}-sd.mp4" data-autoplay{" data-eager" if eager else ""} aria-hidden="true"></video>')


def page_hero(crumb, h1, lead, bg_img=None, bg_video=None, poster=None, actions=""):
    media = ""
    if bg_video:
        media = vid(bg_video, eager=True)
    elif bg_img:
        media = f'<img class="bg" src="{bg_img}" alt="" data-parallax>'
    return f'''<section class="page-hero spot">{media}
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Home</a> / {crumb}</div>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    {f'<div class="btn-row" style="margin-top:26px">{actions}</div>' if actions else ''}
  </div>
</section>'''


def logo_mark(slug, file, name):
    return f'<span class="logo-mark lm-{file.rsplit(".", 1)[0]}" role="img" aria-label="{esc(name)}"></span>'


def brands_strip():
    marks = "".join(f'<span class="logo-mark lm-{f.rsplit(".", 1)[0]}" role="img" aria-label="{esc(n)}" title="{esc(n)}"></span>' for s, n, f in BRANDS)
    dup = "".join(f'<span class="logo-mark lm-{f.rsplit(".", 1)[0]}" aria-hidden="true"></span>' for s, n, f in BRANDS)
    return f'''<section class="brands" aria-label="Car brands we service">
  <div class="wrap">
    <p class="brands-label">Brands we service<small>24 makes, from Toyota to Rolls-Royce</small></p>
    <div class="marquee"><div class="marquee-track">{marks}<span style="display:contents" aria-hidden="true">{dup}</span></div></div>
  </div>
</section>'''


def brand_ring():
    n = len(BRANDS)
    tiles = "".join(
        f'<a class="ring-tile" href="book-service.html?brand={s}" style="--i:{i}" aria-label="Book a service for a {esc(n_)}">'
        f'<span class="logo-mark lm-{f.rsplit(".", 1)[0]}" aria-hidden="true"></span><span class="ring-name">{esc(n_)}</span></a>'
        for i, (s, n_, f) in enumerate(BRANDS))
    return f'''<section class="block dark spot brand-ring-sec" aria-label="Car brands we service">
  <div class="wrap">
    <div class="section-head">
      <div><p class="kicker">24 makes</p><h2>Brands we service.</h2>
      <p class="lead" style="margin-top:16px">From Toyota and Isuzu workhorses to Mercedes-Benz, Land Rover and Rolls-Royce. Drag the ring to turn it, then pick your make to start a booking.</p></div>
      <div class="ring-side"><p class="ring-current" aria-live="polite"><span>Toyota</span></p><a class="btn btn--red" href="book-service.html">Book a service</a></div>
    </div>
    <div class="ring-stage" data-ring>
      <div class="ring" style="--n:{n}">{tiles}</div>
      <div class="ring-floor" aria-hidden="true"></div>
    </div>
  </div>
</section>'''


def tech_card(t, book=True):
    skills = "".join(f"<li>{esc(x)}</li>" for x in t["skills"])
    first = esc(t["name"].split()[0])
    svc = "".join(f'<li><a href="{x}.html">{esc(SVC[x]["name"])}</a></li>' for x in t["services"] if x in SVC)
    return f'''<article class="flip" data-flip>
  <div class="flip-inner">
    <div class="flip-face flip-front">
      <div class="tech-photo"><span class="initials" aria-hidden="true">{initials(t["name"])}</span>
        <img data-slot src="assets/images/team/{t["slug"]}.jpg" alt="{esc(t["name"])}, {esc(t["role"])}" loading="lazy">
        <span class="dept-tag">{esc(t["dept"])}</span></div>
      <div class="tech-body"><h3>{esc(t["name"])}</h3><p class="role">{esc(t["role"])}</p>
        <button class="flip-btn" type="button" aria-expanded="false">See what {first} works on {icon('rotate-3d')}</button></div>
    </div>
    <div class="flip-face flip-back" aria-hidden="true">
      <h3>{esc(t["name"])}</h3><p class="role">{esc(t["role"])}</p>
      <h4>Specialises in</h4><ul class="skills">{skills}</ul>
      <a class="btn btn--red" href="book-service.html?tech={t["slug"]}" tabindex="-1">Book with {first}</a>
      <button class="flip-btn flip-back-btn" type="button" tabindex="-1">Back</button>
    </div>
  </div>
</article>'''


def client_wall(cols=6, cta=True, limit=None, cls=""):
    tiles = ""
    for slug, name, sub_, ratio, scale in CLIENTS[:limit]:
        # equal visual weight: same area for every logo, capped by the tile
        area = 5200 * scale * scale
        w = min(170, (area * ratio) ** 0.5)
        h = w / ratio
        if h > 84:
            h = 84
            w = h * ratio
        label = name + (f" ({sub_})" if sub_ else "")
        tiles += (f'<div class="client" title="{esc(label)}"><img data-slot src="assets/images/clients/{slug}.png" alt="{esc(label)}" '
                  f'loading="lazy" style="width:{w:.0f}px"><span class="wordmark">{esc(name)}{f"<small>{esc(sub_)}</small>" if sub_ else ""}</span></div>')
    if cta:
        tiles += '<a class="client client--cta" href="corporate.html#enquire"><span>Add your fleet</span></a>'
    return f'<div class="client-wall {cls}" style="--cols:{cols}">{tiles}</div>'


def quotes_block():
    items = ""
    for r in REVIEWS[:5]:
        items += f'''<figure class="quote">{stars()}<blockquote>“{esc(r["text"])}”</blockquote>
  <figcaption><img src="{u(r["img"], 160)}" alt="" loading="lazy"><span><strong>{esc(r["name"])}</strong><span>{esc(r["car"])} · {esc(r["svc"])}</span></span></figcaption></figure>'''
    return f'''<section class="block concrete">
  <div class="wrap quotes" data-quotes>
    <div>
      <p class="kicker">What drivers say</p>
      <div class="quote-stage" aria-live="polite">{items}</div>
      <div class="quote-nav"><button type="button" data-prev aria-label="Previous review">{icon('chevron-left')}</button><button type="button" data-next aria-label="Next review">{icon('chevron-right')}</button><span class="count"></span></div>
    </div>
    <aside class="rating-card">
      <div class="big">4.8</div>{stars()}
      <p>Average Google rating from drivers who have used the workshop.</p>
      <a class="btn btn--white" href="testimonials.html">Read more reviews</a>
    </aside>
  </div>
</section>'''


def cta_band(title="Book your car in today.", text="Send your booking on WhatsApp in under two minutes. The free 20-point health check is included.", btn="Book a service", href="book-service.html"):
    return f'''<section class="cta-band"><div class="wrap"><div><h2>{title}</h2><p>{text}</p></div>
<div class="btn-row"><a class="btn btn--white" href="{href}">{btn}</a><a class="btn btn--ghost" href="tel:{PHONE_LINK}">{icon('phone')} Call {PHONE}</a></div></div></section>'''


def services_index(heading=True):
    tabs = '<button type="button" data-cat="all" aria-selected="true">All services</button>' + "".join(
        f'<button type="button" data-cat="{k}" aria-selected="false">{esc(v)}</button>' for k, v in CATS.items())
    rows, imgs = "", ""
    for i, s in enumerate(SERVICES):
        rows += f'''<li><a class="svc-row" href="{s["slug"]}.html" data-slug="{s["slug"]}" data-cat="{s["cat"]}" data-caption="{esc(s["name"])}: {esc(s["short"])}">
  <span class="ico">{icon(s["icon"])}</span><span><h3>{esc(s["name"])}</h3><p>{esc(s["short"])}</p></span>{icon('arrow-up-right', 'go')}</a></li>'''
        imgs += f'<img src="{u(s["img"], 900)}" alt="" data-for="{s["slug"]}" loading="{"eager" if i < 2 else "lazy"}">'
    head = '''<div class="section-head"><div><p class="kicker">Services</p><h2>Mechanical, electrical, body and care, under one roof.</h2></div>
<p class="lead">Every service starts with the free 20-point health check. Pick a service to see what is included and who will work on your car.</p></div>''' if heading else ""
    return f'''<div data-svc-index>{head}
  <div class="svc-tabs" role="tablist" aria-label="Service categories">{tabs}</div>
  <div class="svc-layout">
    <figure class="svc-preview tilt" aria-hidden="true">{imgs}<figcaption></figcaption></figure>
    <ul class="svc-list">{rows}</ul>
  </div>
</div>'''


def wheel_section(full=False):
    infos, chips, hotspots = "", "", ""
    for i, (key, title, text, tech) in enumerate(WHEEL_PARTS):
        t = TECH[tech]
        infos += f'<template data-part-info="{key}"><h4>{esc(title)}</h4><p>{esc(text)}</p><p class="who">Checked by {esc(t["name"])}, {esc(t["role"].lower())}</p></template>'
        chips += f'<li><button type="button" data-part="{key}">{esc(title)}</button></li>'
        hotspots += f'<button class="hotspot" type="button" data-hotspot="{key}" aria-label="{esc(title)}" aria-pressed="false">{i + 1}</button>'
    head = '<h2>Free 20-point health check, on every visit.</h2>' if not full else '<h2>Explore the wheel check.</h2>'
    return f'''<section class="block dark health spot" id="health-check">
  <div class="wrap health-grid" data-wheel3d data-default="brakes">
    <div>
      <div class="wheel-stage"><canvas aria-label="Interactive 3D wheel, brake and suspension assembly. Drag to rotate."></canvas>{hotspots}
        <p class="wheel-hint">{icon('rotate-3d')} Drag to turn it. Tap a number to see the check.</p></div>
      <div class="wheel-fallback"><img src="{u('1760317890322-364a810cd4da', 1000)}" alt="Brake disc and calliper behind a wheel"></div>
    </div>
    <div>
      <p class="kicker">Included free</p>
      {head}
      <p class="lead" style="margin-top:18px">Before any work starts, a technician checks 20 points from the oil to the exhaust and tells you what is fine, what to watch and what needs doing now.</p>
      <div class="wheel-detail" aria-live="polite"></div>
      <ul class="part-list">{chips}</ul>
      {infos}
      <div class="btn-row"><a class="btn btn--red" href="book-service.html">Book a service</a>{'' if full else '<a class="btn btn--ghost" href="health-check.html">See all 20 points</a>'}</div>
    </div>
  </div>
</section>'''


def checklist():
    secs = ""
    for title, items in HEALTH:
        lis = "".join(f"<li>{esc(x)}</li>" for x in items)
        secs += f"<section><h3>{esc(title)}</h3><ol>{lis}</ol></section>"
    return f'<div class="checklist">{secs}</div>'


def team_strip():
    return f'<div class="team-strip">{"".join(tech_card(t) for t in TECHNICIANS)}</div>'


def data_payload():
    return {"technicians": [{"slug": t["slug"], "services": t["services"]} for t in TECHNICIANS]}


DEPT_TEXT = {
    'Mechanical': 'Engines, suspension, brakes, servicing, wheel alignment and tyres.',
    'Electrical & diagnostics': 'Fault codes, wiring, batteries, charging and sensors.',
    'Air conditioning': 'Cooling problems, gas refills, leaks and compressors.',
    'Body shop': 'Panel beating, spray painting, polishing and modifications.',
}

WHEEL_JS = '<script src="assets/js/wheel3d.js" defer></script>'


# ------------------------------------------------------------------ pages
def home():
    reasons = "".join(f'<div class="reason">{icon(i)}<h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i, t, d in REASONS)
    chapters = "".join(f'<button type="button" class="chapter" data-i="{i}"><span class="bar"><i></i></span>{esc(label)}</button>' for i, (v, label) in enumerate(HERO_CHAPTERS))
    videos = "".join(vid(v, cls="", eager=(i == 0)) for i, (v, label) in enumerate(HERO_CHAPTERS))
    body = f'''<section class="hero spot" aria-label="Le Mans Autoworks">
  <div class="hero-media" aria-hidden="true">{videos}</div>
  <div class="wrap hero-content">
    <h1><span class="line"><span>{SLOGAN[0]}</span></span><span class="line"><span>{SLOGAN[1]}</span></span></h1>
    <p class="lead">Le Mans Autoworks is an independent car workshop in Lugogo, Kampala. Servicing, diagnostics, electrical, air conditioning, body and paint, wash and detailing, for 24 makes of car.</p>
    <div class="btn-row"><a class="btn btn--red" href="book-service.html">Book a service</a><a class="btn btn--ghost" href="#health-check">Free 20-point health check</a></div>
    <div class="chapters" role="group" aria-label="Background video">{chapters}
      <button class="video-toggle" type="button" aria-label="Pause background video" data-pause='{icon("pause")}' data-play='{icon("play")}'>{icon('pause')}</button></div>
  </div>
  <div class="hero-strip">
    <div class="wrap">
      <div><strong>3B Lugogo Close</strong>Opposite UMA Showgrounds</div>
      <div><strong>Mon to Sat</strong>Sunday by appointment</div>
      <div><strong><a href="tel:{PHONE_LINK}" style="text-decoration:none">{PHONE}</a></strong>Call or WhatsApp</div>
      <div><strong>4.8 on Google</strong>From local drivers</div>
    </div>
  </div>
</section>
<section class="block"><div class="wrap">{services_index()}</div></section>
{brand_ring()}
{wheel_section()}
<section class="block">
  <div class="wrap">
    <div class="section-head"><div><p class="kicker">Why Le Mans</p><h2>Why drivers bring their cars to us.</h2></div>
    <p class="lead">A workshop that explains before it repairs, with a specialist for each part of your car.</p></div>
    <div class="why-grid">
      <figure class="why-photo tilt"><img src="{u('1771340012378-3c86cb649193', 1000)}" data-zoom="{u('1771340012378-3c86cb649193', 1800)}" alt="Technician inspecting an engine with the bonnet open" loading="lazy"></figure>
      <div class="reasons">{reasons}
        <div class="reason reason--wide">{icon('truck')}<h3>Running a company fleet?</h3><p>Scheduled servicing, one point of contact and a monthly statement for every vehicle. <a class="text-link" href="corporate.html">See fleet accounts</a></p></div>
      </div>
    </div>
  </div>
</section>
<section class="fleet-band block spot">
  {vid('road', cls='band-video')}
  <div class="wrap">
    <div>
      <p class="kicker">Corporate fleets</p>
      <h2>Keeping company vehicles on the road.</h2>
      <ul class="fleet-points">
        <li>{icon('calendar-clock')}<span>Every vehicle serviced on schedule, with reminders before it is due.</span></li>
        <li>{icon('clipboard-check')}<span>A health report for each vehicle after every visit.</span></li>
        <li>{icon('receipt')}<span>One monthly statement instead of a pile of receipts.</span></li>
      </ul>
      <a class="btn btn--white" href="corporate.html">Set up a fleet account</a>
    </div>
    <div>
      <p style="color:#c9ced4;margin-bottom:14px">Trusted by companies, lodges and safari operators including:</p>
      {client_wall(cols=3, cta=False, limit=9, cls="client-wall--cards")}
    </div>
  </div>
</section>
<section class="block">
  <div class="wrap">
    <div class="section-head"><div><p class="kicker">Meet the team</p><h2>Choose the technician who works on your car.</h2></div>
    <p class="lead">Each of our technicians specialises in one part of the car. When you book, you can ask for them by name. <a class="text-link" href="team.html">Meet the whole team</a></p></div>
    {team_strip()}
  </div>
</section>
{quotes_block()}
<section class="video-band" data-scrub>
  {vid('workshop', cls='')}
  <div class="wrap"><div><p class="kicker">The workshop</p><h2>Take a look around before you visit.</h2></div>
  <a class="btn btn--white" href="facility.html">Explore the facility</a></div>
</section>
{cta_band()}'''
    page("index.html", "Le Mans Autoworks | Car service and repairs in Lugogo, Kampala",
         "Independent car workshop in Lugogo, Kampala. Servicing, diagnostics, electrical, AC, body and paint, wash and detailing, with a free 20-point health check on every visit.",
         body, active="home", over_hero=True, extra_js=WHEEL_JS, data=data_payload())


def services_page():
    body = page_hero("Services", "Everything your car needs, in one workshop.",
                     "Sixteen services across mechanical, electrical, body and paint, wash and detailing. Each one starts with a free 20-point health check.",
                     bg_video="redcar",
                     actions=f'<a class="btn btn--red" href="book-service.html">Book a service</a><a class="btn btn--ghost" href="health-check.html">What the health check covers</a>')
    body += f'<section class="block"><div class="wrap">{services_index(heading=False)}</div></section>'
    body += f'''<section class="block concrete"><div class="wrap split">
  <div><p class="kicker">Standard, 4WD and 4x4</p><h2>From city hatchbacks to safari Land Cruisers.</h2>
  <p class="lead" style="margin-top:18px">We work on saloon cars, SUVs, pickups and 4x4s from 24 manufacturers. Tell us what you drive when you book and we will have the right parts and the right technician ready.</p>
  <a class="btn btn--red" href="book-service.html">Choose your car and book</a></div>
  <img class="photo tilt" data-zoom="{u('1625047509168-a7026f36de04', 1800)}" src="{u('1625047509168-a7026f36de04', 1200)}" alt="SUV in the workshop" loading="lazy"></div></section>'''
    body += brands_strip() + cta_band()
    page("services.html", "Services | Le Mans Autoworks Kampala",
         "Engine repair, diagnostics, servicing, suspension, brakes, electrical, AC, alignment, tyres, panel beating, spray painting, modifications, car wash, steaming, detailing and spare parts.",
         body, active="services")


def service_page(s):
    ticks = "".join(f"<li>{icon('check')}<span>{esc(x)}</span></li>" for x in s["includes"])
    techs = s["techs"]
    if techs:
        people = "".join(f'''<div class="mini-tech"><span class="av"><img data-slot src="assets/images/team/{t}.jpg" alt="">{initials(TECH[t]["name"])}</span><span><strong>{esc(TECH[t]["name"])}</strong><span>{esc(TECH[t]["role"])}</span></span></div>''' for t in techs)
        who = f"<h3>Who works on it</h3>{people}"
        book_href = f'book-service.html?service={s["slug"]}&tech={techs[0]}'
    else:
        who = '<h3>Who works on it</h3><p class="muted">Our wash and parts team. No booking needed for a wash: just drive in during opening hours.</p>'
        book_href = f'book-service.html?service={s["slug"]}'
    related = [x for x in SERVICES if x["cat"] == s["cat"] and x["slug"] != s["slug"]][:3]
    cards = "".join(f'''<a class="card tilt" href="{r["slug"]}.html"><div class="photo"><img src="{u(r["img"], 700)}" alt="" loading="lazy"></div><div class="inner"><h3>{esc(r["name"])}</h3><p>{esc(r["short"])}</p></div></a>''' for r in related)
    body = page_hero(f'<a href="services.html">Services</a> / {esc(s["name"])}', esc(s["name"]), esc(s["short"]), bg_img=u(s["img"], 1800),
                     actions=f'<a class="btn btn--red" href="{book_href}">Book {esc(s["name"].lower())}</a><a class="btn btn--ghost" href="https://wa.me/{WA}?text={esc("Hello, I have a question about " + s["name"].lower())}" target="_blank" rel="noopener">Ask on WhatsApp</a>')
    body += f'''<section class="block"><div class="wrap svc-detail">
  <div class="body">
    <h2>What we do</h2>
    <p class="lead">{esc(s["intro"])}</p>
    <h3 style="margin:34px 0 16px">Included</h3>
    <ul class="ticks">{ticks}</ul>
    <h3 style="margin:34px 0 16px">How a visit works</h3>
    <div class="steps">
      <div><b>1</b><h4>Check-in</h4><p>We note your concerns and run the free 20-point health check.</p></div>
      <div><b>2</b><h4>Quote</h4><p>You get a clear explanation and price before any work starts.</p></div>
      <div><b>3</b><h4>Repair</h4><p>Your chosen technician does the work you approved.</p></div>
      <div><b>4</b><h4>Handover</h4><p>We road-test the car and show you what was done.</p></div>
    </div>
    <div class="faq">
      <details><summary>Do I need an appointment?</summary><p>Booking ahead means your technician and parts are ready when you arrive. Walk-ins are welcome Monday to Saturday, and Sunday visits are by appointment.</p></details>
      <details><summary>Can I choose who works on my car?</summary><p>Yes. When you book online you can pick a technician by name, or leave it to us to assign the best person for the job.</p></details>
      <details><summary>Do you work on 4WD and 4x4 vehicles?</summary><p>Yes. We service and repair standard cars, SUVs, pickups and 4x4s from 24 manufacturers.</p></details>
    </div>
  </div>
  <aside class="side-card">
    <div class="photo tilt"><img src="{u(s["img"], 800)}" data-zoom="{u(s["img"], 1800)}" alt="{esc(s["name"])} at Le Mans Autoworks" loading="lazy"></div>
    <div class="inner">{who}
      <a class="btn btn--red" style="width:100%;margin-top:16px" href="{book_href}">Book this service</a>
      <p class="muted" style="font-size:.92rem;margin:12px 0 0">Free 20-point health check included.</p></div>
  </aside>
</div></section>
<section class="block concrete"><div class="wrap"><div class="section-head"><div><p class="kicker">{esc(CATS[s["cat"]])}</p><h2>Related services</h2></div><p><a class="text-link" href="services.html">See all services</a></p></div><div class="cards">{cards}</div></div></section>
{cta_band()}'''
    page(f'{s["slug"]}.html', f'{s["name"]} | Le Mans Autoworks Kampala', s["short"] + " " + s["intro"][:110], body, active="services")


def health_page():
    body = page_hero("Free 20-point health check", "Free 20-point health check.",
                     "Every car that comes in for any service is checked from the oil to the exhaust, at no cost. You get a clear picture of its condition before you leave.",
                     bg_video="dash",
                     actions='<a class="btn btn--red" href="book-service.html">Book a service</a>')
    body += wheel_section(full=True)
    body += f'''<section class="block"><div class="wrap">
  <div class="section-head"><div><p class="kicker">All 20 points</p><h2>What we check.</h2></div>
  <p class="lead">Each point is marked good, monitor or needs attention. Nothing is repaired without your go-ahead.</p></div>
  {checklist()}
</div></section>{cta_band()}'''
    page("health-check.html", "Free 20-point health check | Le Mans Autoworks", "A free 20-point vehicle health check with every service at Le Mans Autoworks, Lugogo, Kampala.",
         body, active="services", extra_js=WHEEL_JS)


def team_page():
    sections = ""
    for d in DEPTS:
        ts = [t for t in TECHNICIANS if t["dept"] == d]
        sections += f'<div class="dept"><div class="dept-intro"><h2>{esc(d)}</h2><p class="muted">{esc(DEPT_TEXT[d])}</p></div><div class="team-grid">{"".join(tech_card(t) for t in ts)}</div></div>'
    body = page_hero("Team", "Meet the people who work on your car.",
                     "Every technician at Le Mans specialises in part of the car. When you book, you can choose who you want to work on yours.",
                     bg_video="reveal",
                     actions='<a class="btn btn--red" href="book-service.html">Book with a technician</a>')
    body += f'<section class="block"><div class="wrap">{sections}</div></section>'
    body += cta_band("Know who you want?", "Pick your technician when you book. They will see your car and your notes before you arrive.", "Book with a technician")
    page("team.html", "Meet the team | Le Mans Autoworks", "Meet the Le Mans Autoworks technicians: mechanical, electrical and diagnostics, air conditioning and body shop specialists.",
         body, active="team")


PLAN = {  # zone key: (x, y, width, depth, height px) on a 5 x 4 grid
    "handover": (0, 0, 2, 1, 26), "parts": (2, 0, 1, 1, 34), "wash": (3, 0, 2, 1, 22),
    "mechanical": (0, 1, 3, 2, 46), "alignment": (3, 1, 2, 1, 30), "diagnostics": (3, 2, 2, 1, 38),
    "body": (0, 3, 5, 1, 54),
}


def facility_page():
    zl, blocks = "", ""
    for i, (key, title, sub_, img, text, ic) in enumerate(ZONES):
        data = f'data-zone="{key}" data-img="{u(img, 1400)}" data-title="{esc(title)}" data-text="{esc(text)}"'
        zl += f'<li><button type="button" aria-pressed="{"true" if i == 0 else "false"}" {data}>{icon(ic)}<strong>{esc(title)}</strong><span>{esc(sub_)}</span></button></li>'
        x, y, w, d, h = PLAN[key]
        blocks += (f'<button type="button" class="blk{" is-on" if i == 0 else ""}" {data} aria-label="{esc(title)}" '
                   f'style="--x:{x};--y:{y};--w:{w};--d:{d};--h:{h}px"><span class="top"><b>{i + 1}</b><em>{esc(title)}</em></span><span class="sa"></span><span class="sb"></span></button>')
    first = ZONES[0]
    cls = ["g1", "g2", "g3", "g4", "g5", "g6"]
    gal = "".join(f'<button type="button" class="{cls[i]} tilt" data-full="{u(pid, 1800)}" aria-label="Open photo: {esc(alt)}"><img src="{u(pid, 900)}" alt="{esc(alt)}" loading="lazy"></button>' for i, (pid, alt) in enumerate(GALLERY))
    body = page_hero("Facility", "Explore the facility.",
                     "Seven working areas on one site in Lugogo, from the moment you hand over your keys to the moment you drive away.",
                     bg_video="workshop")
    body += f'''<section class="block"><div class="wrap">
  <div class="section-head"><div><p class="kicker">Walk through the workshop</p><h2>Where your car goes.</h2></div><p class="lead">Select an area to see what happens there and who works in it.</p></div>
  <div class="zones" data-zones>
    <div class="plan-col">
      <div class="plan-stage spot-light"><div class="plan">{blocks}<span class="plan-gate">Entrance · Lugogo Close</span></div></div>
      <p class="wheel-hint" style="position:static;color:var(--muted);margin-top:8px">{icon('hand')} Tap an area on the map or in the list.</p>
      <ul class="zone-list">{zl}</ul>
    </div>
    <figure class="zone-view tilt" aria-live="polite"><img src="{u(first[3], 1400)}" alt="{esc(first[1])}"><figcaption class="zone-caption"><h3>{esc(first[1])}</h3><p>{esc(first[4])}</p></figcaption></figure>
  </div>
</div></section>
<section class="video-band" data-scrub>{vid('gtr', cls='')}
  <div class="wrap"><div><p class="kicker">Road test</p><h2>Every repair finishes with a drive.</h2></div><p style="max-width:44ch;margin:0;color:#dfe3e7">Before handover, the technician who did the work drives the car to make sure the fault is gone.</p></div></section>
<section class="block concrete"><div class="wrap">
  <div class="section-head"><div><p class="kicker">Gallery</p><h2>Inside the workshop.</h2></div><p class="lead">Tap a photo to see it larger.</p></div>
  <div class="gallery" data-gallery>{gal}</div>
</div></section>
<section class="block"><div class="wrap split">
  <div><p class="kicker">Find us</p><h2>3B Lugogo Close, Kampala.</h2><p class="lead" style="margin-top:16px">Opposite the UMA Showgrounds main gate on Coronation Avenue. Open Monday to Saturday, Sunday by appointment.</p>
  <div class="btn-row"><a class="btn btn--red" href="{MAPS}" target="_blank" rel="noopener">Get directions</a><a class="btn btn--ghost on-light" href="book-service.html">Book a visit</a></div></div>
  <iframe class="map-frame" title="Map showing Le Mans Autoworks in Lugogo" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
</div></section>{cta_band()}'''
    page("facility.html", "Explore the facility | Le Mans Autoworks", "Take a look around the Le Mans Autoworks workshop in Lugogo: mechanical bays, diagnostics, alignment, body and paint, wash bay and parts store.",
         body, active="facility")


def corporate_page():
    body = page_hero("Corporate fleets", "Fleet servicing for Kampala companies.",
                     "Company cars, pickups, vans and safari vehicles, serviced on schedule with one point of contact and one monthly statement.",
                     bg_video="road",
                     actions='<a class="btn btn--red" href="#enquire">Set up a fleet account</a>')
    offers = [
        ("calendar-clock", "Scheduled servicing", "We keep the service calendar for every vehicle and contact you before each one is due."),
        ("clipboard-check", "Health report per vehicle", "The 20-point health check is recorded on every visit, so you can see each vehicle's condition."),
        ("receipt", "One monthly statement", "Work is invoiced on account with a single statement, broken down by vehicle."),
        ("user-check", "One point of contact", "A named contact at the workshop handles your bookings, quotes and approvals."),
        ("clock", "Priority booking", "Fleet vehicles are booked in ahead of the queue to keep downtime short."),
        ("truck", "Any mix of vehicles", "Saloons, SUVs, pickups, vans and 4x4 safari vehicles from 24 makes."),
    ]
    oh = "".join(f'<div class="reason">{icon(i)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in offers)
    body += f'''<section class="block"><div class="wrap">
  <div class="section-head"><div><p class="kicker">Fleet accounts</p><h2>What a fleet account includes.</h2></div><p class="lead">Built for transport managers and finance teams who need vehicles available and costs clear.</p></div>
  <div class="reasons" style="grid-template-columns:repeat(3,minmax(0,1fr))">{oh}</div>
</div></section>
<section class="block concrete"><div class="wrap">
  <div class="section-head"><div><p class="kicker">Our corporate clients</p><h2>Companies that trust us with their vehicles.</h2></div>
  <p class="lead">From manufacturers and insurers to lodges and safari companies.</p></div>
  {client_wall(cols=6, cta=False)}
</div></section>
<section class="block"><div class="wrap">
  <div class="section-head"><div><p class="kicker">How it works</p><h2>Getting started.</h2></div></div>
  <div class="steps">
    <div><b>1</b><h4>Tell us about your fleet</h4><p>Number of vehicles, makes and where they are based.</p></div>
    <div><b>2</b><h4>Fleet check</h4><p>Each vehicle gets the 20-point health check so we start with a clear picture.</p></div>
    <div><b>3</b><h4>Service plan</h4><p>We agree a schedule, approval limits and billing.</p></div>
    <div><b>4</b><h4>Monthly reporting</h4><p>Statements and vehicle reports every month.</p></div>
  </div>
</div></section>
<section class="block concrete" id="enquire"><div class="wrap contact-grid">
  <div><p class="kicker">Fleet enquiry</p><h2>Talk to us about your fleet.</h2><p class="lead" style="margin-top:16px">Send the basics and the workshop will come back to you to arrange a fleet check.</p>
  <ul class="contact-list"><li><span class="ico">{icon('phone')}</span><span><strong><a href="tel:{PHONE_LINK}">{PHONE}</a></strong>Call or WhatsApp</span></li>
  <li><span class="ico">{icon('mail')}</span><span><strong><a href="mailto:{EMAIL}">{EMAIL}</a></strong>Email the workshop</span></li></ul></div>
  <form data-wa-form>
    <div class="field-row"><div class="field"><label for="f-co">Company</label><input id="f-co" name="Company" required></div>
    <div class="field"><label for="f-name">Your name</label><input id="f-name" name="Contact person" required></div></div>
    <div class="field-row"><div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="Phone" type="tel" required></div>
    <div class="field"><label for="f-size">Number of vehicles</label><select id="f-size" name="Fleet size"><option>2 to 5</option><option>6 to 15</option><option>16 to 40</option><option>More than 40</option></select></div></div>
    <div class="field"><label for="f-mix">Vehicle makes and types</label><input id="f-mix" name="Vehicles" placeholder="For example: 6 Toyota Hilux, 3 Land Cruisers, 2 vans"></div>
    <div class="field"><label for="f-msg">Anything else</label><textarea id="f-msg" name="Notes"></textarea></div>
    <button class="btn btn--red" type="submit">Send enquiry on WhatsApp</button>
  </form>
</div></section>'''
    page("corporate.html", "Corporate fleet servicing | Le Mans Autoworks", "Fleet maintenance for Kampala companies: scheduled servicing, per-vehicle health reports, one monthly statement and priority booking.",
         body, active="fleets")


def testimonials_page():
    revs = ""
    for r in REVIEWS:
        revs += f'''<figure class="review">{stars()}<blockquote>“{esc(r["text"])}”</blockquote>
<figcaption><img src="{u(r["img"], 140)}" alt="" loading="lazy"><span><strong>{esc(r["name"])}</strong><span>{esc(r["car"])}</span></span></figcaption><span class="tag">{esc(r["svc"])}</span></figure>'''
    body = page_hero("Reviews", "What drivers say about us.",
                     "Reviews from customers who have brought their cars and company vehicles to Le Mans Autoworks.",
                     bg_video="gtr",
                     actions=f'<a class="btn btn--red" href="book-service.html">Book a service</a>')
    body += f'''<!-- PLACEHOLDER REVIEWS: replace the names, words and photos in src/data.py (REVIEWS) with real customer reviews before going live. -->
<section class="block"><div class="wrap">
  <div class="section-head"><div><div class="rating-card" style="display:inline-block"><div class="big">4.8</div>{stars()}<p style="margin:0">Average Google rating</p></div></div>
  <div><h2>Real cars. Real fixes.</h2><p class="lead" style="margin-top:14px">Had your car serviced with us? We would love to hear how it went.</p>
  <a class="btn btn--ghost on-light" href="https://www.google.com/maps/search/?api=1&query=Le+Mans+Autoworks+Lugogo" target="_blank" rel="noopener">Leave a Google review</a></div></div>
  <div class="review-grid">{revs}</div>
</div></section>{cta_band()}'''
    page("testimonials.html", "Customer reviews | Le Mans Autoworks", "Read reviews from drivers and fleet managers who use Le Mans Autoworks in Lugogo, Kampala.",
         body, active="reviews")


def about_page():
    reasons = "".join(f'<div class="reason">{icon(i)}<h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i, t, d in REASONS)
    body = page_hero("About", "A workshop built around the driver.",
                     "Le Mans Autoworks is an independent car workshop in Lugogo, Kampala, for standard, 4WD and 4x4 vehicles.",
                     bg_video="sunset")
    body += f'''<section class="block"><div class="wrap split">
  <div><p class="kicker">Who we are</p><h2>{SLOGAN[0]} {SLOGAN[1]}</h2>
  <p class="lead" style="margin-top:18px">We named the workshop after the world's most famous endurance race because the same things matter on Kampala roads: preparation, careful work and cars that keep going.</p>
  <p>Our technicians each specialise in one part of the car, so the person who works on your suspension is not the same person who resprays your bumper. You can choose who you want when you book, and every visit starts with a free 20-point health check.</p>
  <p>We are on 3B Lugogo Close, opposite the UMA Showgrounds main gate, open Monday to Saturday with Sunday visits by appointment.</p>
  <div class="figures"><div><strong>24</strong><span>car brands serviced</span></div><div><strong>16</strong><span>services under one roof</span></div><div><strong>20</strong><span>points checked free</span></div></div></div>
  <img class="photo tilt" data-zoom="assets/img/workshop-13.jpg" src="assets/img/workshop-13.jpg" alt="Classic car with its bonnet open in the workshop yard">
</div></section>
<section class="block concrete"><div class="wrap">
  <div class="section-head"><div><p class="kicker">Why choose Le Mans</p><h2>What you can expect from us.</h2></div></div>
  <div class="reasons" style="grid-template-columns:repeat(3,minmax(0,1fr))">{reasons}</div>
</div></section>
<section class="block"><div class="wrap">
  <div class="section-head"><div><p class="kicker">The team</p><h2>Specialists for every part of your car.</h2></div><p><a class="text-link" href="team.html">Meet the team</a></p></div>
  {team_strip()}
</div></section>
{brands_strip()}
{cta_band()}'''
    page("about.html", "About Le Mans Autoworks | Lugogo, Kampala", "Le Mans Autoworks is an independent car workshop in Lugogo, Kampala, with specialist technicians and a free 20-point health check.",
         body, active="about")


def contact_page():
    body = page_hero("Contact", "Talk to the workshop.", "Call, WhatsApp or visit us in Lugogo. For bookings, the quickest way is the online booking form.",
                     bg_video="night",
                     actions='<a class="btn btn--red" href="book-service.html">Book a service</a>')
    body += f'''<section class="block"><div class="wrap contact-grid">
  <div>
    <ul class="contact-list">
      <li><span class="ico">{icon('phone')}</span><span><strong><a href="tel:{PHONE_LINK}">{PHONE}</a></strong>Call the workshop</span></li>
      <li><span class="ico">{brand_icon('whatsapp')}</span><span><strong><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp us</a></strong>Usually the fastest reply</span></li>
      <li><span class="ico">{icon('mail')}</span><span><strong><a href="mailto:{EMAIL}">{EMAIL}</a></strong>For quotes and fleet enquiries</span></li>
      <li><span class="ico">{icon('map-pin')}</span><span><strong><a href="{MAPS}" target="_blank" rel="noopener">3B Lugogo Close</a></strong>{ADDRESS.replace('3B Lugogo Close, ', '')}</span></li>
      <li><span class="ico">{icon('clock')}</span><span><strong>Monday to Saturday</strong>Sunday by appointment</span></li>
    </ul>
    <h3 style="margin:10px 0 16px">Quick question</h3>
    <form data-wa-form>
      <div class="field-row"><div class="field"><label for="c-name">Name</label><input id="c-name" name="Name" required></div>
      <div class="field"><label for="c-phone">Phone</label><input id="c-phone" name="Phone" type="tel" required></div></div>
      <div class="field"><label for="c-car">Car make and model</label><input id="c-car" name="Car"></div>
      <div class="field"><label for="c-msg">Your question</label><textarea id="c-msg" name="Question" required></textarea></div>
      <button class="btn btn--red" type="submit">Send on WhatsApp</button>
    </form>
  </div>
  <iframe class="map-frame" title="Map showing Le Mans Autoworks in Lugogo" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
</div></section>'''
    page("contact.html", "Contact | Le Mans Autoworks Kampala", f"Call {PHONE}, WhatsApp or visit Le Mans Autoworks at {ADDRESS}.", body, active="contact")


def booking_page():
    groups = ""
    for k, label in CATS.items():
        chips = "".join(f'<label class="chip" data-label="{esc(s["name"])}"><input type="checkbox" name="service" value="{s["slug"]}"><span>{icon(s["icon"])}{esc(s["name"])}</span></label>' for s in SERVICES if s["cat"] == k)
        groups += f'<div class="choice-group"><h4>{esc(label)}</h4><div class="chips">{chips}</div></div>'
    groups += f'<div class="choice-group"><h4>Not sure</h4><div class="chips"><label class="chip" data-label="Health check and advice"><input type="checkbox" name="service" value="health-check"><span>{icon("clipboard-check")}Just the health check and advice</span></label></div></div>'
    brands = "".join(f'<label class="brand-opt" data-label="{esc(n)}"><input type="radio" name="brand" value="{s}"><span>{logo_mark(s, f, n)}{esc(n)}</span></label>' for s, n, f in BRANDS)
    brands += '<label class="brand-opt" data-label="Other make"><input type="radio" name="brand" value="other"><span><span class="other">+</span>Other make</span></label>'
    techs = f'<label class="tech-opt" data-label="Any available technician"><input type="radio" name="tech" value="any" checked><span><span class="av">{icon("users")}</span><span><strong>Any available</strong><em>We assign the best fit</em><small>The workshop picks the specialist for the work you chose.</small></span></span></label>'
    for t in TECHNICIANS:
        techs += f'''<label class="tech-opt" data-tech="{t["slug"]}" data-label="{esc(t["name"])} ({esc(t["role"])})"><input type="radio" name="tech" value="{t["slug"]}"><span><span class="av"><img data-slot src="assets/images/team/{t["slug"]}.jpg" alt="">{initials(t["name"])}</span>
<span><strong>{esc(t["name"])}</strong><em>{esc(t["role"])}</em><small>{esc(", ".join(t["skills"]))}</small><span class="match" hidden></span></span></span></label>'''
    body = f'''<section class="page-hero spot">{vid('pov', eager=True)}
  <div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / Book a service</div><h1>Book a service.</h1>
  <p class="lead">Six quick steps. Your booking is sent to the workshop on WhatsApp and they confirm the time with you.</p></div></section>
<section class="block"><div class="wrap booking" id="booking">
  <div>
    <ol class="progress" aria-label="Booking steps"><li>Services</li><li>Your car</li><li>Technician</li><li>Date</li><li>Your details</li><li>Send</li></ol>

    <div class="step"><h2>What does your car need?</h2><p class="muted">Choose one or more. The free 20-point health check is included either way.</p>
      {groups}<p class="form-error" role="alert"></p>
      <div class="step-nav"><span></span><button class="btn btn--red" type="button" data-next>Continue to your car</button></div></div>

    <div class="step"><h2>Which car are we working on?</h2><p class="muted">Choose the make so we have the right tools and parts ready.</p>
      <div class="brand-picker" role="radiogroup" aria-label="Car make">{brands}</div>
      <div class="field-row" style="margin-top:22px"><div class="field"><label for="bk-model">Model</label><input id="bk-model" placeholder="For example: Land Cruiser Prado"></div>
      <div class="field"><label for="bk-year">Year</label><input id="bk-year" inputmode="numeric" placeholder="For example: 2016"></div></div>
      <div class="field"><label for="bk-reg">Number plate (optional)</label><input id="bk-reg" placeholder="UBA 123X"></div>
      <p class="form-error" role="alert"></p>
      <div class="step-nav"><button class="btn btn--ghost on-light" type="button" data-back>Back</button><button class="btn btn--red" type="button" data-next>Continue to technician</button></div></div>

    <div class="step"><h2>Who would you like to work on it?</h2><p class="muted">Technicians who cover the services you chose are shown first.</p>
      <div class="tech-picker" role="radiogroup" aria-label="Preferred technician">{techs}</div>
      <p class="form-error" role="alert"></p>
      <div class="step-nav"><button class="btn btn--ghost on-light" type="button" data-back>Back</button><button class="btn btn--red" type="button" data-next>Continue to date</button></div></div>

    <div class="step"><h2>When would you like to come in?</h2><p class="muted">Open Monday to Saturday. Sunday visits are by appointment.</p>
      <div class="field" style="max-width:320px"><label for="bk-date">Preferred date</label><input id="bk-date" type="date"></div>
      <div class="choice-group"><h4>Time of day</h4><div class="chips">
        <label class="chip" data-label="Morning"><input type="radio" name="slot" value="morning" checked><span>Morning</span></label>
        <label class="chip" data-label="Afternoon"><input type="radio" name="slot" value="afternoon"><span>Afternoon</span></label>
        <label class="chip" data-label="Any time"><input type="radio" name="slot" value="any"><span>Any time</span></label></div></div>
      <div class="choice-group"><h4>Visit type</h4><div class="chips">
        <label class="chip" data-label="Drop off the car"><input type="radio" name="visit" value="drop" checked><span>I will drop the car off</span></label>
        <label class="chip" data-label="Wait at the workshop"><input type="radio" name="visit" value="wait"><span>I will wait</span></label></div></div>
      <p class="form-error" role="alert"></p>
      <div class="step-nav"><button class="btn btn--ghost on-light" type="button" data-back>Back</button><button class="btn btn--red" type="button" data-next>Continue to your details</button></div></div>

    <div class="step"><h2>How can we reach you?</h2><p class="muted">The workshop uses these details to confirm your booking.</p>
      <div class="field-row"><div class="field"><label for="bk-name">Full name</label><input id="bk-name" autocomplete="name"></div>
      <div class="field"><label for="bk-phone">Phone number</label><input id="bk-phone" type="tel" autocomplete="tel" placeholder="07XX XXX XXX"></div></div>
      <div class="field"><label for="bk-notes">Anything we should know?</label><textarea id="bk-notes" placeholder="Noises, warning lights, when the problem started"></textarea></div>
      <p class="form-error" role="alert"></p>
      <div class="step-nav"><button class="btn btn--ghost on-light" type="button" data-back>Back</button><button class="btn btn--red" type="button" data-next>Review booking</button></div></div>

    <div class="step"><h2>Check and send.</h2><p class="muted">Sending opens WhatsApp with your booking written out. Press send in WhatsApp to finish.</p>
      <table class="review-table"><tbody id="bk-review"></tbody></table>
      <label class="consent"><input type="checkbox" id="bk-consent"><span>These details are correct and I am happy to share them with Le Mans Autoworks.</span></label>
      <p class="form-error" role="alert"></p>
      <p class="notice" id="bk-sent" hidden>WhatsApp has opened in a new tab. Press send there and the workshop will confirm your time. No WhatsApp? Call <a href="tel:{PHONE_LINK}">{PHONE}</a>.</p>
      <div class="step-nav"><button class="btn btn--ghost on-light" type="button" data-back>Back</button><button class="btn btn--red" type="button" id="bk-send">{brand_icon('whatsapp')} Send booking on WhatsApp</button></div></div>
  </div>
  <aside class="summary" aria-label="Your booking so far"><h3>Your booking</h3>
    <dl><div><dt>Services</dt><dd data-sum="services">—</dd></div><div><dt>Car</dt><dd data-sum="vehicle">—</dd></div>
    <div><dt>Technician</dt><dd data-sum="tech">—</dd></div><div><dt>Preferred visit</dt><dd data-sum="when">—</dd></div></dl>
    <div class="free">{icon('clipboard-check')}<span>Free 20-point health check included with this booking.</span></div>
  </aside>
</div></section>'''
    page("book-service.html", "Book a service | Le Mans Autoworks", "Book your car service online: choose services, your car brand, your preferred technician and a date. Sent straight to the workshop on WhatsApp.",
         body, active="", data=data_payload())


def redirect(name, target):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(f'<!doctype html><meta charset="utf-8"><title>Le Mans Autoworks</title><meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"><a href="{target}">Continue</a>\n')


if __name__ == "__main__":
    home(); services_page(); health_page(); team_page(); facility_page(); corporate_page()
    testimonials_page(); about_page(); contact_page(); booking_page()
    for s in SERVICES:
        service_page(s)
    redirect("work.html", "facility.html")
    print("built", len([f for f in os.listdir(OUT) if f.endswith(".html")]), "pages")
