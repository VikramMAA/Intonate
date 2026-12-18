"""Builds the Intonate static site (EN + DE home pages, placeholder pages) into OUT."""
import json, os, sys, html
OUT = sys.argv[1]
BASE = "https://intonate.net"

MIC = '''<svg viewBox="0 0 30 38" aria-hidden="true"><rect x="8" y="1" width="14" height="22" rx="7" fill="#E3702B"/><path d="M4 16v1a11 11 0 0 0 22 0v-1" fill="none" stroke="#1C2230" stroke-width="2.6" stroke-linecap="round"/><path d="M15 28v6M9 36h12" stroke="#1C2230" stroke-width="2.6" stroke-linecap="round"/></svg>'''
MIC_LIGHT = MIC.replace('#1C2230', '#FBF7F2')
CHAT = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.5L3 21l2-5.6A8.4 8.4 0 1 1 21 11.5z"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
PIN = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
MENU = '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
IN = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.2 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/></svg>'
WAVE = '<svg class="wave" viewBox="0 0 400 120" preserveAspectRatio="none" aria-hidden="true">' + ''.join(
    f'<rect x="{i*10+2}" y="{60-h/2}" width="5" height="{h}" rx="2.5" fill="#FBF7F2"/>'
    for i, h in enumerate([10,18,30,46,28,60,84,52,36,70,96,64,40,24,50,78,104,72,44,30,58,88,62,34,20,40,66,90,58,32,22,44,70,48,28,16,30,20,12,8])) + '</svg>'
ICON_MIND = '<svg viewBox="0 0 40 40" aria-hidden="true" fill="none" stroke="#E3702B" stroke-width="2.4" stroke-linecap="round"><circle cx="20" cy="20" r="15"/><path d="M13 20h4l3-7 3 14 3-7h3"/></svg>'
ICON_BODY = '<svg viewBox="0 0 40 40" aria-hidden="true" fill="none" stroke="#E3702B" stroke-width="2.4" stroke-linecap="round"><circle cx="20" cy="8" r="4"/><path d="M20 13v13M11 18l9-3 9 3M14 37l6-11 6 11"/></svg>'
ICON_VOICE = '<svg viewBox="0 0 40 40" aria-hidden="true" fill="none" stroke="#E3702B" stroke-width="2.4" stroke-linecap="round"><path d="M6 20h2M12 14v12M18 8v24M24 12v16M30 16v8M34 19v2"/></svg>'

# Pages: key -> (en slug, de slug, en label, de label). Home is index.
PAGES = [
    ("voice", "voice-training", "stimmtraining", "Voice training", "Stimmtraining"),
    ("eps", "executive-power-speaking", "executive-power-speaking", "Executive Power Speaking", "Executive Power Speaking"),
    ("vo", "voiceover-radio", "voiceover-radio", "Voiceover and radio", "Voiceover und Radio"),
    ("workshops", "workshops", "workshops", "Workshops", "Workshops"),
    ("corporate", "corporate", "firmen", "Corporate training", "Firmentrainings"),
    ("about", "about", "ueber-mich", "About", "Über mich"),
    ("blog", "blog", "blog", "Blog", "Blog"),
    ("contact", "contact", "kontakt", "Contact", "Kontakt"),
]
NAV_KEYS = ["voice", "eps", "vo", "workshops", "about", "blog", "contact"]

def slug(key, lang):
    for k, en, de, *_ in PAGES:
        if k == key:
            return en if lang == "en" else de
def label(key, lang):
    for k, en, de, len_, lde in PAGES:
        if k == key:
            return len_ if lang == "en" else lde
def href(key, lang):
    return "index.html" if key == "home" else slug(key, lang) + ".html"
def canon(key, lang):
    return f"{BASE}/{lang}/" if key == "home" else f"{BASE}/{lang}/{slug(key, lang)}"

T = {
 "en": dict(
   skip="Skip to content", menu="Menu", book="Book a free discovery call", book_short="Book a call",
   wa="WhatsApp", preview="<strong>Preview draft.</strong> Items marked “to confirm” are waiting on photos, prices, dates or contact details from Prakash.",
   tbc="to confirm", foot_tag="The Voice, Communication and Broadcast Academy. Mind, body and voice, trained to broadcast standard.",
   foot_prog="Programmes", foot_more="More", foot_contact="Get in touch", rights="Intonate. All rights reserved.",
   imprint="Imprint", privacy="Privacy", lang_name="English"),
 "de": dict(
   skip="Zum Inhalt springen", menu="Menü", book="Kostenloses Erstgespräch buchen", book_short="Gespräch buchen",
   wa="WhatsApp", preview="<strong>Vorschau-Entwurf.</strong> Mit „zu bestätigen“ markierte Stellen warten noch auf Fotos, Preise, Termine oder Kontaktdaten von Prakash.",
   tbc="zu bestätigen", foot_tag="The Voice, Communication and Broadcast Academy. Kopf, Körper und Stimme, trainiert auf Broadcast-Niveau.",
   foot_prog="Programme", foot_more="Mehr", foot_contact="Kontakt", rights="Intonate. Alle Rechte vorbehalten.",
   imprint="Impressum", privacy="Datenschutz", lang_name="Deutsch"),
}

