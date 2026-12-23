"""Builds the Intonate static site (English and German) into OUT.

All copy lives in content_en.py and content_de.py; this file holds layout only.
Run:  python3 build.py site
In the copy, [[text]] renders as a dashed "to confirm" marker and {key|text} links to another page.
"""
import json, os, re, sys, html
from content_en import EN
from content_de import DE

OUT = sys.argv[1] if len(sys.argv) > 1 else "site"
BASE = "https://intonate.net"
COPY = {"en": EN, "de": DE}

MIC = '''<svg viewBox="0 0 30 38" aria-hidden="true"><rect x="8" y="1" width="14" height="22" rx="7" fill="#E3702B"/><path d="M4 16v1a11 11 0 0 0 22 0v-1" fill="none" stroke="#1C2230" stroke-width="2.6" stroke-linecap="round"/><path d="M15 28v6M9 36h12" stroke="#1C2230" stroke-width="2.6" stroke-linecap="round"/></svg>'''
MIC_LIGHT = MIC.replace('#1C2230', '#FBF7F2')
CHAT = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.5L3 21l2-5.6A8.4 8.4 0 1 1 21 11.5z"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.8 2z"/></svg>'
PIN = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
MENU = '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
IN = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.2 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/></svg>'
WAVE = '<svg class="wave" viewBox="0 0 400 120" preserveAspectRatio="none" aria-hidden="true">' + ''.join(
    f'<rect x="{i*10+2}" y="{60-h/2}" width="5" height="{h}" rx="2.5" fill="#FBF7F2"/>'
    for i, h in enumerate([10,18,30,46,28,60,84,52,36,70,96,64,40,24,50,78,104,72,44,30,58,88,62,34,20,40,66,90,58,32,22,44,70,48,28,16,30,20,12,8])) + '</svg>'
ICONS = {
 "mind": '<svg viewBox="0 0 40 40" aria-hidden="true" fill="none" stroke="#E3702B" stroke-width="2.4" stroke-linecap="round"><circle cx="20" cy="20" r="15"/><path d="M13 20h4l3-7 3 14 3-7h3"/></svg>',
 "body": '<svg viewBox="0 0 40 40" aria-hidden="true" fill="none" stroke="#E3702B" stroke-width="2.4" stroke-linecap="round"><circle cx="20" cy="8" r="4"/><path d="M20 13v13M11 18l9-3 9 3M14 37l6-11 6 11"/></svg>',
 "voice": '<svg viewBox="0 0 40 40" aria-hidden="true" fill="none" stroke="#E3702B" stroke-width="2.4" stroke-linecap="round"><path d="M6 20h2M12 14v12M18 8v24M24 12v16M30 16v8M34 19v2"/></svg>',
}

# key: (en slug, de slug). Home is index.html.
SLUGS = {
 "home": ("", ""),
 "eps": ("executive-power-speaking", "executive-power-speaking"),
 "voice": ("leadership-voice", "stimmtraining"),
 "corporate": ("corporate", "firmen"),
 "approach": ("approach", "ansatz"),
 "about": ("about", "ueber-mich"),
 "assessment": ("assessment", "analyse"),
 "blog": ("blog", "blog"),
 "workshops": ("workshops", "workshops"),
 "vo": ("voiceover-radio", "voiceover-radio"),
 "powerspeak": ("powerspeak-business-english", "powerspeak-business-english"),
 "legal": ("legal-notice", "impressum"),
 "privacy": ("privacy", "datenschutz"),
}
NAV = ["eps", "voice", "corporate", "approach", "about", "blog"]
FOOT_PROG = ["eps", "voice", "corporate"]
FOOT_MORE = ["workshops", "vo", "powerspeak"]
FOOT_SITE = ["approach", "about", "blog", "assessment"]

def slug(key, lang): return SLUGS[key][0 if lang == "en" else 1]
def href(key, lang): return "index.html" if key == "home" else slug(key, lang) + ".html"
def canon(key, lang): return f"{BASE}/{lang}/" if key == "home" else f"{BASE}/{lang}/{slug(key, lang)}"
def label(key, lang, short=False):
    c = COPY[lang]
    return c["nav"].get(key, c["labels"][key]) if short else c["labels"][key]

def fmt(s, lang):
    """[[x]] -> placeholder marker; {key|text} -> link to that page."""
    s = re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span class="ph">{m.group(1)}</span>', s)
    s = re.sub(r"\{(\w+)\|(.+?)\}", lambda m: f'<a href="{href(m.group(1), lang)}">{m.group(2)}</a>', s)
    return s