def ph(lang, text=None):
    return f'<span class="ph">{text or T[lang]["tbc"]}</span>'

def head(lang, key, title, desc, extra=""):
    other = "de" if lang == "en" else "en"
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="A bilingual website for Intonate, a voice and executive speaking coaching business. It presents voice training, the Executive Power Speaking programme, voiceover and radio training, workshops, testimonials and an enquiry form, in warm amber, deep teal and ink on an off-white page. It is a coaching or speaker training website.">
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon(key, lang)}">
<link rel="alternate" hreflang="en" href="{canon(key, 'en')}">
<link rel="alternate" hreflang="de" href="{canon(key, 'de')}">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon(key, lang)}">
<meta property="og:locale" content="{'en_GB' if lang == 'en' else 'de_DE'}">
<meta name="theme-color" content="#FBF7F2">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 30 38'%3E%3Crect x='8' y='1' width='14' height='22' rx='7' fill='%23E3702B'/%3E%3Cpath d='M4 16v1a11 11 0 0 0 22 0v-1M15 28v6M9 36h12' fill='none' stroke='%231C2230' stroke-width='2.6' stroke-linecap='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="../assets/site.css">
{extra}
</head>
<body>
<a class="skip" href="#main">{T[lang]["skip"]}</a>
<div class="preview" role="note">{T[lang]["preview"]}</div>
<header class="site-head">
  <div class="wrap head-in">
    <a class="logo" href="index.html" aria-label="Intonate home">{MIC}<span>Intonate</span></a>
    <nav class="nav" id="nav" aria-label="{'Main' if lang == 'en' else 'Hauptmenü'}">
      {''.join(f'<a href="{href(k, lang)}"{" aria-current=page" if k == key else ""}>{label(k, lang)}</a>' for k in NAV_KEYS)}
    </nav>
    <div class="lang" aria-label="Language">
      <a href="../en/{href(key, 'en')}" hreflang="en" lang="en" {'aria-current="true"' if lang == 'en' else ''}>EN</a>
      <a href="../de/{href(key, 'de')}" hreflang="de" lang="de" {'aria-current="true"' if lang == 'de' else ''}>DE</a>
    </div>
    <a class="head-wa" href="{href('contact', lang)}" aria-label="WhatsApp" data-track="header_whatsapp">{CHAT}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="{T[lang]['menu']}">{MENU}</button>
    <a class="btn btn-ghost btn-sm head-cta" href="index.html#contact" data-track="header_book">{T[lang]["book_short"]}</a>
  </div>
</header>
'''

def foot(lang):
    t = T[lang]
    prog = ["voice", "eps", "vo", "workshops", "corporate"]
    more = ["about", "blog", "contact"]
    return f'''
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="logo" href="index.html" aria-label="Intonate home">{MIC_LIGHT}<span>Intonate</span></a>
        <p>{t["foot_tag"]}</p>
        <div class="social">
          <a href="https://www.linkedin.com/in/prakash-paul-10a59b42/" aria-label="Prakash Paul on LinkedIn" rel="noopener">{IN}</a>
        </div>
        <p class="small" style="margin-top:12px">Instagram, YouTube, Facebook {ph(lang)}</p>
      </div>
      <div><h3>{t["foot_prog"]}</h3><ul>{''.join(f'<li><a href="{href(k, lang)}">{label(k, lang)}</a></li>' for k in prog)}</ul></div>
      <div><h3>{t["foot_more"]}</h3><ul>{''.join(f'<li><a href="{href(k, lang)}">{label(k, lang)}</a></li>' for k in more)}<li><a href="#">{t["imprint"]}</a> {ph(lang)}</li><li><a href="#">{t["privacy"]}</a> {ph(lang)}</li></ul></div>
      <div><h3>{t["foot_contact"]}</h3><ul>
        <li><a href="mailto:paulpraku@gmail.com">paulpraku@gmail.com</a></li>
        <li>WhatsApp {ph(lang)}</li>
        <li>{'Location and time zone' if lang == 'en' else 'Standort und Zeitzone'} {ph(lang)}</li>
      </ul></div>
    </div>
    <div class="foot-base">
      <span>© <span id="year">2026</span> {t["rights"]}</span>
      <span><a href="../en/index.html" hreflang="en" lang="en">English</a> · <a href="../de/index.html" hreflang="de" lang="de">Deutsch</a></span>
    </div>
  </div>
</footer>
<div class="mbar">
  <a class="btn btn-ghost" href="{href('contact', lang)}" data-track="mbar_whatsapp">{CHAT} {t["wa"]}</a>
  <a class="btn btn-primary" href="index.html#contact" data-track="mbar_book">{t["book_short"]}</a>
</div>
<script src="../assets/site.js" defer></script>
</body>
</html>
'''

def jsonld(lang, faqs):
    org = {
      "@context": "https://schema.org",
      "@graph": [
        {"@type": "Organization", "@id": BASE + "/#org", "name": "Intonate",
         "alternateName": "The Voice, Communication and Broadcast Academy", "url": BASE + "/",
         "founder": {"@id": BASE + "/#prakash"}, "email": "paulpraku@gmail.com",
         "knowsAbout": ["Voice training", "Public speaking", "Executive presence", "Voiceover", "Radio presenting"]},
        {"@type": "Person", "@id": BASE + "/#prakash", "name": "Prakash Paul",
         "jobTitle": "Voice and communication coach", "worksFor": {"@id": BASE + "/#org"},
         "sameAs": ["https://www.linkedin.com/in/prakash-paul-10a59b42/"],
         "description": "Radio broadcaster, presenter and voiceover artist with more than 20 years behind the microphone. NLP Master Trainer and neuroscience coach."},
        {"@type": "Course", "name": "Executive Power Speaking", "provider": {"@id": BASE + "/#org"},
         "description": "Voice, body language and presentation coaching for professionals, in three formats: a 3-week course, an accelerated programme and a 1-day intensive.",
         "inLanguage": "en"},
        {"@type": "FAQPage", "mainEntity": [
           {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, schema in faqs if schema]}
      ]}
    return '<script type="application/ld+json">' + json.dumps(org, ensure_ascii=False) + '</script>'

C = {}
C["en"] = dict(
  title="Voice coach and executive speaking training | Intonate",
  desc="Voice training and executive speaking coaching with Prakash Paul: 20+ years on air, 20,000+ people trained. Speak with calm, clear presence in meetings, on stage and on camera.",
  h1="Speak with presence. Voice coaching for leaders and professionals.",
  lede="20 years on air. More than 20,000 people trained. I help executives, lawyers, doctors and creators speak with calm, clear authority, in meetings, on stage and on camera.",
  cta2="See the programmes",
  proof=[("20+", "years as a radio broadcaster, presenter and voiceover artist"), ("20,000+", "people trained"), ("NLP", "Master Trainer (NFNLP, USA)"), ("Neuro", "science coach")],
  portrait_ph="Photo of Prakash in a session",
  portrait_cap=("Prakash Paul", "Founder of Intonate. Broadcaster, voice and communication coach."),
  aud_h="Who I work with",
  aud_p="People whose work depends on being heard, trusted and remembered.",
  aud=["Executives and founders", "Lawyers and doctors", "Sales and marketing leaders", "MBA students", "Podcasters and creators", "Actors and media professionals", "Aspiring voiceover artists and radio presenters"],
  why_h="How you say it decides whether people listen",
  why_p=["Your ideas can be sharp and your slides polished, but listeners judge you by your voice, your pace and your presence long before they weigh your argument.",
         "Voice training gives you that presence on purpose: a voice with weight, speech that flows without hesitation, and the words to sound as credible as you are."],
  method_q="My Mind, Body, Voice method combines neuroscience with the performance techniques I used every day as a broadcaster.",
  method=[(ICON_MIND, "Mind", "Calm the nerves that make you rush, freeze or ramble, so you can think clearly while you speak."),
          (ICON_BODY, "Body", "Breath, posture and gesture that support your voice and signal confidence before you say a word."),
          (ICON_VOICE, "Voice", "Control of tone, pitch and pace, with the projection to carry warmth and authority in any room.")],
  prog_h="Programmes",
  prog_p="Three ways to work with me, from one-to-one coaching to broadcast training.",
  prog=[("voice", "Voice training", "For anyone who wants a stronger, clearer voice",
         ["Breathing and voice support", "Projection, clarity and modulation", "A practical studio approach, not a classroom lecture"]),
        ("eps", "Executive Power Speaking", "For emerging leaders to senior executives",
         ["Voice and speech analysis to start", "Body language and presentation structure", "Video-recorded practice with expert critique"]),
        ("vo", "Voiceover and radio presenting", "For aspiring voiceover artists and radio presenters",
         ["Voice evaluation and RJ training", "Demo development and production", "Guidance on radio and ad work"])],
  more="Find out more",
  eps_label="Flagship programme",
  eps_h="Executive Power Speaking",
  eps_p="A structured programme for professionals who present, persuade and lead. Every format starts with an analysis of your voice and speech, and ends with a personal progress roadmap and a certificate.",
  formats=[("3-week course", "360 minutes of coaching each week"), ("Accelerated programme", "Three 180-minute sessions"), ("1-day intensive", "One 8-hour day, ideal if you are travelling in")],
  facts=[("From price", None), ("Next dates", None)],
  curriculum=[("Voice workout", "Breath support, strength and projection, expression, modulation and clear consonants and vowels."),
              ("Body language", "Stance, gesture, movement and spatial anchoring, including the MOVE technique."),
              ("Presentation structure", "Purpose, audience awareness and formats that connect your message to both logic and emotion."),
              ("Openings and closings", "Strong starts and endings using metaphor, quotes, anecdotes and storytelling."),
              ("One-to-one communication", "Rapport, persuasion and speaking without hesitation in conversations that matter.")],
  eps_cta="Ask about Executive Power Speaking",
  ws_h="Upcoming weekend workshops",
  ws=[("Mind, Body, Voice: Executive Reset and Performance Workshop", "A weekend to reset how you think, stand and sound under pressure."),
      ("Public Speaking and Confidence Workshop for Young People", "A supportive, practical start in speaking up for teenagers and young adults.")],
  ws_when="Date and venue", ws_cta="Join the next workshop",
  t_h="What clients say",
  t_note="Quotes from clients on intonate.net. Full names, roles and photos to be confirmed with each client before launch.",
  quotes=[("Prakash treats voice as a complete system, not a narrow skill upgrade.", "Venkatesh Majji", "Founder and CEO, Elephant Edge", "VM"),
          ("I recommend this class to anyone who aspires to be a good communicator.", "Krishna Pradeep", "TV anchor, news channel", "KP"),
          ("The class is worth every rupee and Mr Prakash paul delivers more than promised.", "Sriram", "Radio jockey", "S"),
          ("Dear Sir, your classes at the voice training workshop were simply splendid.", "S. Panduranga", "Advocate", "SP")],
  about_label="About Prakash",
  about_h="Twenty years behind the microphone, now in your corner",
  about_p=["I spent more than two decades as a radio broadcaster, presenter and voiceover artist. I learned, live and on air, what makes people keep listening and what makes them switch off.",
           "Today I bring those broadcast techniques together with neuroscience and NLP to help professionals sound and speak with impact, in conversations, meetings, boardrooms and on stage."],
  creds=["20+ years in radio, presenting and voiceover", "Certified voice and communication coach", "TEFL and business language coach (TEFL Institute Berlin)", "NLP Master Trainer (NFNLP, USA)", "Neuroscience coach", "More than 20,000 people trained"],
  about_cta="Read my story", about_ph="Photo of Prakash",
  blog_h="Practical tips from the blog",
  blog_p="New articles every day on speaking with confidence, training your voice and handling nerves.",
  posts=[("Stage fright", "How to calm public speaking anxiety in the five minutes before you speak"),
         ("Voice training", "Voice training at home: a ten-minute daily warm-up"),
         ("Executive presence", "Why your pace matters more than your words in a meeting")],
  blog_ph="Planned topics, live once articles publish",
  faq_h="Common questions",
  faqs=[("Who is the training for?", "Executives, founders, lawyers, doctors, sales teams, MBA students, podcasters, creators, media professionals and anyone who wants to speak with more impact.", True),
        ("How does a programme start?", "Every programme begins with an analysis of your voice and speech, so the coaching targets what will make the biggest difference for you.", True),
        ("What formats are there for Executive Power Speaking?", "A 3-week course with 360 minutes of coaching a week, an accelerated programme of three 180-minute sessions, or a 1-day intensive of eight hours.", True),
        ("What does it cost?", "Prices to be confirmed. Book a free discovery call and we will find the right format for you.", False)],
  c_h="Let’s talk about your voice",
  c_p="Book a free discovery call. Tell me what you want to improve and I will suggest the format that fits.",
  c_loc="Location and time zone",
  f_name="Name", f_email="Email", f_goal="What would you like to improve?", f_lang="Preferred language",
  f_goals=["Speaking with confidence", "Executive presence", "Voice quality", "Presentations and pitches", "Voiceover or radio", "Something else"],
  f_msg="Anything else I should know? (optional)", f_send="Send my enquiry",
  f_note="I reply within one working day. Your details are used only to answer your enquiry.",
  f_done="Thank you. This is a preview, so the form is not connected yet. At launch it will send your enquiry to Prakash and a confirmation to you.",
)
C["de"] = dict(
  title="Stimmtraining und Rhetorik für Führungskräfte | Intonate",
  desc="Stimmtraining, Rhetorik und Hilfe bei Lampenfieber mit Prakash Paul: über 20 Jahre am Mikrofon, mehr als 20.000 Menschen trainiert. Sprechen Sie ruhig, klar und überzeugend.",
  h1="Sprechen Sie mit Präsenz. Stimmtraining und Rhetorik für Führungskräfte.",
  lede="20 Jahre am Mikrofon. Mehr als 20.000 Menschen trainiert. Ich helfe Führungskräften, Juristen, Ärzten und Creators, in Meetings, auf der Bühne und vor der Kamera ruhig, klar und überzeugend zu sprechen.",
  cta2="Programme ansehen",
  proof=[("20+", "Jahre als Radiomoderator, Sprecher und Voiceover-Künstler"), ("20.000+", "Menschen trainiert"), ("NLP", "Master Trainer (NFNLP, USA)"), ("Neuro", "wissenschaftlicher Coach")],
  portrait_ph="Foto von Prakash im Training",
  portrait_cap=("Prakash Paul", "Gründer von Intonate. Moderator, Stimm- und Kommunikationscoach."),
  aud_h="Mit wem ich arbeite",
  aud_p="Mit Menschen, deren Erfolg davon abhängt, gehört, ernst genommen und erinnert zu werden.",
  aud=["Führungskräfte und Gründer", "Juristen und Ärzte", "Vertrieb und Marketing", "MBA-Studierende", "Podcaster und Creators", "Schauspieler und Medienprofis", "Angehende Sprecher und Radiomoderatoren"],
  why_h="Lampenfieber? Sie können lernen, damit zu arbeiten.",
  why_p=["Fast jeder kennt es: der Puls steigt, die Stimme wird dünn, die Gedanken springen. Lampenfieber ist normal. Entscheidend ist, was Sie damit machen.",
         "Gute Rhetorik beginnt nicht beim Text, sondern bei Atem, Haltung und Stimme. Genau dort setzt mein Training an, damit Sie auch unter Druck souverän klingen."],
  method_q="Meine Methode „Mind, Body, Voice“ verbindet Erkenntnisse der Neurowissenschaft mit den Techniken, die ich jeden Tag am Mikrofon genutzt habe.",
  method=[(ICON_MIND, "Kopf", "Die Nervosität beruhigen, die Sie hetzen, stocken oder abschweifen lässt, damit Sie beim Sprechen klar denken."),
          (ICON_BODY, "Körper", "Atem, Haltung und Gestik, die Ihre Stimme tragen und Souveränität zeigen, bevor Sie ein Wort sagen."),
          (ICON_VOICE, "Stimme", "Tonlage, Tempo und Betonung bewusst steuern und mit Wärme und Autorität jeden Raum erreichen.")],
  prog_h="Programme",
  prog_p="Drei Wege, mit mir zu arbeiten: vom Einzelcoaching bis zum Training für Radio und Voiceover.",
  prog=[("voice", "Stimmtraining", "Für alle, die kräftiger und klarer sprechen möchten",
         ["Atmung und Stimmstütze", "Stimmkraft, Deutlichkeit und Modulation", "Praxisnah aus dem Studio, kein Frontalunterricht"]),
        ("eps", "Executive Power Speaking", "Für Nachwuchsführungskräfte bis Top-Management",
         ["Stimm- und Sprechanalyse zum Start", "Körpersprache und Präsentationsaufbau", "Videoaufzeichnung mit Feedback vom Profi"]),
        ("vo", "Voiceover und Radiomoderation", "Für angehende Sprecher und Moderatoren",
         ["Stimmanalyse und Moderationstraining", "Entwicklung und Produktion Ihres Demos", "Begleitung für Radio- und Werbeaufträge"])],
  more="Mehr erfahren",
  eps_label="Das Hauptprogramm",
  eps_h="Executive Power Speaking",
  eps_p="Ein strukturiertes Rhetorik- und Stimmtraining für Fachleute, die präsentieren, überzeugen und führen. Jedes Format beginnt mit einer Analyse Ihrer Stimme und Sprechweise und endet mit einem persönlichen Entwicklungsplan und einem Zertifikat.",
  formats=[("3-Wochen-Kurs", "360 Minuten Coaching pro Woche"), ("Kompaktprogramm", "Drei Einheiten à 180 Minuten"), ("Intensivtag", "Ein Tag mit 8 Stunden, ideal bei Anreise")],
  facts=[("Preis ab", None), ("Nächste Termine", None)],
  curriculum=[("Stimmtraining", "Atemstütze, Stimmkraft und Projektion, Ausdruck, Modulation und deutliche Artikulation."),
              ("Körpersprache", "Stand, Gestik, Bewegung und Raumpräsenz, einschließlich der MOVE-Technik."),
              ("Präsentationsaufbau", "Ziel, Publikum und Formate, die Ihre Botschaft mit Verstand und Gefühl verbinden."),
              ("Einstieg und Schluss", "Starke Anfänge und Enden mit Metaphern, Zitaten, Anekdoten und Storytelling."),
              ("Gespräche unter vier Augen", "Beziehung aufbauen, überzeugen und ohne Zögern sprechen, wenn es darauf ankommt.")],
  eps_cta="Zu Executive Power Speaking anfragen",
  ws_h="Kommende Wochenend-Workshops",
  ws=[("Mind, Body, Voice: Executive Reset und Performance Workshop", "Ein Wochenende, um neu zu justieren, wie Sie unter Druck denken, stehen und klingen."),
      ("Rhetorik und Selbstvertrauen für junge Menschen", "Ein ermutigender, praktischer Einstieg ins freie Sprechen für Jugendliche und junge Erwachsene.")],
  ws_when="Termin und Ort", ws_cta="Am nächsten Workshop teilnehmen",
  t_h="Das sagen Klienten",
  t_note="Originalzitate von Klienten auf intonate.net (Englisch). Vollständige Namen, Funktionen und Fotos werden vor dem Start mit jedem Klienten abgestimmt.",
  quotes=None,  # same as EN, kept in original English
  about_label="Über Prakash",
  about_h="Zwanzig Jahre am Mikrofon, jetzt an Ihrer Seite",
  about_p=["Mehr als zwei Jahrzehnte habe ich als Radiomoderator, Sprecher und Voiceover-Künstler gearbeitet. Live auf Sendung habe ich gelernt, was Menschen zuhören lässt und was sie abschalten lässt.",
           "Heute verbinde ich diese Broadcast-Techniken mit Neurowissenschaft und NLP, damit Fachleute in Gesprächen, Meetings, Vorstandssitzungen und auf der Bühne mit Wirkung sprechen."],
  creds=["Über 20 Jahre Radio, Moderation und Voiceover", "Zertifizierter Stimm- und Kommunikationscoach", "TEFL- und Business-Language-Coach (TEFL Institute Berlin)", "NLP Master Trainer (NFNLP, USA)", "Neurowissenschaftlicher Coach", "Mehr als 20.000 Menschen trainiert"],
  about_cta="Meine Geschichte", about_ph="Foto von Prakash",
  blog_h="Praxistipps aus dem Blog",
  blog_p="Täglich neue Artikel zu Rhetorik, Stimmtraining und dem Umgang mit Lampenfieber.",
  posts=[("Lampenfieber", "Lampenfieber überwinden: was in den letzten fünf Minuten vor dem Auftritt hilft"),
         ("Stimmtraining", "Stimme trainieren zu Hause: ein Aufwärmprogramm in zehn Minuten"),
         ("Rhetorik", "Rhetorik lernen: warum Ihr Tempo im Meeting mehr zählt als jedes Wort")],
  blog_ph="Geplante Themen, sichtbar sobald die Artikel erscheinen",
  faq_h="Häufige Fragen",
  faqs=[("Für wen ist das Training gedacht?", "Für Führungskräfte, Gründer, Juristen, Ärzte, Vertriebsteams, MBA-Studierende, Podcaster, Creators, Medienprofis und alle, die mit mehr Wirkung sprechen möchten.", True),
        ("Wie beginnt ein Programm?", "Jedes Programm startet mit einer Analyse Ihrer Stimme und Sprechweise. So setzt das Coaching genau dort an, wo es für Sie den größten Unterschied macht.", True),
        ("Welche Formate gibt es bei Executive Power Speaking?", "Einen 3-Wochen-Kurs mit 360 Minuten Coaching pro Woche, ein Kompaktprogramm mit drei Einheiten à 180 Minuten oder einen Intensivtag mit acht Stunden.", True),
        ("Was kostet das Training?", "Preise folgen. Buchen Sie ein kostenloses Erstgespräch, und wir finden gemeinsam das passende Format.", False)],
  c_h="Sprechen wir über Ihre Stimme",
  c_p="Buchen Sie ein kostenloses Erstgespräch. Sagen Sie mir, woran Sie arbeiten möchten, und ich schlage Ihnen das passende Format vor.",
  c_loc="Standort und Zeitzone",
  f_name="Name", f_email="E-Mail", f_goal="Woran möchten Sie arbeiten?", f_lang="Bevorzugte Sprache",
  f_goals=["Sicherer auftreten", "Executive Presence", "Stimmqualität", "Präsentationen und Pitches", "Voiceover oder Radio", "Etwas anderes"],
  f_msg="Möchten Sie noch etwas ergänzen? (optional)", f_send="Anfrage senden",
  f_note="Ich antworte innerhalb eines Werktags. Ihre Angaben nutze ich nur, um Ihre Anfrage zu beantworten.",
  f_done="Vielen Dank. Dies ist eine Vorschau, das Formular ist noch nicht verbunden. Nach dem Start geht Ihre Anfrage an Prakash, und Sie erhalten eine Bestätigung.",
)
C["de"]["quotes"] = C["en"]["quotes"]

def home(lang):
    c, t = C[lang], T[lang]
    return head(lang, "home", c["title"], c["desc"], jsonld(lang, c["faqs"])) + f'''