def jsonld():
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "ProfessionalService", "@id": BASE + "/#org", "name": "Intonate",
         "alternateName": "Intonate | Executive Power Speaking", "url": BASE + "/",
         "slogan": "Executive Power Speaking: the art and science of leadership presence and communication",
         "founder": {"@id": BASE + "/#prakash"}, "areaServed": ["DE", "IN", "Worldwide"],
         "knowsAbout": ["Executive communication", "Leadership presence", "Voice coaching", "Public speaking", "Rhetorik"]},
        {"@type": "Person", "@id": BASE + "/#prakash", "name": "Prakash Paul",
         "jobTitle": "International Voice, Speech and Executive Communication Coach",
         "worksFor": {"@id": BASE + "/#org"},
         "sameAs": ["https://www.linkedin.com/in/prakash-paul-10a59b42/"]}]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'

def head(lang, key, title, desc):
    t = COPY[lang]["ui"]
    cur = lambda k: ' aria-current="page"' if k == key else ''
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon(key, lang)}">
<link rel="alternate" hreflang="en" href="{canon(key, 'en')}">
<link rel="alternate" hreflang="de" href="{canon(key, 'de')}">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Intonate">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon(key, lang)}">
<meta property="og:locale" content="{'en_GB' if lang == 'en' else 'de_DE'}">
<meta name="theme-color" content="#FBF7F2">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 30 38'%3E%3Crect x='8' y='1' width='14' height='22' rx='7' fill='%23E3702B'/%3E%3Cpath d='M4 16v1a11 11 0 0 0 22 0v-1M15 28v6M9 36h12' fill='none' stroke='%231C2230' stroke-width='2.6' stroke-linecap='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="../assets/site.css?v=20261223">
{jsonld() if key == "home" else ""}
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<div class="preview" role="note">{t["preview"]}</div>
<header class="site-head">
  <div class="wrap head-in">
    <a class="logo" href="index.html" aria-label="Intonate">{MIC}<span>Intonate</span></a>
    <nav class="nav" id="nav" aria-label="{t['nav_label']}">
      {''.join(f'<a href="{href(k, lang)}"{cur(k)}>{label(k, lang, True)}</a>' for k in NAV)}
      <a class="nav-cta" href="{href('assessment', lang)}"{cur('assessment')}>{t["cta_short"]}</a>
    </nav>
    <div class="lang" aria-label="Language / Sprache">
      <a href="../en/{href(key, 'en')}" hreflang="en" lang="en"{' aria-current="true"' if lang == 'en' else ''}>EN</a>
      <a href="../de/{href(key, 'de')}" hreflang="de" lang="de"{' aria-current="true"' if lang == 'de' else ''}>DE</a>
    </div>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="{t['menu']}">{MENU}</button>
    <a class="btn btn-primary btn-sm head-cta" href="{href('assessment', lang)}" data-track="header_assessment">{t["cta_short"]}</a>
  </div>
</header>
'''

def foot(lang):
    t = COPY[lang]["ui"]
    li = lambda keys: ''.join(f'<li><a href="{href(k, lang)}">{label(k, lang)}</a></li>' for k in keys)
    return f'''
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="logo" href="index.html" aria-label="Intonate">{MIC_LIGHT}<span>Intonate</span></a>
        <p>{t["foot_tag"]}</p>
        <p class="foot-claim">{t["claim"]}</p>
        <div class="social"><a href="https://www.linkedin.com/in/prakash-paul-10a59b42/" aria-label="Prakash Paul on LinkedIn" rel="noopener">{IN}</a></div>
        <p class="small foot-social">Instagram, YouTube, Facebook <span class="ph">{t["tbc"]}</span></p>
      </div>
      <div><h3>{t["foot_prog"]}</h3><ul>{li(FOOT_PROG)}</ul><h3 class="foot-h2">{t["foot_more"]}</h3><ul>{li(FOOT_MORE)}</ul></div>
      <div><h3>{t["foot_site"]}</h3><ul>{li(FOOT_SITE)}<li><a href="{href('legal', lang)}">{label('legal', lang)}</a></li><li><a href="{href('privacy', lang)}">{label('privacy', lang)}</a></li></ul></div>
      <div><h3>{t["foot_contact"]}</h3><ul>
        <li>{fmt(t["email_ph"], lang)}</li>
        <li>{fmt(t["phone_de"], lang)}</li>
        <li>{fmt(t["phone_in"], lang)}</li>
        <li>{t["where"]}</li>
      </ul></div>
    </div>
    <div class="foot-base">
      <span>© <span id="year">2026</span> Intonate, Prakash Paul. {t["rights"]} <a href="{href('legal', lang)}#copyright">{t["ip_link"]}</a></span>
      <span><a href="../en/index.html" hreflang="en" lang="en">English</a> · <a href="../de/index.html" hreflang="de" lang="de">Deutsch</a></span>
    </div>
  </div>