<main id="main">
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <h1>{c["h1"]}</h1>
      <p class="lede">{c["lede"]}</p>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="#contact" data-track="hero_book">{t["book"]}</a>
        <a class="btn btn-ghost" href="#programmes" data-track="hero_programmes">{c["cta2"]}</a>
      </div>
      <ul class="proof">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in c["proof"])}</ul>
    </div>
    <figure class="portrait" style="margin:0">
      {WAVE}
      <svg class="mic" viewBox="0 0 30 38" aria-hidden="true"><rect x="8" y="1" width="14" height="22" rx="7" fill="#E3702B"/><path d="M4 16v1a11 11 0 0 0 22 0v-1M15 28v6M9 36h12" fill="none" stroke="#FBF7F2" stroke-width="2.6" stroke-linecap="round"/></svg>
      {ph(lang, c["portrait_ph"])}
      <figcaption><strong>{c["portrait_cap"][0]}</strong>{c["portrait_cap"][1]}</figcaption>
    </figure>
  </div>
</section>

<section class="band-sand" aria-labelledby="aud-h">
  <div class="wrap">
    <div class="section-head"><h2 id="aud-h">{c["aud_h"]}</h2><p>{c["aud_p"]}</p></div>
    <ul class="audience">{''.join(f'<li>{a}</li>' for a in c["aud"])}</ul>
  </div>
</section>

<section class="band-ink" aria-labelledby="why-h">
  <div class="wrap">
    <div class="split">
      <div><h2 id="why-h">{c["why_h"]}</h2></div>
      <div>{''.join(f'<p>{p}</p>' for p in c["why_p"])}</div>
    </div>
    <p class="quote-line" style="margin-top:28px">{c["method_q"]}</p>
    <div class="method">{''.join(f'<article>{i}<h3>{h}</h3><p>{p}</p></article>' for i, h, p in c["method"])}</div>
  </div>
</section>

<section id="programmes" aria-labelledby="prog-h">
  <div class="wrap">
    <div class="section-head"><h2 id="prog-h">{c["prog_h"]}</h2><p>{c["prog_p"]}</p></div>
    <div class="cards">{''.join(f"""<article class="card"><h3>{h}</h3><p class="for">{fr}</p><ul>{''.join(f'<li>{x}</li>' for x in li)}</ul><a class="more" href="{href(k, lang)}" data-track="card_{k}" aria-label="{c['more']}: {h}">{c['more']} →</a></article>""" for k, h, fr, li in c["prog"])}</div>
  </div>
</section>

<section class="band-sand" aria-labelledby="eps-h">
  <div class="wrap eps">
    <div>
      <p class="label">{c["eps_label"]}</p>
      <h2 id="eps-h">{c["eps_h"]}</h2>
      <p>{c["eps_p"]}</p>
      <div class="formats">{''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in c["formats"])}</div>
      <div class="facts">{''.join(f'<span>{a}: {ph(lang)}</span>' for a, _ in c["facts"])}</div>
      <p style="margin-top:24px"><a class="btn btn-ghost" href="#contact" data-track="eps_enquire">{c["eps_cta"]}</a></p>
    </div>
    <ol class="steps">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in c["curriculum"])}</ol>
  </div>