</footer>
<div class="mbar">
  <a class="btn btn-ghost" href="{href('assessment', lang)}#contact" data-track="mbar_contact">{CHAT} {t["contact_short"]}</a>
  <a class="btn btn-primary" href="{href('assessment', lang)}" data-track="mbar_assessment">{t["cta_mobile"]}</a>
</div>
<script src="../assets/site.js?v=20261223" defer></script>
</body>
</html>
'''

# ---------- section renderers ----------
def band(s): return f' class="band-{s["band"]}"' if s.get("band") else ''
def paras(ps, lang, cls=""): return ''.join(f'<p{cls}>{fmt(p, lang)}</p>' for p in ps)

def r_hero(s, lang, key):
    btns = ''.join(f'<a class="btn {"btn-primary" if i == 0 else "btn-ghost"}" href="{href(k, lang)}" data-track="hero_{k}">{txt}</a>'
                   for i, (txt, k) in enumerate(s.get("buttons", [])))
    btns = f'<div class="hero-ctas">{btns}</div>' if btns else ''
    proof = ''
    if s.get("proof"):
        proof = '<ul class="proof">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in s["proof"]) + '</ul>'
        if s.get("proof_note"):
            proof += f'<p class="proof-note">{fmt(s["proof_note"], lang)}</p>'
    eyebrow = f'<p class="label">{fmt(s["eyebrow"], lang)}</p>' if s.get("eyebrow") else ''
    sub = paras(s.get("sub", []), lang, ' class="lede"')
    if s.get("portrait"):
        name, role, ph = s["portrait"]
        return (f'<section class="hero"><div class="wrap hero-grid"><div>{eyebrow}<h1>{s["h1"]}</h1>{sub}{btns}{proof}</div>'
                f'<figure class="portrait">{WAVE}<svg class="mic" viewBox="0 0 30 38" aria-hidden="true"><rect x="8" y="1" width="14" height="22" rx="7" fill="#E3702B"/><path d="M4 16v1a11 11 0 0 0 22 0v-1M15 28v6M9 36h12" fill="none" stroke="#FBF7F2" stroke-width="2.6" stroke-linecap="round"/></svg>'
                f'<span class="ph">{ph}</span><figcaption><strong>{name}</strong>{role}</figcaption></figure></div></section>')
    return f'<section class="hero hero-page"><div class="wrap">{eyebrow}<h1>{s["h1"]}</h1>{sub}{btns}{proof}</div></section>'

def r_text(s, lang, key):
    if s.get("split"):
        return f'<section{band(s)}><div class="wrap split"><div><h2>{s["h2"]}</h2></div><div>{paras(s["p"], lang)}</div></div></section>'
    return f'<section{band(s)}><div class="wrap narrow"><h2>{s["h2"]}</h2>{paras(s["p"], lang)}</div></section>'

def r_bullets(s, lang, key):
    items = ''.join(f'<li><b>{fmt(i[0], lang)}</b> {fmt(i[1], lang)}</li>' if isinstance(i, tuple) else f'<li>{fmt(i, lang)}</li>' for i in s["items"])
    return (f'<section{band(s)}><div class="wrap split"><div><h2>{s["h2"]}</h2></div><div>{paras(s.get("intro", []), lang)}'
            f'<ul class="ticks">{items}</ul>{paras(s.get("after", []), lang)}</div></div></section>')

def r_chips(s, lang, key):
    return (f'<section{band(s)}><div class="wrap"><div class="section-head"><h2>{s["h2"]}</h2></div>'
            f'<ul class="audience">{"".join(f"<li>{i}</li>" for i in s["items"])}</ul>'
            f'{paras(s.get("after", []), lang, " class=after")}</div></section>')

def r_method(s, lang, key):
    arts = ''.join(f'<article>{ICONS[ic]}<h3>{h}</h3><p>{fmt(p, lang)}</p></article>' for ic, h, p in s["items"])
    link = f'<p class="method-link"><a href="{href(s["link"][1], lang)}">{s["link"][0]} →</a></p>' if s.get("link") else ''
    return f'<section class="band-ink"><div class="wrap"><div class="section-head"><h2>{s["h2"]}</h2></div><div class="method">{arts}</div>{link}</div></section>'

def r_cards(s, lang, key):
    more = COPY[lang]["ui"]["more"]
    cards = ''.join(f'<article class="card"><h3>{h}</h3><p>{fmt(p, lang)}</p><a class="more" href="{href(k, lang)}" data-track="card_{k}" aria-label="{more}: {h}">{more} →</a></article>'
                    for h, p, k in s["items"])
    return f'<section{band(s)}><div class="wrap"><div class="section-head"><h2>{s["h2"]}</h2></div><div class="cards">{cards}</div></div></section>'

def r_coach(s, lang, key):
    link = f'<p class="coach-link"><a href="{href("about", lang)}" data-track="about_more">{s["link"]} →</a></p>' if s.get("link") else ''
    return (f'<section{band(s)}><div class="wrap about-grid"><div class="about-photo">{MIC}<span class="ph">{s["photo"]}</span></div>'
            f'<div><p class="label">{s.get("label", "")}</p><h2>{s["h2"]}</h2>{paras(s["p"], lang)}{link}</div></div></section>')

def r_quotes(s, lang, key):
    attr = ' lang="en"' if lang != "en" else ''
    figs = ''.join(f'<figure><blockquote{attr}>“{q}”</blockquote><figcaption><span class="avatar" aria-hidden="true">{ini}</span><span><b>{n}</b>{r}</span></figcaption></figure>'
                   for q, n, r, ini in EN["quotes"])
    return f'<section class="band-teal" id="testimonials"><div class="wrap"><div class="section-head"><h2>{s["h2"]}</h2><p class="small">{fmt(s["note"], lang)}</p></div><div class="quotes">{figs}</div></div></section>'

def r_cta(s, lang, key):
    return (f'<section class="band-teal cta-band"><div class="wrap narrow"><h2>{s["h2"]}</h2>{paras(s["p"], lang)}'
            f'<p class="cta-btn"><a class="btn btn-primary" href="{href(s.get("to", "assessment"), lang)}" data-track="cta_{key}">{s["button"]}</a></p></div></section>')

def r_steps(s, lang, key):
    items = ''.join(f'<li><span>{fmt(i, lang)}</span></li>' for i in s["items"])
    return f'<section{band(s)}><div class="wrap split"><div><h2>{s["h2"]}</h2></div><div><ol class="steps">{items}</ol>{paras(s.get("after", []), lang, " class=after")}</div></div></section>'

def r_posts(s, lang, key):
    posts = ''.join(f'<article class="post"><p class="tag">{s["tag"]}</p><h3>{h}</h3></article>' for h in s["items"])
    return f'<section{band(s)}><div class="wrap"><div class="section-head"><h2>{s["h2"]}</h2></div><div class="posts">{posts}</div></div></section>'

def r_form(s, lang, key):
    f, t = COPY[lang]["form"], COPY[lang]["ui"]
    countries = ''.join(f'<option>{c}</option>' for c in f["countries"])
    return f'''<section class="band-teal" id="contact"><div class="wrap contact-grid">
  <div>
    <h2>{f["h"]}</h2>
    <p>{f["p"]}</p>
    <ul class="contact-list">
      <li>{MAIL}<span>{fmt(t["email_ph"], lang)}</span></li>
      <li>{PHONE}<span>{fmt(t["phone_de"], lang)}</span></li>
      <li>{CHAT}<span>{fmt(t["phone_in"], lang)}</span></li>
      <li>{PIN}<span>{t["where"]}</span></li>
    </ul>
  </div>
  <form class="enquiry" data-form="assessment" name="assessment" novalidate>
    <div class="row2">
      <div class="field"><label for="f-name">{f["name"]} *</label><input id="f-name" name="full_name" autocomplete="name" required></div>
      <div class="field"><label for="f-role">{f["role"]} *</label><input id="f-role" name="designation" autocomplete="organization-title" required></div>
    </div>
    <div class="row2">
      <div class="field"><label for="f-org">{f["org"]} *</label><input id="f-org" name="organisation" autocomplete="organization" required></div>
      <div class="field"><label for="f-country">{f["country"]} *</label><select id="f-country" name="country" required><option value="">{f["choose"]}</option>{countries}</select></div>
    </div>
    <div class="row2">
      <div class="field"><label for="f-email">{f["email"]} *</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-phone">{f["phone"]}</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
    </div>
    <div class="field"><label for="f-chal">{f["challenges"]} *</label><textarea id="f-chal" name="challenges" required></textarea></div>
    <div class="field"><label for="f-goals">{f["goals"]} *</label><textarea id="f-goals" name="objectives" required></textarea></div>
    <div class="field"><label for="f-lang">{f["lang"]}</label><select id="f-lang" name="language"><option{" selected" if lang == "en" else ""}>English</option><option{" selected" if lang == "de" else ""}>Deutsch</option></select></div>
    <div class="check"><input id="f-consent" name="consent" type="checkbox" required><label for="f-consent">{fmt(f["consent"], lang)} *</label></div>
    <button class="btn btn-primary" type="submit" data-track="form_submit">{f["send"]}</button>
    <p class="form-note">{f["note"]}</p>
    <p class="form-done" tabindex="-1" hidden>{f["done"]}</p>
  </form>