</section>

<section aria-labelledby="ws-h">
  <div class="wrap">
    <div class="section-head"><h2 id="ws-h">{c["ws_h"]}</h2></div>
    <div class="workshops">{''.join(f'<article class="workshop"><h3>{h}</h3><p class="when">{c["ws_when"]}: {ph(lang)}</p><p>{p}</p><a class="more" href="{href("workshops", lang)}" data-track="workshop_{n}">{c["ws_cta"]} →</a></article>' for n, (h, p) in enumerate(c["ws"]))}</div>
  </div>
</section>

<section class="band-teal" id="testimonials" aria-labelledby="t-h">
  <div class="wrap">
    <div class="section-head"><h2 id="t-h">{c["t_h"]}</h2><p class="small">{c["t_note"]}</p></div>
    <div class="quotes">{''.join(f'<figure><blockquote{" lang=en" if lang == "de" else ""}>“{q}”</blockquote><figcaption><span class="avatar" aria-hidden="true">{ini}</span><span><b>{n}</b>{r}</span></figcaption></figure>' for q, n, r, ini in c["quotes"])}</div>
  </div>
</section>

<section aria-labelledby="about-h">
  <div class="wrap about-grid">
    <div class="about-photo">{MIC}{ph(lang, c["about_ph"])}</div>
    <div>
      <p class="label">{c["about_label"]}</p>
      <h2 id="about-h">{c["about_h"]}</h2>
      {''.join(f'<p>{p}</p>' for p in c["about_p"])}
      <ul class="creds">{''.join(f'<li>{x}</li>' for x in c["creds"])}</ul>
      <p style="margin-top:24px"><a href="{href("about", lang)}" data-track="about_more">{c["about_cta"]} →</a></p>
    </div>
  </div>
</section>

<section class="band-sand" aria-labelledby="blog-h">
  <div class="wrap">
    <div class="section-head"><h2 id="blog-h">{c["blog_h"]}</h2><p>{c["blog_p"]} {ph(lang, c["blog_ph"])}</p></div>
    <div class="posts">{''.join(f'<article class="post"><p class="tag">{tg}</p><h3><a href="{href("blog", lang)}">{h}</a></h3></article>' for tg, h in c["posts"])}</div>
  </div>
</section>

<section class="faq" id="faq" aria-labelledby="faq-h">
  <div class="wrap" style="max-width:860px">
    <h2 id="faq-h">{c["faq_h"]}</h2>
    {''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a, _ in c["faqs"])}
  </div>
</section>

<section class="band-teal" id="contact" aria-labelledby="c-h">
  <div class="wrap contact-grid">
    <div>
      <h2 id="c-h">{c["c_h"]}</h2>
      <p>{c["c_p"]}</p>
      <ul class="contact-list">
        <li>{MAIL}<a href="mailto:paulpraku@gmail.com">paulpraku@gmail.com</a></li>
        <li>{CHAT}<span>WhatsApp {ph(lang)}</span></li>
        <li>{PIN}<span>{c["c_loc"]} {ph(lang)}</span></li>
      </ul>
    </div>
    <form class="enquiry" data-form="enquiry" novalidate name="enquiry">
      <div class="row2">
        <div class="field"><label for="f-name">{c["f_name"]}</label><input id="f-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="f-email">{c["f_email"]}</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      </div>
      <div class="row2">
        <div class="field"><label for="f-goal">{c["f_goal"]}</label><select id="f-goal" name="goal">{''.join(f'<option>{g}</option>' for g in c["f_goals"])}</select></div>
        <div class="field"><label for="f-lang">{c["f_lang"]}</label><select id="f-lang" name="language"><option{" selected" if lang == "en" else ""}>English</option><option{" selected" if lang == "de" else ""}>Deutsch</option></select></div>
      </div>
      <div class="field"><label for="f-msg">{c["f_msg"]}</label><textarea id="f-msg" name="message"></textarea></div>
      <button class="btn btn-primary" type="submit" data-track="form_submit">{c["f_send"]}</button>
      <p class="form-note">{c["f_note"]}</p>
      <p class="form-done" tabindex="-1" hidden>{c["f_done"]}</p>
    </form>
  </div>