</div></section>'''

def r_legal(s, lang, key):
    body = ''.join(f'<h2 id="{hid}">{h}</h2>' + paras(ps, lang) for (hid, h), ps in s["parts"])
    return f'<section class="legal-sec"><div class="wrap narrow legal">{body}</div></section>'

R = {"hero": r_hero, "text": r_text, "bullets": r_bullets, "chips": r_chips, "method": r_method, "cards": r_cards,
     "coach": r_coach, "quotes": r_quotes, "cta": r_cta, "steps": r_steps, "posts": r_posts, "form": r_form, "legal": r_legal}

def page(lang, key):
    p = COPY[lang]["pages"][key]
    body = ''.join(R[s["type"]](s, lang, key) for s in p["sections"])
    return head(lang, key, p["title"], p["desc"]) + f'<main id="main">{body}</main>' + foot(lang)

ROOT = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Intonate | Executive Power Speaking</title>
<meta name="description" content="Executive communication coaching with Prakash Paul. Choose English or Deutsch.">
<link rel="canonical" href="{BASE}/">
<link rel="alternate" hreflang="en" href="{BASE}/en/">
<link rel="alternate" hreflang="de" href="{BASE}/de/">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<link rel="stylesheet" href="assets/site.css?v=20261223">
<script>
  try {{
    var saved = localStorage.getItem('intonate-lang');
    var l = saved || ((navigator.language || 'en').toLowerCase().indexOf('de') === 0 ? 'de' : 'en');
    location.replace(l + '/index.html');
  }} catch (e) {{}}
</script>
</head>
<body>
<main class="stub"><div class="wrap" style="text-align:center">
  <p class="logo" style="justify-content:center;margin-bottom:24px">{MIC}<span>Intonate</span></p>
  <p><a class="btn btn-primary" href="en/index.html" hreflang="en">English</a> &nbsp; <a class="btn btn-ghost" href="de/index.html" hreflang="de" lang="de">Deutsch</a></p>
</div></main>
</body>
</html>
'''

if __name__ == "__main__":
    for lang in ("en", "de"):
        os.makedirs(f"{OUT}/{lang}", exist_ok=True)
        keep = {href(k, lang) for k in SLUGS}
        for fn in os.listdir(f"{OUT}/{lang}"):        # remove pages that no longer exist
            if fn.endswith(".html") and fn not in keep:
                os.remove(os.path.join(OUT, lang, fn))
        for k in SLUGS:
            with open(f"{OUT}/{lang}/{href(k, lang)}", "w") as fh:
                fh.write(page(lang, k))
    with open(f"{OUT}/index.html", "w") as fh:
        fh.write(ROOT)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for key in SLUGS:
        if key in ("legal", "privacy"):
            continue
        for l in ("en", "de"):
            sm.append(f'  <url><loc>{canon(key, l)}</loc><xhtml:link rel="alternate" hreflang="en" href="{canon(key, "en")}"/><xhtml:link rel="alternate" hreflang="de" href="{canon(key, "de")}"/></url>')
    sm.append('</urlset>')
    with open(f"{OUT}/sitemap.xml", "w") as fh:
        fh.write("\n".join(sm) + "\n")
    with open(f"{OUT}/robots.txt", "w") as fh:
        fh.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    print("built", OUT)