</section>
</main>
''' + foot(lang)

STUB = {
 "en": dict(h="This page is coming next", p="The home page is built first. This page will follow the same layout and answer the same questions in the same order:",
            items=["Who it is for", "What changes for you", "Format and length", "Starting price", "Next dates", "How to book"],
            back="Back to the home page"),
 "de": dict(h="Diese Seite folgt als Nächstes", p="Zuerst ist die Startseite entstanden. Diese Seite folgt im selben Aufbau und beantwortet dieselben Fragen in derselben Reihenfolge:",
            items=["Für wen es ist", "Was sich für Sie ändert", "Format und Dauer", "Preis ab", "Nächste Termine", "So buchen Sie"],
            back="Zurück zur Startseite"),
}
DESCS = {
 "voice": ("Voice training with a broadcaster: breathing, projection, clarity and modulation.", "Stimmtraining mit einem Profi aus dem Radio: Atmung, Stimmkraft, Deutlichkeit und Modulation."),
 "eps": ("Executive Power Speaking: voice, body language and presentation coaching for leaders.", "Executive Power Speaking: Stimmtraining, Körpersprache und Rhetorik für Führungskräfte."),
 "vo": ("Voiceover and radio presenting training, demo production and voice evaluation.", "Training für Voiceover und Radiomoderation, Demoproduktion und Stimmanalyse."),
 "workshops": ("Weekend workshops on voice, presence and confidence.", "Wochenend-Workshops zu Stimme, Präsenz und Selbstvertrauen, auch gegen Lampenfieber."),
 "corporate": ("Corporate voice and communication training for teams.", "Firmentrainings zu Stimme, Rhetorik und Kommunikation für Teams."),
 "about": ("About Prakash Paul: 20+ years in radio, presenting and voiceover.", "Über Prakash Paul: über 20 Jahre Radio, Moderation und Voiceover."),
 "blog": ("Daily articles on public speaking tips, stage fright and voice training.", "Täglich Artikel zu Rhetorik, Lampenfieber und Stimmtraining."),
 "contact": ("Book a free discovery call with Intonate.", "Kostenloses Erstgespräch mit Intonate buchen."),
}
def stub(lang, key):
    s = STUB[lang]
    name = label(key, lang)
    d = DESCS[key][0 if lang == "en" else 1]
    items = s["items"] if key in ("voice", "eps", "vo", "workshops", "corporate") else []
    return head(lang, key, f"{name} | Intonate", d) + f'''
<main id="main" class="stub">
  <div class="wrap">
    <h1>{name}</h1>
    <p class="lede" style="font-size:20px">{d}</p>
    <div class="box">
      <h2 style="font-size:28px">{s["h"]}</h2>
      {f'<p>{s["p"]}</p><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>' if items else ''}
      <p style="margin-top:20px"><a class="btn btn-primary" href="index.html#contact" data-track="stub_book_{key}">{T[lang]["book"]}</a></p>
      <p><a href="index.html">{s["back"]}</a></p>
    </div>
  </div>
</main>
''' + foot(lang)

ROOT = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Intonate: voice coach and executive speaking training</title>
<meta name="claude:search" content="Language chooser for the Intonate website, a voice and executive speaking coaching business. It sends visitors to the English or German home page.">
<meta name="description" content="Voice training and executive speaking coaching with Prakash Paul. Choose English or Deutsch.">
<link rel="canonical" href="{BASE}/">
<link rel="alternate" hreflang="en" href="{BASE}/en/">
<link rel="alternate" hreflang="de" href="{BASE}/de/">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=swap">
<link rel="stylesheet" href="assets/site.css">
<script>
  // Send visitors to their language. On Netlify the same happens server side (see netlify.toml).
  try {{
    var saved = localStorage.getItem('intonate-lang');
    var l = saved || ((navigator.language || 'en').toLowerCase().indexOf('de') === 0 ? 'de' : 'en');
    location.replace(l + '/index.html');
  }} catch (e) {{}}
</script>
</head>
<body>
<main class="stub"><div class="wrap" style="text-align:center">
  <h1 class="logo" style="justify-content:center;margin-bottom:24px">{MIC}<span>Intonate</span></h1>
  <p><a class="btn btn-primary" href="en/index.html" hreflang="en">English</a> &nbsp; <a class="btn btn-ghost" href="de/index.html" hreflang="de" lang="de">Deutsch</a></p>
</div></main>
</body>
</html>
'''

os.makedirs(f"{OUT}/en", exist_ok=True); os.makedirs(f"{OUT}/de", exist_ok=True)
open(f"{OUT}/index.html", "w").write(ROOT)
for lang in ("en", "de"):
    open(f"{OUT}/{lang}/index.html", "w").write(home(lang))
    for k, *_ in PAGES:
        open(f"{OUT}/{lang}/{slug(k, lang)}.html", "w").write(stub(lang, k))

# SEO and hosting files
urls = [canon("home", l) for l in ("en", "de")] + [canon(k, l) for k, *_ in PAGES for l in ("en", "de")]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for key in ["home"] + [p[0] for p in PAGES]:
    for l in ("en", "de"):
        sm.append(f'  <url><loc>{canon(key, l)}</loc><xhtml:link rel="alternate" hreflang="en" href="{canon(key, "en")}"/><xhtml:link rel="alternate" hreflang="de" href="{canon(key, "de")}"/></url>')
sm.append('</urlset>')
open(f"{OUT}/sitemap.xml", "w").write("\n".join(sm) + "\n")
open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
print("built", OUT)
