#!/usr/bin/env python3
"""PaperChain — apostille & attestation chain builder. Run: python3 build.py
Colour: hard deep navy #0D47A1 on pure white.
Facts checked 5 Dec 2026 against HCCH status table, MOFA Pakistan, HEC and IBCC
published material. Unverified fees (embassy fees) are never printed as figures.
Host (planned): paperchain.pages.dev"""
import json, os, datetime

BASE = "https://paperchain.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "11 Dec 2026"
CHECKED_LONG = "11 December 2026"
INDEXNOW_KEY = "19af1c65a39c09660ee6a418aecb09de"
ACCENT = "#0D47A1"
NAME = "PaperChain"

LOGO = ('<svg width="26" height="26" viewBox="0 0 64 64" aria-hidden="true">'
        '<rect x="27" y="9" width="24" height="35" rx="5" fill="#fff" opacity="0.45"/>'
        '<rect x="13" y="20" width="24" height="35" rx="5" fill="#fff"/>'
        '<path d="M30 20 L37 27 L30 27 Z" fill="#0D47A1"/>'
        '<rect x="18" y="33" width="14" height="3.4" rx="1.7" fill="#0D47A1"/>'
        '<rect x="18" y="41" width="9.5" height="3.4" rx="1.7" fill="#0D47A1"/></svg>')

FAVICON_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0D47A1"/>'
        '<rect x="27" y="9" width="24" height="35" rx="5" fill="#FFFFFF" opacity="0.45"/>'
        '<rect x="13" y="20" width="24" height="35" rx="5" fill="#FFFFFF"/>'
        '<path d="M30 20 L37 27 L30 27 Z" fill="#0D47A1"/>'
        '<rect x="18" y="33" width="14" height="3.4" rx="1.7" fill="#0D47A1"/>'
        '<rect x="18" y="41" width="9.5" height="3.4" rx="1.7" fill="#0D47A1"/></svg>')

NAV = [("/", "Chain Builder"), ("/pakistan-degree-chain/", "Pakistan degrees"),
       ("/hague-checker/", "Hague checker"), ("/attestation-cost-calculator/", "Cost calculator"),
       ("/pakistan-fees-and-times/", "Fees & times"), ("/about/", "About")]

SISTERS = [
    ("ScholarPath", "S", "#008000", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students, checked by a person, with deadlines and eligibility"),
    ("Descent Atlas", "D", "#008080", "https://citizenship-atlas.pages.dev", "Citizenship by descent: check if you qualify through a parent or grandparent"),
    ("Work-Abroad Finder", "W", "#283593", "https://work-abroad-finder.pages.dev", "Official work-abroad schemes matched to your passport and age"),
    ("Scholarship Deadline Wire", "W", "#00693C", "https://scholarship-deadline-wire.pages.dev", "Verified scholarship closing dates and final-week checklists"),
]

def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters">
  <p class="eyebrow">Keep going</p>
  <h2>Related sites.</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""

def esc(s):
    return s.replace("&", "&amp;")

def head(title, desc, path, extra="", noindex=False):
    robots = "noindex, follow" if noindex else "index, follow"
    canon = "" if noindex else f'<link rel="canonical" href="{BASE}{path}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-4XHN2KYMS9"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-4XHN2KYMS9');
</script>
{canon}
<meta property="og:site_name" content="{NAME}">
<meta property="og:locale" content="en">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="PaperChain — attestation chain builder">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/assets/og.png">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/assets/css/style.css?v=20261216b7">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;700;800&display=swap" rel="stylesheet">
{extra}</head>
"""

def header(current):
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in NAV)
    return f"""<body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="wrap header-in">
    <a class="logo" href="/"><span class="logo-mark">{LOGO}</span>{NAME}</a>
    <nav class="main-nav" aria-label="Main">{links}</nav>
  </div>
</header>
<main class="wrap" id="main" tabindex="-1">
"""


# ------------------------------------------------------------ fleet directory
# "All our websites" — the complete live fleet (FLEET_DIRECTORY_SPEC, 5 Dec 2026).
# Live since 5 Dec 2026: excluded from its own directory; all other 45 fleet sites listed.
DIRECTORY = [('Study & Scholarships',
  [('ScholarPath', 'https://web.scholarpath.workers.dev', 'Scholarships for Pakistani students'),
   ('Scholarship Deadline Wire',
    'https://scholarship-deadline-wire.pages.dev',
    'Verified scholarship deadlines, dated'),
   ('Meritwala', 'https://meritwala.pages.dev', 'MDCAT merit calculator'),
   ('GradeHisab', 'https://gradehisab.pages.dev', 'GPA & CGPA calculator'),
   ('Typing Test Hub', 'https://typingtesthub.pages.dev', 'Typing speed test & courses'),
   ('FundsProof', 'https://fundsproof.pages.dev', 'Proof-of-funds calculator for visas')]),
 ('Travel & Visas',
  [('ETA Atlas', 'https://eta-atlas.pages.dev', 'ETA, ESTA & ETIAS checker'),
   ('Arrival Atlas', 'https://arrival-atlas.pages.dev', 'Digital arrival forms guide'),
   ('Travel Rules Wire', 'https://travel-rules-wire.pages.dev', 'Travel rules, dated changes'),
   ('Descent Atlas', 'https://citizenship-atlas.pages.dev', 'Citizenship by descent checker'),
   ('Work-Abroad Finder', 'https://work-abroad-finder.pages.dev', 'Work abroad by passport & age'),
   ('UAE Fines Hub', 'https://uae-fines-hub.pages.dev', 'UAE fines & overstay costs'),
   ('Gulf Settlement Wire',
    'https://gulf-settlement-wire.pages.dev',
    'Gulf gratuity & settlement rights'),
   ('CanIPackIt', 'https://canipackit.pages.dev', 'Food & customs packing checker'),
   ('Family Rights Atlas',
    'https://family-rights-atlas.pages.dev',
    'Spouse & dependant rights abroad'),
   ('CertRoute', 'https://certroute.pages.dev', 'Vaccine certificate checker')]),
 ('Creator Tools',
  [('CreatorFlow', 'https://creatorsflow-ai.pages.dev', 'Free tools for YouTubers'),
   ('SubtitleFlow', 'https://subtitleflow-ai.pages.dev', 'Subtitle tools & converters'),
   ('Creator Money Wire', 'https://creator-money-wire.pages.dev', 'YouTube pay & policy news'),
   ('YT Earnings', 'https://yt-earnings.pages.dev', 'YouTube money calculator'),
   ('PriceMyDeal', 'https://pricemydeal.pages.dev', 'Brand-deal price calculator'),
   ('CutMint', 'https://cutmint.pages.dev', 'Auto video editor in your browser'),
   ('SoundMint', 'https://soundmint-b7t.pages.dev', 'Beat maker & voice studio'),
   ('ToonMint', 'https://toonmint.pages.dev', 'Cartoon & animation maker'),
   ('PhotoMint', 'https://photomint.pages.dev', 'Photo editor & ID photos'),
   ('GuestMint', 'https://guestmint.pages.dev', 'Record podcast guests remotely'),
   ('ClipMint', 'https://clipmint-580.pages.dev', 'Shorts clipping & captions service')]),
 ('Money & Pakistan Tools',
  [('PakCalc', 'https://pakcalc.pages.dev', 'Pakistan income tax calculator'),
   ('BijliHisab', 'https://bijlihisab.pages.dev', 'Electricity bill calculator'),
   ('PhoneHisab', 'https://phonehisab.pages.dev', 'Mobile PTA tax calculator')]),
 ('Everyday Tools',
  [('Data File Workbench', 'https://datafileworkbench.pages.dev', 'Convert & clean data files'),
   ('PDF Tools Hub', 'https://pdftoolshub.pages.dev', 'PDF tools in your browser'),
   ('Image Tools Hub', 'https://imagetoolshub-38j.pages.dev', 'Image tools in your browser'),
   ('Text Tools Hub', 'https://texttoolshub.pages.dev', 'Word counter & text tools'),
   ('DraftMint', 'https://draftmint.pages.dev', 'Writing tools & word finder'),
   ('Datemint', 'https://datemint.pages.dev', 'Age & date calculators'),
   ('Qraftly', 'https://qraftly.pages.dev', 'QR code maker'),
   ('PehchanPhoto', 'https://pehchanphoto.pages.dev', 'ID photo maker')]),
 ('Fun & Entertainment',
  [('Playpocket', 'https://playpocket.pages.dev', '200 free browser games'),
   ('Dreamland', 'https://dreamlandhd.pages.dev', 'Free legal movies & anime'),
   ('Dreamland Audio', 'https://dreamland-audio.pages.dev', 'Free audiobooks read aloud'),
   ('AniMint', 'https://animint.pages.dev', 'Anime charts, seasons & manga'),
   ('Anime Watch-Order Wire',
    'https://anime-watch-order-wire.pages.dev',
    'Anime watch orders & filler skips'),
   ('Whirlpop', 'https://whirlpop.pages.dev', 'Spin wheel & name picker'),
   ('PartyMint', 'https://partymint.pages.dev', 'Multiplayer party games on phones')]),
 ('Hub', [('WebMint', 'https://webmintpk.pages.dev', 'All our sites in one hub')])]


def directory():
    def esc(s):
        return s.replace("&", "&amp;")
    groups = ""
    for gname, entries in DIRECTORY:
        links = "".join(
            f'<li><a href="{u}"><strong>{esc(n)}</strong> — {esc(l)}</a></li>'
            for n, u, l in entries)
        groups += f'<div class="fleet-group"><h3>{esc(gname)}</h3><ul>{links}</ul></div>'
    return ('<section class="fleet-dir" id="all-our-websites">\n'
            '  <p class="eyebrow">The WebMint fleet</p>\n'
            '  <h2>All our websites.</h2>\n'
            '  <p class="small">Every free tool and guide in the WebMint fleet — one family, no sign-ups.</p>\n'
            f'  <div class="fleet-grid">{groups}</div>\n'
            '</section>\n')
def footer():
    return f"""{sisters()}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p><strong>{NAME}</strong> — the attestation chain builder. Pick your document and your two countries; get your ordered steps, step by step. An independent information tool, not a government website and not an attestation service — we never handle your documents.</p>
    <p class="foot-links"><a href="/">Chain Builder</a> · <a href="/hague-checker/">Hague checker</a> · <a href="/hague-change-log/">Hague change log</a> · <a href="/uae-digital-attestation/">UAE digital attestation</a> · <a href="/pakistan-fees-and-times/">Fees &amp; times</a> · <a href="/rejection-reasons/">Rejection reasons</a> · <a href="/apostille-vs-attestation/">Apostille vs attestation</a> · <a href="/hec-attestation-online/">HEC attestation online</a> · <a href="/mofa-apostille-online/">MOFA apostille online</a> · <a href="/attestation-cost-calculator/">Cost calculator</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a> · <a href="https://araplhn.org/4/401f1bb105238dc8ea97f7902fb964db" target="_blank" rel="sponsored noopener">Sponsored</a></p>
    <p class="foot-note">Information, not legal advice. Facts checked on {CHECKED_LONG} against the HCCH status table and the official pages of MOFA, HEC and IBCC. Fees and rules change — the official portal named on each page is the final word.</p>
  </div>
</footer>
<script src="/assets/js/ads.js?v=20261216b7" defer></script>
</body>
</html>
"""

AD_TOP = '<div class="ad-slot leader-slot" data-slot="page-top"></div>\n'
AD_BOT = '<div class="ad-slot" data-slot="page-bottom"></div>\n'

def schema_webapp(path, desc):
    data = {"@context": "https://schema.org", "@type": "WebApplication",
            "name": NAME, "url": BASE + path, "description": desc,
            "applicationCategory": "UtilitiesApplication",
            "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def schema_page(title, desc, path):
    data = {"@context": "https://schema.org", "@type": "WebPage", "name": title,
            "description": desc, "url": BASE + path,
            "isPartOf": {"@type": "WebSite", "name": NAME, "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

# ---------------------------------------------------------------- body helpers
def h2(t): return f"<h2>{t}</h2>"
def p(t): return f"<p>{t}</p>"
def ul(items): return '<ul class="notes">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
def note(t): return f'<div class="note-box"><p>{t}</p></div>'
def warn(t): return f'<div class="warn-box"><p>{t}</p></div>'
def table(head_cells, rows):
    th = "".join(f"<th>{c}</th>" for c in head_cells)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-scroll"><table class="data"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'

def schema_faq(faqs):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'


def faq_block(faqs, heading="Questions, answered."):
    return h2(heading) + "".join(
        f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in faqs)

def schema_howto(name, steps):
    data = {"@context": "https://schema.org", "@type": "HowTo", "name": name,
            "step": [{"@type": "HowToStep", "position": i + 1, "name": n, "text": t}
                     for i, (n, t) in enumerate(steps)]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def builder_embed(doc, frm, to, heading="Build this chain live."):
    opts = "".join(f'<option value="{i}">{i} document{"s" if i > 1 else ""}</option>' for i in range(1, 11))
    return f"""<section class="tool" id="builder" aria-label="Chain builder">
<p class="eyebrow">The builder, preset for this page</p>
<h2>{heading}</h2>
<div class="tool-grid">
  <div class="field"><label for="pc-doc">My document</label><select id="pc-doc"></select></div>
  <div class="field"><label for="pc-from">Issued in</label><select id="pc-from"></select></div>
  <div class="field"><label for="pc-to">I will use it in</label><select id="pc-to"></select></div>
  <div class="field"><label for="pc-count">Number of documents</label><select id="pc-count">{opts}</select></div>
</div>
<div class="result" id="pc-result" aria-live="polite"></div>
<div class="recent no-print" id="pc-recent"></div>
</section>
<script>window.PC_PRESET = {{"doc": "{doc}", "from": "{frm}", "to": "{to}"}};</script>
<script src="/assets/js/tool.js" defer></script>
"""

def schema_breadcrumb(title, path):
    label = title.split(" \u2014 ")[0].split(" | ")[0]
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": NAME, "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": label, "item": BASE + path}]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def page(path, title, desc, body, schema="page", tool=False, extra_schema=""):
    extra = schema_webapp(path, desc) if schema == "app" else schema_page(title, desc, path)
    extra += extra_schema
    if path != "/":
        extra += schema_breadcrumb(title, path)
    html = head(title, desc, path, extra) + header(path) + body + '<div class="ad-slot" data-slot="native"></div>\n' + AD_BOT + AD_TOP + (directory() if path == "/" else "") + footer()
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f: f.write(html)
    return path

PAGES = []
def reg(path, title, desc, body, schema="page", extra_schema=""):
    PAGES.append((path, title, desc))
    return page(path, title, desc, body, schema, extra_schema=extra_schema)

# ---------------------------------------------------------------- home / builder
TOOL_HTML = """
<section class="hero-band band">
<div class="band-in">
<p class="eyebrow eyebrow-on-deep">Attestation, step by step</p>
<h1>Your document. Your two countries. Your <span class="h1-accent">chain, step by step.</span></h1>
<p class="lede">Attestation is the step nobody explains properly: which office first, what it costs, and where people get rejected. Pick your document, the country that issued it, and the country where you will use it — PaperChain builds your ordered chain.</p>
<p class="free-line"><strong>Free, no sign-up</strong> — the builder works the moment this page loads. One honest limit: PaperChain gives you the route; it never handles your documents, and the official portal named on each step is the final word.</p>
<section class="tool" id="builder" aria-label="Chain builder">
<p class="eyebrow">The builder</p>
<h2>Build my chain.</h2>
<p class="tool-demo"><button type="button" class="btn btn-ghost" id="pc-example"><svg width="11" height="11" viewBox="0 0 12 12" aria-hidden="true" style="vertical-align:-1px;margin-right:2px"><path d="M3 1.8 10 6 3 10.2Z" fill="currentColor"/></svg> See an example: a Pakistan degree going to the UAE</button> <span class="small">Fills the builder and shows the full chain in seconds — then change any field to make it yours.</span></p>
<p class="preset-label"><strong>Popular chains — one tap:</strong></p>
<div class="preset-chips">
<button type="button" class="chip" data-preset-doc="degree" data-preset-from="pakistan" data-preset-to="uae">Degree · Pakistan → UAE</button>
<button type="button" class="chip" data-preset-doc="degree" data-preset-from="pakistan" data-preset-to="saudi-arabia">Degree · Pakistan → Saudi Arabia</button>
<button type="button" class="chip" data-preset-doc="marriage" data-preset-from="pakistan" data-preset-to="uae">Marriage certificate · Pakistan → UAE</button>
<button type="button" class="chip" data-preset-doc="school" data-preset-from="pakistan" data-preset-to="qatar">Matric / inter · Pakistan → Qatar</button>
<button type="button" class="chip" data-preset-doc="degree" data-preset-from="pakistan" data-preset-to="germany">Degree · Pakistan → Germany (the exception)</button>
<button type="button" class="chip" data-preset-doc="birth" data-preset-from="pakistan" data-preset-to="united-kingdom">Birth certificate · Pakistan → UK</button>
</div>
<div class="tool-grid">
  <div class="field"><label for="pc-doc">My document</label><select id="pc-doc"></select></div>
  <div class="field"><label for="pc-from">Issued in</label><select id="pc-from"></select></div>
  <div class="field"><label for="pc-to">I will use it in</label><select id="pc-to"></select></div>
  <div class="field"><label for="pc-count">Number of documents</label><select id="pc-count"><option value="1">1 document</option><option value="2">2 documents</option><option value="3">3 documents</option><option value="4">4 documents</option><option value="5">5 documents</option><option value="6">6 documents</option><option value="7">7 documents</option><option value="8">8 documents</option><option value="9">9 documents</option><option value="10">10 documents</option></select></div>
</div>
<div class="result" id="pc-result" aria-live="polite"></div>
<div class="recent no-print" id="pc-recent"></div>
</section>
<div class="proof-row" aria-label="What the builder covers">
<div class="stat"><strong>9</strong><span>document types</span></div>
<div class="stat"><strong>16</strong><span>issuing countries</span></div>
<div class="stat"><strong>28</strong><span>destination countries</span></div>
<div class="stat"><strong>18</strong><span>free pages of chains &amp; guides</span></div>
</div>
</div>
</section>
<div class="product-panel no-print" aria-label="An example chain built by PaperChain">
<div class="panel-head"><span class="panel-title">A real chain, in order.</span><span class="small">Degree · issued in Pakistan · used in the United Arab Emirates</span></div>
<div class="route-banner route-embassy">Full embassy chain — the United Arab Emirates is not a Hague Apostille country, so the apostille does not work there.</div>
<ol class="chain">
<li><strong>Your university verifies your record</strong><span>HEC sends your attestation application to the university that issued the degree. Nothing moves until the university confirms your record — a slow university is the most common delay.</span></li>
<li><strong>HEC e-attestation</strong><span>Apply on HEC's e-services portal. Fee: Rs 3,000 per document — a degree and its transcript are two documents. HEC now issues a digital e-attestation; there are no originals to post.</span></li>
<li><strong>MOFA general attestation</strong><span>MOFA attests the document itself (this is ordinary attestation, not the apostille). MOFA charges no fee for ordinary attestation itself; since 12 October 2026 the Digital Attestation System issues e-Certificates for most cases.</span></li>
<li><strong>UAE digital attestation — embassy + UAE MoFA in one application</strong><span>Apply on the UAE MoFA website with a UAE Pass login; a MoFA-approved provider collects your original documents, and the digitally attested document — certified by both the UAE Embassy in Islamabad and the UAE Ministry of Foreign Affairs — comes back by email.</span></li>
</ol>
<p class="panel-note"><strong>Published fees in this chain: Rs 3,000</strong> (HEC e-attestation). University verification and UAE digital attestation publish no fee figure. This is the builder's own output for this pair — press the example button above and it builds it live.</p>
</div>
<script src="/assets/js/tool.js" defer></script>
"""

HOME_FAQS = [
    ("Does the UAE accept an apostille?",
     "No. The United Arab Emirates is not a party to the Hague Apostille Convention, so a Pakistani document for the UAE runs the full chain: the issuing authority (HEC, IBCC or NADRA, as applicable), MOFA Pakistan general attestation, then UAE attestation. For Pakistani documents that last stage is now the UAE MoFA digital attestation service, which covers the UAE Embassy in Islamabad and the UAE Ministry of Foreign Affairs in one application."),
    ("How much does HEC attestation cost?",
     "Rs 3,000 per document, published by HEC. A degree and its transcript are two documents, so the pair costs Rs 6,000. HEC states that a fee paid for a wrongly selected document is not refunded, adjusted or transferred."),
    ("What does a MOFA apostille cost in Pakistan?",
     "Per MOFA's published schedule (in force since 8 July 2024): Rs 3,000 per document for personal and educational documents, Rs 4,500 for legal documents such as powers of attorney, and Rs 12,000 for commercial documents."),
    ("Is Bangladesh a Hague Apostille country now?",
     "Yes. The Convention entered into force for Bangladesh on 30 March 2025, per the HCCH status table — so documents between Bangladesh and other Hague parties now take the apostille instead of the old embassy chain. Older guides that list Bangladesh as non-Hague are out of date."),
    ("When did Pakistan join the Hague Apostille Convention?",
     "The Convention entered into force for Pakistan on 9 March 2023. Since then, a MOFA apostille has replaced embassy legalisation for Pakistani documents used in other Hague countries."),
    ("Do I still have to visit the UAE Embassy in Islamabad in person?",
     "For Pakistani documents, no. The UAE Embassy in Islamabad works through the UAE MoFA digital attestation service: you apply online with a UAE Pass login, a MoFA-approved courier collects your original documents, and the digitally attested document — certified by both the Embassy and the UAE Ministry of Foreign Affairs — comes back by email, with the originals returned by courier."),
]

HOME_FAQ_HTML = ('<section class="band band-tint"><div class="band-in band-section no-print">'
    '<p class="eyebrow">Questions</p>' + h2("Chain questions, answered.") + "".join(
    f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in HOME_FAQS) + "</div></section>")

HOME_CARDS = """
<section class="band-section">
<p class="eyebrow">Popular chains</p>
<h2>The chains people build most.</h2>
<div class="cards">
<a class="card" href="/apostille-vs-attestation/"><span class="card-title">Apostille vs attestation</span><span class="card-ex">Which one do you actually need? The one-question test, side by side, with the pair checker built in.</span><span class="card-go">Settle it →</span></a>
<a class="card" href="/attestation-cost-calculator/"><span class="card-title">Attestation cost calculator</span><span class="card-ex">Add up HEC, IBCC and MOFA apostille fees for your whole file — published fees only, embassy fees named, never guessed.</span><span class="card-go">Add it up →</span></a>
<a class="card" href="/hec-attestation-online/"><span class="card-title">HEC attestation online</span><span class="card-ex">How to apply on the HEC e-services portal, in the order it actually happens, with the Rs 3,000 fee explained.</span><span class="card-go">Apply right →</span></a>
<a class="card" href="/mofa-apostille-online/"><span class="card-title">MOFA apostille online</span><span class="card-ex">Registration is compulsory and the certificate is now digital. The portal steps and the three fee bands.</span><span class="card-go">Apply right →</span></a>
<a class="card" href="/pakistan-degree-chain/"><span class="card-title">Pakistan degree chain</span><span class="card-ex">University → HEC → MOFA → embassy, in the right order, with the fees HEC and MOFA actually publish.</span><span class="card-go">Read the chain →</span></a>
<a class="card" href="/pakistan-personal-documents/"><span class="card-title">Pakistan personal documents</span><span class="card-ex">Birth, marriage and police certificates — which version counts, and why the old manual certificates get rejected.</span><span class="card-go">Read the chain →</span></a>
<a class="card" href="/ibcc-chain/"><span class="card-title">IBCC chain for matric &amp; inter</span><span class="card-ex">School certificates do not go to HEC. Board verification first, then IBCC — the full sequence.</span><span class="card-go">Read the chain →</span></a>
<a class="card" href="/uae-qatar-kuwait-chains/"><span class="card-title">UAE, Qatar &amp; Kuwait chains</span><span class="card-ex">The three big Gulf destinations are not Hague countries. The embassy chain, step by step.</span><span class="card-go">Read the chains →</span></a>
<a class="card" href="/saudi-arabia-apostille-route/"><span class="card-title">Saudi, Oman &amp; Bahrain: apostille</span><span class="card-ex">These three Gulf states now take the apostille. What changed, and what it saves you.</span><span class="card-go">Read the route →</span></a>
<a class="card" href="/rejection-reasons/"><span class="card-title">Rejected because…</span><span class="card-ex">The eight mistakes that stall chains: name mismatches, wrong document versions, expired police certificates and more.</span><span class="card-go">Avoid them →</span></a>
<a class="card" href="/uae-digital-attestation/"><span class="card-title">UAE digital attestation</span><span class="card-ex">The UAE Embassy in Islamabad no longer works over the counter: one online application, courier pickup of your originals, both UAE stamps by email.</span><span class="card-go">See how it works →</span></a>
<a class="card" href="/hague-change-log/"><span class="card-title">Hague change log</span><span class="card-ex">Who joined the Apostille Convention and when — China, Canada, Bangladesh, Viet Nam and the rest, with the dates that rewrote old routes.</span><span class="card-go">Read the log →</span></a>
</div>
</section>
"""

CLOSING_BAND = """
<section class="closing-band band">
<div class="band-in">
<p class="eyebrow eyebrow-on-deep">PaperChain</p>
<h2>Your document. Your two countries. Your chain, step by step.</h2>
<p>Pick your document, the country that issued it and the country where you will use it — the builder at the top of this page turns them into your ordered steps, with the published fees.</p>
<a class="btn-on-deep" href="#builder">Build your chain</a>
<p class="fine-line">One honest limit: PaperChain gives you the route; it never handles your documents, and the official portal named on each step is the final word.</p>
</div>
</section>
"""

HOME_BODY = TOOL_HTML + HOME_CARDS + HOME_FAQ_HTML + '<section class="band-section no-print">' + '<p class="eyebrow">Why PaperChain</p>' + h2("Why this exists.") + p(
    "Every scholarship winner and every Gulf worker passes through the same wall: a foreign office will not accept your document until a chain of offices back home has stamped it, in the right order. The official information exists — the Hague Conference (HCCH) publishes the country table, and each ministry publishes its own step — but nobody assembles <em>your</em> document and <em>your</em> two countries into one ordered list. That assembly is all PaperChain does, and it is free.") + p(
    "Two routes exist. If both of your countries are in the Hague Apostille Convention, one <strong>apostille</strong> certificate replaces the whole chain of embassy stamps. If either country is outside it, you run the <strong>full embassy chain</strong>: issuer, education authority where relevant, foreign ministry, then the destination's embassy. The builder above knows which route your pair takes — and if you only want the route verdict, use the <a href=\"/hague-checker/\">Hague checker</a>.") + note(
    "<strong>Pakistan changed this year:</strong> MOFA made online registration compulsory for apostilles on 27 July 2026, and on 12 October 2026 its Digital Attestation System began issuing e-Certificates for most attestation and apostille cases. Pages here carry those dates; if a blog or an agent gives you the old walk-in-only routine, it is out of date.") + "</section>" + CLOSING_BAND

# ---------------------------------------------------------------- content pages
def build():
    reg("/", "Apostille & Attestation Chain Builder — Free | PaperChain",
        "Pick your document, its issuing country and where you'll use it — PaperChain builds your attestation chain, step by step, with published fees.",
        HOME_BODY, "app", extra_schema=schema_faq(HOME_FAQS))

    body = ('<section class="hero"><p class="kicker">Pakistan · degrees</p>'
      "<h1>The Pakistan degree chain: university → HEC → MOFA → embassy</h1>"
      '<p class="lede">A Pakistani degree used abroad passes through up to four stamps. The order is fixed, and doing them out of order is the most expensive mistake in the whole process.</p></section>'
      + h2("Step 1 — your university verifies you")
      + p("HEC does not take your word for your degree. When you apply for attestation, HEC sends your record to the university that issued it, and the file waits until the university confirms it. This is the stage whose speed you do not control — allow for it in your timing, and make sure the name and details on your degree match your CNIC exactly before you start, because a mismatch stops the verification cold.")
      + h2("Step 2 — HEC e-attestation")
      + p("HEC attestation is now fully online through its e-services portal, and the result is a digital e-attestation. The published fee is <strong>Rs 3,000 per document</strong> — and a degree and its transcript are <em>two</em> documents, so a bachelor's degree with transcript costs Rs 6,000, and bachelor's plus master's with both transcripts costs Rs 12,000. HEC states that a fee paid against a wrongly selected document is not refunded or transferred, so check your document list once more before you pay through the 1-Link bill the portal generates.")
      + h2("Step 3 — MOFA: apostille or general attestation")
      + p("Which MOFA step you need depends entirely on the destination. If it is a Hague Apostille country — Saudi Arabia, the UK, Italy and most of Europe, for example — you take the <strong>apostille</strong> (two exceptions matter: Germany and the Netherlands objected to Pakistan's accession, so Pakistani documents for them take the embassy route below, not an apostille): register on MOFA's apostille portal first (online registration has been compulsory since 27 July 2026), submit, pay <strong>Rs 3,000 per document</strong> for personal and educational documents, and complete the process. Since 12 October 2026, MOFA's Digital Attestation System issues an e-Certificate for most cases, so most applicants no longer queue at a MOFA office. If the destination is <strong>not</strong> a Hague country — the UAE, Qatar and Kuwait — you take <strong>general attestation</strong> instead, and MOFA charges no fee for the attestation itself.")
      + h2("Step 4 — the embassy (non-Hague destinations only)")
      + p("For Qatar or Kuwait, the destination's embassy in Pakistan adds its attestation after MOFA's. Embassy fees change often and differ by document, so read the embassy's own current fee list — never an agent's figure. For the UAE there is no separate far-end stamp for Pakistani documents: the UAE digital attestation application covers the UAE Embassy in Islamabad and the UAE Ministry of Foreign Affairs together in the one application, so both attestations arrive with that single digital route.")
      + warn("<strong>Order matters:</strong> an embassy will not attest a degree that has not passed HEC and MOFA first, and MOFA will not attest a degree HEC has not attested. There is no legitimate shortcut and no agent can change the order — anyone selling one is selling you a second trip.")
      + h2("How long to allow")
      + p("HEC publishes no fixed time for its stage; applicants report roughly 10 to 15 working days (an applicant-reported estimate, not an official figure), most of it your university's verification. Add the MOFA stage and, for Gulf destinations, embassy appointment time. The working rule: <strong>start the chain four to six weeks before</strong> the first deadline that will ask for the documents."))
    faqs = [
      ("How much does degree attestation cost in Pakistan in total?",
       "The published Pakistan-side fees are HEC e-attestation at Rs 3,000 per document plus, for a Hague destination, the MOFA apostille at Rs 3,000 per document — so a degree and transcript for Saudi Arabia or the UK cost Rs 12,000 in published fees. For the UAE, Qatar or Kuwait, MOFA general attestation carries no MOFA fee and the embassy fee varies, so no honest fixed total exists; the cost calculator on this site adds up the published part for your file."),
      ("Does a degree for Germany need an apostille or embassy attestation?",
       "Embassy attestation. Germany objected to Pakistan's accession to the Hague Apostille Convention, so the Convention does not operate between Pakistan and Germany and a Pakistani apostille has no effect there. After HEC and MOFA general attestation, the German embassy runs its own verification procedure."),
      ("How long does HEC attestation take?",
       "HEC publishes no fixed time. Applicants report roughly 10 to 15 working days for the full cycle, most of it waiting for your university to verify your record. Start the whole chain four to six weeks before the first deadline that needs the documents."),
    ]
    body = body + faq_block(faqs)
    reg("/pakistan-degree-chain/", "Pakistan Degree Attestation: HEC → MOFA → Embassy Steps",
        "The Pakistan degree chain in order: university verification, HEC e-attestation (Rs 3,000), MOFA apostille or general attestation, then the embassy step.",
        body, extra_schema=schema_faq(faqs))

    body = ('<section class="hero"><p class="kicker">Pakistan · personal documents</p>'
      "<h1>Birth, marriage and police certificates: the Pakistan chains</h1>"
      '<p class="lede">Personal documents skip HEC and IBCC entirely — but they have their own traps, and the biggest is holding the wrong version of the document.</p></section>'
      + h2("Birth certificate")
      + p("The document MOFA attests is the <strong>computerised birth certificate</strong> built on the Union Council / NADRA record. The old manual certificate is one of the most common rejection reasons in the whole attestation system: if that is what you hold, get the computerised version issued first, then run the chain — MOFA apostille for Hague destinations, or MOFA general attestation plus embassy attestation for the UAE, Qatar and Kuwait. The MOFA apostille fee for a personal document is <strong>Rs 3,000</strong>.")
      + h2("Marriage certificate")
      + p("A Nikah Nama on its own is usually not the document a foreign authority wants. The chain starts with the <strong>computerised Marriage Registration Certificate</strong> from the Union Council, issued on the NADRA record. From there the route is the same fork: apostille for Hague destinations, general attestation plus the embassy for non-Hague ones. If a destination asks for the Nikah Nama as well, it will want an English translation alongside it — MOFA attests documents in Urdu or English, and a translation must keep the English on the same page.")
      + h2("Police character certificate")
      + p("Issued by your district police — many districts now run it through the provincial police online portal or a Khidmat centre. Two things decide how you handle it. First, it normally carries a <strong>short validity, often around six months</strong>: a certificate you obtained a year ago may already be useless, so place this document <em>late</em> in your chain, after the slow steps are moving. Second, some destinations want it apostilled or embassy-attested like any other document — the builder on the home page shows your pair's route.")
      + h2("Family Registration Certificate (FRC)")
      + p("Visa and sponsorship files often ask for proof of family composition, and in Pakistan that document is NADRA's <strong>Family Registration Certificate</strong>. NADRA issues it from its own database record — by birth (parents and siblings), by marriage (spouse and children), by adoption, or as a combined certificate — through the Pak ID app or a NADRA centre. Two consequences follow. First, the FRC can only show what the NADRA record holds: a spouse or child who was never registered cannot appear on it, and the fix is a record correction at NADRA, not anything an attestation office can do. Second, once issued, the FRC is attested like the other personal documents on this page — MOFA apostille for Hague destinations (Rs 3,000), or MOFA general attestation plus the destination's embassy for the UAE, Qatar and Kuwait. The <a href=\"/\">chain builder</a> now includes the FRC as a document type.")
      + h2("Marriage certificate for a UAE family or spouse visa")
      + p("This is the single most common personal-document chain: a spouse or family residence file in the UAE needs the marriage proved with an attested certificate. The document is the computerised <strong>Marriage Registration Certificate</strong> (the Nikah Nama alone is usually not what the UAE authority acts on), and because the UAE is not a Hague country the route is MOFA Pakistan general attestation, then the UAE digital attestation application that covers the UAE Embassy in Islamabad and the UAE Ministry of Foreign Affairs together — see the <a href=\"/uae-digital-attestation/\">UAE digital attestation walkthrough</a>. Two practical points decide whether it sails through: the wife's CNIC should show the husband's name (or carry the Family Registration Certificate alongside), and the certificate must not be laminated, because laminated documents cannot be attested. If the receiving authority wants Arabic, that is a certified translation added to the attested certificate, not a substitute for attestation. Preset the <a href=\"/?doc=marriage&from=pakistan&to=uae\">chain builder to marriage certificate, Pakistan to UAE</a> to see the exact steps and published fees.")
      + note("<strong>Names, again:</strong> for all three documents, the name spelling must match your CNIC and passport character for character. A father's-name or spelling difference between the certificate and the CNIC is fixed at the issuing office, not at MOFA — attestation will not paper over it."))
    faqs = [
      ("Can MOFA attest my manual birth certificate?",
       "The document MOFA attests is the computerised birth certificate built on the Union Council / NADRA record. If you hold only the old manual certificate, get the computerised version issued first — submitting the manual one is one of the most common rejection reasons in the system."),
      ("How long is a police character certificate valid?",
       "It normally carries a short validity, often around six months. Obtain it late in your chain, after the slow steps are moving, so it does not expire before the rest of the file is ready."),
      ("What does a MOFA apostille cost for a birth or marriage certificate?",
       "Rs 3,000 per document — personal documents sit in MOFA's lowest apostille band, in force since 8 July 2024. That applies only to Hague destinations; for the UAE, Qatar and Kuwait the route is general attestation plus the embassy, and no apostille is involved."),
    ]
    body = body + faq_block(faqs)
    reg("/pakistan-personal-documents/", "Birth, Marriage & Police Certificate Attestation — Pakistan",
        "Attest Pakistani birth, marriage and police certificates: the computerised NADRA versions MOFA accepts, the Rs 3,000 apostille fee, and the Gulf embassy route.",
        body, extra_schema=schema_faq(faqs))

    body = ('<section class="hero"><p class="kicker">Pakistan · school certificates</p>'
      "<h1>The IBCC chain: matric and intermediate certificates</h1>"
      '<p class="lede">The single most common routing error in Pakistani attestation: sending a matric or inter certificate to HEC. HEC never attests them — they belong to IBCC.</p></section>'
      + h2("Who attests what")
      + p("Pakistan splits educational attestation by level. <strong>HEC</strong> attests university qualifications — degrees, transcripts and related documents for 14 years of education and above. <strong>IBCC</strong> (the Inter Board Coordination Commission) attests SSC (matric) and HSSC (intermediate) certificates. If a scholarship, employer or embassy asks for your 'full record attested', you are dealing with both bodies, on two portals, in parallel.")
      + h2("The chain, in order")
      + ul([
        "<strong>Board verification.</strong> IBCC first sends your certificate to the board that issued it (BISE Lahore, Karachi, Rawalpindi and so on) and waits for the board to confirm it. This is the slow stage and the one you cannot hurry.",
        "<strong>IBCC attestation.</strong> Apply through the IBCC attestation portal and pay the published fee of <strong>Rs 1,200 per original certificate</strong>. Matric and inter are two certificates — budget for both.",
        "<strong>MOFA.</strong> With IBCC's attestation in place, the certificate follows the same fork as every Pakistani document: apostille for Hague destinations, general attestation plus embassy attestation for the UAE, Qatar and Kuwait.",
      ])
      + h2("Foreign school qualifications")
      + p("If your schooling was O/A Level or another foreign system, the document is not attested directly: you first need an <strong>IBCC equivalence</strong> for the foreign qualification, and MOFA requires that equivalence (or HEC equivalence for higher qualifications) before it will attest foreign education documents. Build that extra stage into your timing.")
      + h2("How to apply for IBCC attestation online")
      + p("The application runs on IBCC's attestation portal, <strong>attest.ibcc.edu.pk</strong>, and the order matters: board verification comes before the IBCC application, not after it.")
      + ul([
        "<strong>1. Get board verification first.</strong> Apply to the board that issued the certificate for verification for IBCC. For boards connected to IBCC's portal, that verification must already show online before you submit — IBCC will not attest an unverified certificate.",
        "<strong>2. Register on the portal.</strong> Create your account at attest.ibcc.edu.pk, verify your email, and enter your personal and education details exactly as they appear on the certificates and your CNIC.",
        "<strong>3. Add each certificate and choose how to submit.</strong> Matric and inter are separate documents, and a marks sheet is another. Choose an appointment, courier or the express service where offered.",
        "<strong>4. Pay the fee.</strong> Payment runs through 1Bill (banking app, Easypaisa or JazzCash) or a UBL challan. Keep the receipt — it goes in with the documents.",
        "<strong>5. Submit the documents.</strong> The printed form, the originals plus one copy each, the board verification printout, the paid receipt, and copies of your and your father's CNIC. For an inter certificate, IBCC also asks for a copy of your matric certificate. Remove any lamination before you submit.",
      ])
      + h2("IBCC fees, beyond the headline figure")
      + p("The standard fee is <strong>Rs 1,200 per original certificate</strong> or marks sheet. IBCC's published fee table (as reported from IBCC's own pages in November 2026 — confirm the figure the portal calculates before you pay) also lists Rs 600 per attested photocopy and an express service at Rs 3,000 per original document returned within the hour. Appointment cases are normally returned the same day; courier cases take longer. The board's own verification charge is separate from every figure here.")
      + warn("<strong>Do not laminate, do not 'fix' spellings yourself.</strong> A certificate whose name differs from your CNIC must be corrected through the board that issued it. IBCC attests the record the board holds — if the board's record is wrong, the correction happens there first."))
    faqs = [
      ("How much is IBCC attestation for matric and inter together?",
       "Rs 2,400 in standard IBCC fees — Rs 1,200 per original certificate, and matric and inter are two certificates. Marks sheets, attested photocopies (Rs 600 each in IBCC's published table) and your board's verification charge come on top."),
      ("Can I apply for IBCC attestation before board verification?",
       "No. IBCC attests only a certificate the issuing board has verified, and for connected boards the verification must already show on the IBCC portal before you submit. Apply to your board first."),
      ("Does HEC attest matric or intermediate certificates?",
       "Never. HEC attests university qualifications; SSC (matric) and HSSC (intermediate) certificates belong to IBCC. Sending a school certificate to HEC is the most common routing error in Pakistani attestation."),
    ]
    body = body + faq_block(faqs)
    reg("/ibcc-chain/", "IBCC Attestation Online: Matric & Inter Certificates, Fee",
        "The IBCC chain: board verification first, then IBCC attestation at Rs 1,200 per certificate, then MOFA. Why school certificates never go to HEC.",
        body, extra_schema=schema_faq(faqs) + schema_howto("How to apply for IBCC attestation online", [
          ("Get board verification", "Apply to the board that issued the certificate; the verification must show on IBCC's portal before you submit."),
          ("Register on the IBCC portal", "Create an account at attest.ibcc.edu.pk and enter your details exactly as on your certificates and CNIC."),
          ("Add certificates and choose submission", "Add matric, inter and any marks sheets as separate documents; choose appointment, courier or express."),
          ("Pay the fee", "Pay Rs 1,200 per original certificate through 1Bill or a UBL challan and keep the receipt."),
          ("Submit the documents", "Printed form, originals plus one copy each, board verification printout, receipt, and CNIC copies; remove lamination first.")]))

    body = ('<section class="hero"><p class="kicker">The pair checker</p>'
      "<h1>Hague or not? The route between any two countries</h1>"
      '<p class="lede">One question decides your whole process: are both of your countries in the Hague Apostille Convention? If yes, a single apostille replaces the embassy chain. If either is out, the chain applies.</p></section>'
      '<section class="tool" aria-label="Pair checker"><h2>Check a pair</h2>'
      '<div class="tool-grid"><div class="field"><label for="pp-from">Document issued in</label><select id="pp-from"></select></div>'
      '<div class="field"><label for="pp-to">Used in</label><select id="pp-to"></select></div></div>'
      '<div class="result" id="pp-result" aria-live="polite"></div></section>'
      '<script src="/assets/js/tool.js" defer></script>'
      + h2("The three non-Hague destinations that matter most")
      + p("The <strong>UAE, Qatar and Kuwait</strong> are not Hague parties. Documents for them always run the full chain — education authority where relevant, foreign ministry, then the embassy — however modern the rest of the system becomes. Saudi Arabia is the opposite story: it joined the Convention (in force 7 December 2022), so Saudi-bound documents from Hague countries now take the apostille, and Oman and Bahrain are Hague parties too.")
      + h2("Recent joiners change routes")
      + p("The Convention keeps growing, and every accession rewrites routes overnight: China entered into force in November 2023, Canada in January 2024, Bangladesh in March 2025, Algeria in July 2026 and Viet Nam in September 2026, per the HCCH status table (updated 30 June 2026, listing 130 contracting parties). Pakistan itself has been a party since 9 March 2023. Two corrections this site made on re-checking that table: Bangladesh was still listed as non-Hague in many guides (and in an early version of this checker) long after its March 2025 entry into force, and Nigeria and Nepal do not appear in the table at all — documents from either run the embassy chain. The dated list is on the <a href=\"/hague-change-log/\">Hague change log</a>. If a guide or an agent describes a route from before these dates, check it against the checker above before you follow it.")
      + note("The checker covers the pairs PaperChain has verified against the HCCH status table. For any other pair, the HCCH table itself is the authority — it is a PDF, which is exactly the problem this site exists to soften."))
    faqs = [
      ("Is the UAE a Hague Apostille country?",
       "No. The United Arab Emirates is not a party to the Hague Apostille Convention, so an apostille has no effect there. Documents for the UAE run the full embassy chain: issuing authority, foreign ministry, then UAE attestation."),
      ("Is Saudi Arabia a Hague Apostille country?",
       "Yes — the Convention entered into force for Saudi Arabia on 7 December 2022. Documents from other Hague countries, Pakistan included, now take a single apostille for Saudi use instead of Saudi embassy attestation."),
      ("Both my countries are Hague members — is an apostille always enough?",
       "Almost always, with one exception class: objections. Germany, the Netherlands, Austria, Czech Republic, Denmark, Finland, Greece and Poland objected to Pakistan's accession, so the Convention does not operate between Pakistan and any of them. The checker above applies those exceptions automatically."),
    ]
    body = body + faq_block(faqs)
    reg("/hague-checker/", "Hague Apostille Checker: Apostille or Embassy Chain?",
        "Check any country pair: both Hague parties means one apostille; either outside — like the UAE, Qatar or Kuwait — means the full embassy chain.",
        body, "app", extra_schema=schema_faq(faqs))

    body = ('<section class="hero"><p class="kicker">Non-Hague Gulf</p>'
      "<h1>UAE, Qatar and Kuwait: the full embassy chains</h1>"
      '<p class="lede">The three Gulf states that take the most Pakistani workers are not in the Hague Convention. For them, the apostille simply does not exist — this is the chain that does.</p></section>'
      + h2("The chain, for a Pakistani degree")
      + ul([
        "<strong>University verification → HEC e-attestation</strong> (Rs 3,000 per document) — the same first two steps as every degree chain.",
        "<strong>MOFA general attestation</strong> — not the apostille. MOFA charges no fee for ordinary attestation itself, and since 12 October 2026 the Digital Attestation System issues e-Certificates for most cases.",
        "<strong>The destination's embassy in Pakistan</strong> attests the document on top of MOFA's stamp. Fees and appointment rules change often and differ by document — use the embassy's own current list.",
        "<strong>For the UAE, the last two stamps now come in one digital application:</strong> the UAE Embassy in Islamabad works through the UAE MoFA digital attestation service, and a single application is certified by both the Embassy and the UAE Ministry of Foreign Affairs — there is no longer a separate far-end stamp to arrange after arrival for Pakistani documents. The full walkthrough is on the <a href=\"/uae-digital-attestation/\">UAE digital attestation page</a>.",
      ])
      + h2("Why agents quote wildly different prices for these chains")
      + p("Because the middle of the chain is official and cheap, and the edges are not. HEC's fee is published. MOFA's ordinary attestation carries no MOFA fee. What varies is the embassy's fee (real, but check it yourself) and whatever an agent adds for standing in queues that, since the 2026 digital changes, mostly no longer exist. If a quote for a UAE chain does not separate the official fees from the service charge, ask for the split in writing before you hand over originals.")
      + h2("Personal documents follow the same road")
      + p("Birth and marriage certificates for the UAE, Qatar or Kuwait start at the Union Council / NADRA record (computerised versions only), then take MOFA general attestation and the embassy stamp. Police certificates too — and remember their short validity: run this document last, when the rest of your file is nearly ready to travel.")
      + warn("<strong>The apostille trap:</strong> if anyone offers to 'apostille' your document for the UAE, Qatar or Kuwait, stop. Those countries cannot accept an apostille, and a document carrying one still needs the full chain afterwards — you will have paid for a stamp that does no work."))
    reg("/uae-qatar-kuwait-chains/", "UAE, Qatar & Kuwait Attestation: The Embassy Chain",
        "UAE, Qatar and Kuwait need the full embassy chain: HEC or IBCC, MOFA general attestation, then embassy attestation — for the UAE, one digital application.",
        body)

    body = ('<section class="hero"><p class="kicker">Hague Gulf</p>'
      "<h1>Saudi Arabia, Oman and Bahrain: the apostille route</h1>"
      '<p class="lede">Three Gulf states now take the single-stamp route. If your documents are Saudi-bound, the process got shorter — and a lot of published advice has not caught up.</p></section>'
      + h2("What changed")
      + p("Saudi Arabia joined the Hague Apostille Convention, in force from <strong>7 December 2022</strong>. Oman and Bahrain were already parties. The practical meaning: a document issued in another Hague country — Pakistan included, a party since 9 March 2023 — needs only an <strong>apostille</strong> from the issuing country. No Saudi embassy attestation, no chain of stamps. Any guide that still walks a Pakistani degree through a Saudi embassy attestation step is describing the pre-2023 world.")
      + h2("The Saudi-bound chain for a Pakistani degree")
      + ul([
        "<strong>University verification → HEC e-attestation</strong> (Rs 3,000 per document).",
        "<strong>MOFA apostille</strong> — register on the apostille portal (compulsory since 27 July 2026), pay Rs 3,000 per personal or educational document, and complete the process. Done: the document is valid for use in Saudi Arabia as it stands.",
      ])
      + h2("What the apostille does not replace")
      + p("Saudi employers and authorities may still ask for things that are not legalisation: a certified Arabic translation, the Saudi Cultural Mission's own verification for some education cases, or the employer's document-checking service. Those are the employer's process, not a legalisation chain — follow the instruction you were actually given, and do not let anyone re-sell you an embassy stamp the Convention abolished.")
      + note("<strong>Oman and Bahrain</strong> work the same way for documents from Hague countries. For documents from a <em>non-Hague</em> country (for example Nepal), the embassy chain still applies even to these destinations — the route depends on both ends of the pair, which is what the <a href=\"/\">chain builder</a> checks."))
    faqs = [
      ("Do I still need Saudi embassy attestation for my degree?",
       "Not for legalisation. Saudi Arabia has been a Hague Apostille party since 7 December 2022 and Pakistan since 9 March 2023, so a MOFA apostille replaces the old Saudi embassy attestation step. An employer may still ask for its own checks — a certified Arabic translation or a verification service — but those are the employer's process, not an embassy stamp."),
      ("What does the Saudi-bound chain cost in published fees?",
       "For a degree and transcript: HEC e-attestation Rs 3,000 × 2 plus MOFA apostille Rs 3,000 × 2 = Rs 12,000 in published fees. Matric and inter certificates run IBCC Rs 1,200 each before the same Rs 3,000 apostille."),
    ]
    body = body + faq_block(faqs)
    reg("/saudi-arabia-apostille-route/", "Saudi Arabia Apostille Route: Oman & Bahrain Too",
        "Saudi Arabia joined Hague in December 2022: Pakistani documents for Saudi, Oman and Bahrain now need HEC/IBCC plus a MOFA apostille — no embassy step.",
        body, extra_schema=schema_faq(faqs))

    body = ('<section class="hero"><p class="kicker">Pakistan · fees &amp; times</p>'
      "<h1>Pakistan attestation fees and times — the published figures</h1>"
      '<p class="lede">Every figure on this page is one the authority itself publishes. Where a fee is not published as a fixed figure — embassy fees — this page says so instead of guessing.</p></section>'
      + table(["Step", "Published fee", "Notes"], [
        ["HEC e-attestation", "Rs 3,000 per document", "Degree and transcript count separately. Fee for a wrongly selected document is not refunded — check before paying."],
        ["IBCC attestation", "Rs 1,200 per original certificate", "Matric and inter are two certificates. Board verification happens first and sets the pace."],
        ["MOFA apostille — personal &amp; educational", "Rs 3,000 per document", "Fee schedule in force since 8 July 2024. Online registration compulsory since 27 July 2026."],
        ["MOFA apostille — legal documents", "Rs 4,500 per document", "Powers of attorney and similar legal papers sit in this band."],
        ["MOFA apostille — commercial documents", "Rs 12,000 per document", "Commercial papers are priced separately by MOFA."],
        ["MOFA general attestation", "No MOFA fee", "Ordinary attestation itself carries no MOFA fee (small revenue-stamp costs aside)."],
        ["Embassy attestation (UAE / Qatar / Kuwait)", "Varies — not a fixed published figure", "Fees differ by embassy and document and change often. Read the embassy's own current list; never pay an agent's unverified figure."],
      ])
      + h2("How long each stage honestly takes")
      + ul([
        "<strong>HEC:</strong> HEC publishes no fixed time; applicants report the full cycle at roughly 10 to 15 working days (an applicant-reported estimate, not an official figure), most of it your university's verification. A name mismatch or a slow university adds days you cannot buy back.",
        "<strong>IBCC:</strong> paced by your board's verification — plan in weeks, not days.",
        "<strong>MOFA:</strong> the 2026 digital system (registration from July, e-Certificates from 12 October 2026) removed most of the old queueing; appointments and any in-person step are set by the portal when you apply.",
        "<strong>Embassies:</strong> appointment-based and variable. This is the stage to book early once MOFA is done.",
        "<strong>The working rule:</strong> start the whole chain four to six weeks before the first date that needs the documents.",
      ])
      + note("Fees checked on " + CHECKED_LONG + " against HEC, IBCC and MOFA published schedules. Fees change by notification; the figure your portal calculates when you apply is the final word."))
    faqs = [
      ("Is MOFA attestation free in Pakistan?",
       "General attestation carries no MOFA fee — only small revenue-stamp costs. The apostille is the paid service: Rs 3,000 per personal or educational document, Rs 4,500 per legal document and Rs 12,000 per commercial document, under the schedule in force since 8 July 2024. If someone quotes you a large 'MOFA fee' for general attestation, that is their service charge, not the ministry's."),
      ("How much does HEC attestation cost for a degree and transcript?",
       "Rs 6,000 — Rs 3,000 per document, and the degree and its transcript are two documents. A bachelor's plus master's with both transcripts is four documents: Rs 12,000."),
    ]
    body = body + faq_block(faqs) + p('Adding up a whole file? Use the <a href="/attestation-cost-calculator/">attestation cost calculator</a> — it totals the published fees for your exact document list.')
    reg("/pakistan-fees-and-times/", "Pakistan Attestation Fees: HEC, IBCC & MOFA Apostille",
        "Published Pakistan attestation fees in one table: HEC Rs 3,000, IBCC Rs 1,200, MOFA apostille Rs 3,000 / 4,500 / 12,000, plus honest timing per stage.",
        body, extra_schema=schema_faq(faqs))

    body = ('<section class="hero"><p class="kicker">Avoid the stall</p>'
      "<h1>Rejected because… the eight mistakes that stall chains</h1>"
      '<p class="lede">Chains rarely fail on the hard steps. They fail on small mismatches that any office could have flagged on day one — if anyone had looked.</p></section>'
      + ul([
        "<strong>1. Name spelled two ways.</strong> Your CNIC says one spelling, your degree another. Attestation verifies the document against the record; the fix belongs to the issuing office (university, board, Union Council), and it must happen before the chain starts.",
        "<strong>2. The wrong version of the document.</strong> A manual birth certificate, a Nikah Nama instead of the computerised marriage certificate, a photocopy where an original or certified copy is required. Each authority attests one specific version — check which before you queue.",
        "<strong>3. Wrong body.</strong> A matric certificate sent to HEC, a degree sent to IBCC. The split is by level and it is absolute: school certificates to IBCC, university documents to HEC.",
        "<strong>4. Paying for the wrong document at HEC.</strong> HEC states the fee for a wrongly selected document is not refunded, adjusted or transferred. The document list deserves one slow read before the 1-Link payment.",
        "<strong>5. An expired police certificate.</strong> Police certificates usually carry a short validity — often around six months. Obtained first, it can expire before the rest of the chain finishes. Obtain it last.",
        "<strong>6. Skipping a step and hoping.</strong> An embassy will not attest what MOFA has not attested; MOFA will not attest what HEC or IBCC has not attested. The chain has no gaps, and a gap discovered at the embassy costs the whole sequence again.",
        "<strong>7. Buying an apostille for a non-Hague destination.</strong> The UAE, Qatar and Kuwait cannot accept one. The stamp does no work and the full chain is still owed afterwards.",
        "<strong>8. Following last year's process.</strong> Pakistan's system changed twice in 2026 — compulsory apostille registration in July, digital e-Certificates in October. Advice from an older blog, however confident, may describe offices and queues that no longer exist.",
      ])
      + h2("The two-minute readiness check")
      + p("Tick each line only when it is true for your file. The verdict updates as you go — nothing is uploaded; the ticks live on this page only.")
      + '<section class="tool" aria-label="Readiness check"><div class="ready-list">'
      + "".join(f'<p><label><input type="checkbox" class="ready-check chain-check"> {t}</label></p>' for t in [
          "My name is spelled identically on my CNIC/passport and on every document.",
          "I hold the right version: computerised NADRA certificates, not manual ones; originals or certified copies, not plain photocopies.",
          "Each document is going to the right body: school certificates to IBCC, degrees to HEC, personal documents straight to MOFA.",
          "I have read my HEC document list slowly before paying — a wrongly selected document fee is not refunded.",
          "My police certificate is fresh (or I will obtain it last) — it usually expires in about six months.",
          "I know my route: apostille for a Hague destination, full embassy chain for the UAE, Qatar, Kuwait — and the Germany/Netherlands exception if it applies to me.",
          "No document is laminated.",
          "I am following the current process (online registration and digital certificates), not last year's walk-in routine.",
        ])
      + '</div><div id="ready-verdict" aria-live="polite"></div></section>'
      + '<script src="/assets/js/tool.js" defer></script>'
      + note("Every one of these is cheaper to prevent than to repair: ten minutes of checking names, versions and order before step one is the whole secret of a fast chain."))
    reg("/rejection-reasons/", "Attestation Rejected? 8 Mistakes That Stall Your Chain",
        "The 8 mistakes that stall attestation chains: name mismatches, wrong document versions, the wrong body, expired police certificates and skipped steps.",
        body)

    body = ('<section class="hero"><p class="kicker">Other origins</p>'
      "<h1>Document chains from the US, UK, India and Canada</h1>"
      '<p class="lede">The four biggest English-search origins run four different systems. All four are Hague countries now — but the office that issues your apostille, and the step before it, differ.</p></section>'
      + h2("United States")
      + p("There is no single US apostille office. Most documents — birth and marriage certificates, degrees, court papers — are apostilled or authenticated by the <strong>Secretary of State of the issuing state</strong>. Federal documents (for example FBI records or documents issued by federal agencies) go to the <strong>US Department of State</strong>. For a Hague destination that state apostille is the end of the chain; for the UAE, Qatar or Kuwait the same office authenticates, and the destination's embassy in the US adds its attestation.")
      + h2("United Kingdom")
      + p("The simplest of the four: the <strong>FCDO Legalisation Office</strong> is the single national step, issuing the apostille for Hague destinations or legalising documents bound for embassy attestation elsewhere. You need originals or certified copies — a plain photocopy of a degree is refused, which is why UK graduates usually order a certified copy from their university or a solicitor first.")
      + h2("India")
      + p("India runs a two-storey system. Education documents are attested first by the <strong>state</strong> (HRD or Home Department, varying by state and document), personal documents by the state Home Department — and only then does the <strong>Ministry of External Affairs</strong> issue the apostille (for Hague destinations) or attestation (followed by the destination's embassy for non-Hague ones). Skipping the state storey is the Indian chain's version of the universal mistake.")
      + h2("Canada")
      + p("Canada is the newest of the four: the Convention entered into force for Canada on <strong>11 January 2024</strong>, so Canadian documents now take apostilles instead of the old authentication-plus-embassy chain for Hague destinations. The issuing office is <strong>Global Affairs Canada or a provincial competent authority</strong> (provinces such as Ontario, British Columbia and Alberta run their own), depending on the document and where it was issued. Advice written before 2024 describes a chain Canada no longer uses.")
      + note("Whichever origin is yours, the logic is the pair logic: run your document and your two countries through the <a href=\"/\">chain builder</a> and it will show your route with your origin's steps in place."))
    reg("/us-uk-india-canada-chains/", "Apostille from the US, UK, India & Canada: Who Issues It",
        "Document chains from the US, UK, India and Canada: US Secretary of State, UK FCDO, India's state-then-MEA system, and Canada's apostille authorities.",
        body)

    body = ('<section class="hero"><p class="kicker">UAE · digital attestation</p>'
      "<h1>UAE attestation for Pakistani documents is now digital — here is the new route</h1>"
      '<p class="lede">The UAE Embassy in Islamabad no longer attests Pakistani documents over a counter, and there is no separate UAE MoFA stamp to chase after you land. One online application now produces both attestations. This page follows the UAE Ministry of Foreign Affairs\' own attestation page for Islamabad, checked ' + CHECKED_LONG + '.</p></section>'
      + h2("What the digital service is")
      + p("The UAE Ministry of Foreign Affairs runs a <strong>Digital Attestation Service</strong> through the UAE Embassy in Islamabad for documents issued outside the UAE. Its headline feature, in MoFA's own words, is <em>one service, two attestations</em>: a single application covers both the UAE Embassy in Islamabad and the UAE MoFA in the UAE, and the digitally attested documents are legally recognised inside the UAE. MoFA states that <strong>most requests are completed within 2–3 business days</strong>.")
      + h2("The steps, in order")
      + ul([
        "<strong>Finish the Pakistan side first.</strong> The Embassy only attests a Pakistani document that Pakistan's MOFA has already attested (the one stated exception is medical documents issued by GAMCA medical testing centres). That means HEC or IBCC first for education documents, NADRA-issued originals for civil documents, then MOFA general attestation — the same order as every UAE chain on this site.",
        "<strong>Log in with UAE Pass.</strong> On the UAE MoFA website, sign in with a UAE Pass account, open the Attestation Service, and select the <strong>Islamic Republic of Pakistan</strong> as the country of issuance.",
        "<strong>Apply and pay in the portal.</strong> Fill in the application and complete the payment there — the amount is shown inside the application, so check it before you confirm rather than trusting any figure quoted elsewhere.",
        "<strong>Hand over the originals to the courier.</strong> A MoFA-approved service provider contacts you to schedule pickup; the courier collection is arranged <strong>within 24 hours</strong> of a successful submission, and you receive an email with the air waybill (AWB) and pickup date. The <strong>original physical document is required</strong> — 'digital' describes the certificate, not the paper.",
        "<strong>Receive both attestations by email.</strong> The attested document comes back certified by both the UAE Embassy in Islamabad and the UAE Ministry of Foreign Affairs, and you can verify it on the UAE MoFA verification service with the attestation reference number and issued date.",
        "<strong>Originals return by courier</strong> within 24–48 hours after release from the Embassy — 48–72 hours for remote areas. Have valid ID ready for the courier.",
      ])
      + h2("The exceptions and traps MoFA itself lists")
      + ul([
        "<strong>Commercial invoices and certificates of origin are not attested by the Embassy at all</strong> — they go through the <strong>eDAS 2.0</strong> service on the UAE MoFA website instead.",
        "<strong>Laminated documents cannot be attested.</strong>",
        "<strong>Birth, marriage and death certificates must be submitted in their original form.</strong>",
        "<strong>Documents apostilled in a bundle are not accepted</strong> — each document must be apostilled individually where an apostille is involved.",
        "<strong>A power of attorney with commercial content counts as a commercial document</strong>, and a company's memorandum and articles of association must be attested separately.",
        "<strong>Non-Pakistani documents cannot be sent to Islamabad</strong> — a document must be attested by the UAE embassy or consulate in its own country of issuance.",
        "<strong>If an application is rejected for non-compliance</strong>, MoFA states the attestation fee is refunded automatically, the service fee (including delivery) is not refundable, and the originals are returned so you can resubmit once the problem is fixed.",
      ])
      + note("This replaces the older picture — an embassy counter visit in Islamabad plus a separate UAE MoFA attestation after arrival — for Pakistani documents. Qatar and Kuwait still run their embassy chains the conventional way; see <a href=\"/uae-qatar-kuwait-chains/\">UAE, Qatar &amp; Kuwait chains</a>. And the apostille still does no work for the UAE: the route above starts with MOFA Pakistan <em>general</em> attestation, not the apostille."))
    faqs = [
      ("Do I still visit the UAE Embassy in Islamabad?",
       "For Pakistani documents, no. You apply on the UAE MoFA website with a UAE Pass login, a MoFA-approved provider collects your original documents by courier, and the document attested by both the UAE Embassy in Islamabad and the UAE Ministry of Foreign Affairs comes back by email."),
      ("How long does UAE digital attestation take?",
       "UAE MoFA states most requests are completed within 2–3 business days, with courier collection arranged within 24 hours of a successful submission and originals returned within 24–48 hours of release (48–72 hours for remote areas)."),
      ("Can a laminated document be attested for the UAE?",
       "No — UAE MoFA states laminated documents cannot be attested. The original physical document is required; 'digital' describes the certificate, not the paper."),
    ]
    body = body + faq_block(faqs)
    reg("/uae-digital-attestation/", "UAE Digital Attestation for Pakistani Documents",
        "UAE attestation for Pakistani documents is now digital: UAE Pass login, courier pickup in 24 hours, both UAE attestations by email in 2–3 business days.",
        body, extra_schema=schema_faq(faqs))

    body = ('<section class="hero"><p class="kicker">Hague Convention · change log</p>'
      "<h1>The Hague change log: who joined the Apostille Convention, and when it rewrote the routes</h1>"
      '<p class="lede">Every accession deletes an embassy chain overnight — and every old guide describing the pre-accession route becomes wrong the same morning. This log tracks the accessions that matter to the routes PaperChain builds, from the HCCH status table (last updated 30 June 2026, listing 130 contracting parties).</p></section>'
      + table(["Country", "Convention in force from", "What changed"], [
        ["Saudi Arabia", "7 December 2022", "Saudi-bound documents from Hague countries dropped the Saudi embassy attestation step and take the apostille instead."],
        ["Pakistan", "9 March 2023", "Pakistan began issuing apostilles: MOFA's apostille replaced embassy legalisation for Pakistani documents used in other Hague countries. The UAE, Qatar and Kuwait chains were unaffected — none of the three is a party."],
        ["Senegal", "23 March 2023", "Senegalese documents and documents for Senegal moved to the apostille route."],
        ["China", "7 November 2023", "One of the largest route changes in the Convention's history: mainland-China documents and documents for China stopped needing consular legalisation between Hague parties. Hong Kong and Macao keep their own apostille authorities."],
        ["Canada", "11 January 2024", "Canada replaced its old authentication-plus-embassy chain with apostilles issued by Global Affairs Canada or provincial competent authorities. Advice written before 2024 describes a chain Canada no longer uses."],
        ["Rwanda", "5 June 2024", "Rwandan documents moved to the apostille route."],
        ["Bangladesh", "30 March 2025", "Bangladesh moved from the embassy chain to the apostille. Many guides — and an early version of this site's own checker — kept listing it as non-Hague after this date; the builder here was corrected on " + CHECKED_LONG + "."],
        ["Algeria", "9 July 2026", "Algerian documents and documents for Algeria moved to the apostille route."],
        ["Viet Nam", "11 September 2026", "Viet Nam's accession (deposited 31 December 2025) entered into force: Vietnamese documents now take the apostille between Hague parties."],
        ["Thailand", "28 February 2027 — not yet in force", "Thailand deposited its accession on 30 June 2026. Until the February 2027 entry into force, Thai documents and documents for Thailand still run the embassy chain — PaperChain's builder treats Thailand as non-Hague until that date."],
      ])
      + h2("Who is still outside")
      + p("The destinations that generate the most chain-building on this site remain outside the Convention: the <strong>UAE, Qatar and Kuwait</strong>. The HCCH table also does not list <strong>Nigeria</strong> or <strong>Nepal</strong> — both were wrongly shown as Hague parties in an early version of this site's data and were corrected in the same re-check; documents from either country are authenticated by its foreign ministry and then legalised at the destination's embassy.")
      + h2("Objections to Pakistan's accession — pairs where the Convention does not operate")
      + p("Accession is not the whole story. Austria, Czech Republic, Denmark, Finland, Germany, Greece, Netherlands and Poland objected to Pakistan's accession to the Convention (objections lodged October 2022 – January 2023, recorded by the HCCH), so the Convention does not operate between Pakistan and any of those eight states — a Pakistani apostille has no effect there, and documents for Germany or the Netherlands (the two of the eight in PaperChain's builder) take the full embassy chain. Two other pair exceptions are recorded by the HCCH: the Convention does not apply between India and China, and Pakistan has declared the Convention does not apply to India. The builder applies all three exceptions.")
      + h2("Why a change log at all")
      + p("Attestation advice has a shelf life set by other countries' parliaments. A route printed in a 2022 guide can be wrong in three separate places by 2026 — China's, Canada's and Bangladesh's accessions alone rewrote the instructions for hundreds of millions of documents. PaperChain re-checks its country data against the HCCH status table and dates the check on every page; if the table and this log ever disagree, the table is right.")
      + note("One nuance the log cannot show: under the Convention's accession rules, an existing party can object to a new accession, in which case the Convention does not enter into force between that pair. For an unusual pair, confirm the bilateral position in the HCCH status table itself before you pay for any step."))
    reg("/hague-change-log/", "Hague Apostille Change Log: Who Joined and When",
        "The dated Hague Apostille change log: Saudi Arabia, Pakistan, China, Canada, Bangladesh, Algeria and Viet Nam accessions, from the HCCH status table.",
        body)


    # ---------------------------------------------------------- 11 Dec SEO/query pages
    faqs = [
      ("What is the difference between apostille and attestation?",
       "An apostille is a single certificate issued by the country where the document originates, accepted directly by every other Hague Apostille Convention country with no embassy step. Attestation (consular legalisation) is the older chain: issuing authority, then your foreign ministry, then the destination country's embassy, and sometimes the destination's foreign ministry at the end. Which one you need is decided by your two countries, not by your preference."),
      ("Which countries need attestation instead of an apostille?",
       "Any pair where at least one country is outside the Hague Apostille Convention. The destinations that matter most here are the UAE, Qatar and Kuwait, which are not parties. The same applies in reverse: documents issued in Nepal or Nigeria, which are not parties either, run the embassy chain even into Hague countries."),
      ("Is an apostille valid in the UAE?",
       "No. The UAE is not a party to the Hague Apostille Convention, so an apostille issued anywhere has no effect there. A document for the UAE needs the full attestation chain ending with UAE attestation."),
      ("Can I choose apostille because it is cheaper?",
       "No — the route is set by the treaty position of your two countries. Buying an apostille for a non-Hague destination such as the UAE, Qatar or Kuwait wastes the fee: the full chain is still owed afterwards. The checker on this page settles your pair in seconds."),
    ]
    body = ('<section class="hero"><p class="kicker">Apostille vs attestation</p>'
      "<h1>Apostille vs attestation: which one do you actually need?</h1>"
      '<p class="lede">One question decides it, and it is not about your document — it is about your two countries. If both are in the Hague Apostille Convention, one apostille replaces the whole chain. If either is out, attestation is the only route that works.</p></section>'
      + table(["", "Apostille", "Attestation (embassy chain)"], [
        ["Applies when", "Both countries are Hague Apostille parties, with no objection between them", "At least one country is outside the Convention — including every UAE, Qatar and Kuwait case"],
        ["Steps", "One certificate from the issuing country's competent authority (in Pakistan: MOFA)", "A chain: issuing authority → your foreign ministry → destination embassy → sometimes the destination foreign ministry"],
        ["Pakistan fee", "MOFA apostille Rs 3,000 / 4,500 / 12,000 per document by class", "MOFA general attestation: no MOFA fee; embassy fee varies by embassy and document"],
        ["Example", "Pakistani degree for Saudi Arabia, the UK, Italy or France", "Pakistani degree for the UAE, Qatar or Kuwait; Pakistani degree for Germany or the Netherlands (objection exception)"],
      ])
      + h2("The exception that catches people: objections")
      + p("Both countries being Hague parties is not quite the whole test. When a country accedes, existing parties may object, and between an objector and the new party the Convention does not operate. Eight states objected to Pakistan's accession — Austria, Czech Republic, Denmark, Finland, Germany, Greece, Netherlands and Poland — so a Pakistani apostille has no effect in any of them, and documents for those destinations take the embassy chain even though they look like apostille countries. The checker below knows the exceptions; a generic country list does not.")
      + '<section class="tool" aria-label="Pair checker"><h2>Check your pair</h2>'
      '<div class="tool-grid"><div class="field"><label for="pp-from">Document issued in</label><select id="pp-from"></select></div>'
      '<div class="field"><label for="pp-to">Used in</label><select id="pp-to"></select></div></div>'
      '<div class="result" id="pp-result" aria-live="polite"></div>'
      '<p class="small">Route settled? The <a href="/">chain builder</a> turns it into your ordered steps with the published fees.</p></section>'
      '<script src="/assets/js/tool.js" defer></script>'
      + h2("What neither of them does")
      + p("Neither an apostille nor an attestation stamp certifies that the <em>contents</em> of your document are true. Each stamp certifies the signature and seal of the authority before it. That is why the chain always starts with the body that owns the record — HEC for a degree, IBCC for a school certificate, NADRA's record for a birth or marriage certificate — and why no stamp further up the chain can repair a wrong name or the wrong version of the document.")
      + faq_block(faqs))
    reg("/apostille-vs-attestation/", "Apostille vs Attestation: Which One Do You Need? | PaperChain",
        "Apostille vs attestation, settled by your two countries: both Hague means one apostille; the UAE, Qatar and Kuwait need the embassy chain. Check your pair.",
        body, "app", extra_schema=schema_faq(faqs))

    faqs = [
      ("How much is HEC attestation per document?",
       "Rs 3,000 per document — degree, transcript, provisional certificate or HEC equivalence letter each count as one document. A degree with its transcript is Rs 6,000; bachelor's and master's with both transcripts is Rs 12,000."),
      ("How long does HEC degree attestation take?",
       "HEC publishes no fixed processing time. Applicants report roughly 10 to 15 working days for the full cycle, and most of that is your university verifying your record, which HEC does not control. A name mismatch between your CNIC and your degree stops the clock entirely until the issuing office corrects it."),
      ("Can I get HEC attestation without visiting an office?",
       "Yes. HEC attestation is an online process on the e-services portal at eservices.hec.gov.pk, and the result is a digital e-attestation certificate. Use only that portal — HEC warns that look-alike sites copy it to steal personal data."),
      ("Is the HEC fee refunded if I select the wrong document?",
       "No. HEC states that a fee paid for a wrongly selected document is not refunded, adjusted or transferred. Read the document list once more before you pay the 1-Link bill."),
    ]
    body = ('<section class="hero"><p class="kicker">Pakistan · HEC</p>'
      "<h1>HEC degree attestation online: how to apply, the fee, and the order it happens in</h1>"
      '<p class="lede">HEC attestation is fully online and the result is a digital e-attestation — but the order of operations is what people get wrong. You do not pay or book anything first: you upload, HEC verifies with your university, and only then does the process complete.</p></section>'
      + h2("Before you start")
      + ul([
        "<strong>Names must match.</strong> Your CNIC, degree and transcript should show your name, father's name and date of birth the same way. A mismatch is fixed by the issuing university, not by HEC, and it stalls verification cold.",
        "<strong>Count your documents.</strong> Degree and transcript are two documents at Rs 3,000 each. Decide the exact list your destination asked for before you apply — attesting documents nobody requested is money spent for nothing.",
        "<strong>Use the real portal.</strong> HEC names eservices.hec.gov.pk as its only official online service portal and warns against copycat sites. If a site asks for your documents or payment anywhere else, stop.",
      ])
      + h2("How to apply, step by step")
      + ul([
        "<strong>1. Create your account</strong> on the HEC e-services portal (eservices.hec.gov.pk) and complete both your personal profile and your education profile — an incomplete education profile is a common reason an application sits untouched.",
        "<strong>2. Select Degree Attestation</strong> and add each document separately: degree, transcript, provisional certificate or equivalence letter.",
        "<strong>3. Upload clear scans</strong> of each document and your CNIC.",
        "<strong>4. Pay through 1-Link.</strong> The portal generates a consumer number; pay the Rs 3,000-per-document fee through your bank app or channel, then verify the payment in the portal. Check the document list once more first — the fee for a wrongly selected document is not refunded.",
        "<strong>5. Your university verifies your record.</strong> HEC sends the application to the degree-issuing university. Nothing moves until the university confirms, and this stage sets the pace of the whole chain.",
        "<strong>6. Download your e-attestation.</strong> When verification and HEC's review complete, you are notified and the digital e-attestation certificate is available in your account. There are no originals to post and no stamp to collect.",
      ])
      + h2("What happens after HEC")
      + p("HEC is step one of a chain, not the whole journey. For a Hague destination such as Saudi Arabia, the UK or Italy, the next and last step is the <a href=\"/mofa-apostille-online/\">MOFA apostille</a>. For the UAE, Qatar or Kuwait it is MOFA general attestation followed by embassy attestation — the builder below is preset to a Pakistani degree for Saudi Arabia so you can see the full route, then change the destination to yours.")
      + builder_embed("degree", "pakistan", "saudi-arabia", "Your degree chain, live.")
      + faq_block(faqs))
    reg("/hec-attestation-online/", "HEC Degree Attestation Online: Apply, Fee & Time | PaperChain",
        "Apply for HEC degree attestation online at eservices.hec.gov.pk: Rs 3,000 per document, university verification, digital e-attestation — in the right order.",
        body, "app", extra_schema=schema_faq(faqs) + schema_howto("How to apply for HEC degree attestation online", [
          ("Create your HEC e-services account", "Register at eservices.hec.gov.pk and complete your personal and education profiles."),
          ("Add each document", "Select Degree Attestation and add the degree, transcript or other documents separately."),
          ("Upload scans", "Upload clear scans of each document and your CNIC."),
          ("Pay through 1-Link", "Pay Rs 3,000 per document using the consumer number the portal generates."),
          ("University verification", "HEC sends your record to your university, which must confirm it before HEC completes the attestation."),
          ("Download the e-attestation", "Download the digital e-attestation certificate from your portal account when notified.")]))

    faqs = [
      ("How much does a MOFA apostille cost?",
       "Rs 3,000 per personal or educational document, Rs 4,500 per legal document such as a power of attorney, and Rs 12,000 per commercial document. The schedule has been in force since 8 July 2024."),
      ("Can I get a MOFA apostille without registering online?",
       "No. Since 27 July 2026 MOFA does not entertain apostille requests without prior online registration. Applications not submitted online are not accepted."),
      ("Do I still visit a MOFA office for an apostille?",
       "Usually not. Since 12 October 2026 MOFA's Digital Attestation System issues an e-Certificate by email for most attestation and apostille cases, covering Islamabad and the liaison offices in Lahore, Karachi, Peshawar, Quetta and Gujrat. Visit only if MOFA asks you to."),
      ("Apostille or general attestation — which MOFA service do I pick?",
       "It is decided by your destination, not by you. Hague destinations (Saudi Arabia, UK, Italy, France and most of Europe) take the apostille. The UAE, Qatar and Kuwait take general attestation followed by embassy attestation. Germany and the Netherlands also take the embassy route for Pakistani documents because they objected to Pakistan's accession."),
    ]
    body = ('<section class="hero"><p class="kicker">Pakistan · MOFA</p>'
      "<h1>MOFA apostille online in Pakistan: register first, e-Certificate by email</h1>"
      '<p class="lede">Two 2026 changes rewrote this process: online registration became compulsory on 27 July 2026, and since 12 October 2026 the apostille is issued as a digital e-Certificate. Advice describing a walk-in queue is out of date.</p></section>'
      + h2("Which MOFA service you need")
      + p("MOFA runs two different services and picking the wrong one is the expensive mistake. The <strong>apostille</strong> is for Hague Convention destinations and is the final step — no embassy follows it. <strong>General attestation</strong> is for non-Hague destinations (the UAE, Qatar, Kuwait) and must be followed by that country's embassy attestation. If you are unsure which your destination takes, settle it with the <a href=\"/apostille-vs-attestation/\">apostille vs attestation checker</a> before you register.")
      + h2("How to apply, step by step")
      + ul([
        "<strong>1. Finish the step before MOFA.</strong> MOFA does not attest an educational document on its own: degrees need HEC attestation first, matric and inter certificates need IBCC, and personal documents must be the computerised NADRA versions.",
        "<strong>2. Create your account</strong> on MOFA's attestation portal (portal-attestation.mofa.gov.pk) and attach both sides of your CNIC.",
        "<strong>3. Create the application and choose Apostille.</strong> Fill in the details, attach the documents to be apostilled, and review everything before submitting — the names on the application and the documents must match your CNIC exactly.",
        "<strong>4. Submit and watch your email.</strong> MOFA writes if it needs more documents or corrections.",
        "<strong>5. Pay the challan.</strong> The fee is Rs 3,000 per personal or educational document, Rs 4,500 per legal document and Rs 12,000 per commercial document, payable online, by Easypaisa or through the bank details given.",
        "<strong>6. Receive the e-Certificate.</strong> Under the Digital Attestation System in use since 12 October 2026, the apostille e-Certificate arrives by email for most cases. Visit a MOFA office only if MOFA tells you your case needs it.",
      ])
      + table(["Document class", "MOFA apostille fee", "Examples"], [
        ["Personal &amp; educational", "Rs 3,000 per document", "Degree, transcript, birth certificate, marriage certificate"],
        ["Legal", "Rs 4,500 per document", "Power of attorney, affidavit"],
        ["Commercial", "Rs 12,000 per document", "Company and trade documents"],
        ["General attestation (non-Hague route)", "No MOFA fee", "UAE, Qatar, Kuwait chains — revenue stamps aside"],
      ])
      + builder_embed("birth", "pakistan", "united-kingdom", "See where the apostille sits in your chain.")
      + faq_block(faqs))
    reg("/mofa-apostille-online/", "MOFA Apostille Online in Pakistan: Apply & Fee | PaperChain",
        "Apply for a MOFA apostille online: registration compulsory since July 2026, e-Certificate by email, fees Rs 3,000 / 4,500 / 12,000 by document class.",
        body, "app", extra_schema=schema_faq(faqs) + schema_howto("How to apply for a MOFA apostille online in Pakistan", [
          ("Finish the prior attestation", "HEC for degrees, IBCC for school certificates, computerised NADRA versions for personal documents."),
          ("Create your portal account", "Register on portal-attestation.mofa.gov.pk and attach both sides of your CNIC."),
          ("Create an apostille application", "Choose Apostille, attach the documents, review and submit."),
          ("Pay the challan", "Rs 3,000 per personal or educational document, Rs 4,500 legal, Rs 12,000 commercial."),
          ("Receive the e-Certificate", "The digital apostille e-Certificate arrives by email for most cases since 12 October 2026.")]))

    faqs = [
      ("How much does full attestation cost for a degree going to Saudi Arabia?",
       "In published fees: HEC Rs 3,000 per document plus MOFA apostille Rs 3,000 per document. A degree and transcript together cost Rs 12,000. No embassy step follows an apostille, so that is the complete official total apart from any courier or agent charge you choose to pay."),
      ("Why is there no embassy fee in the calculator?",
       "Because no fixed embassy fee is published that holds across embassies and document types — fees differ by embassy, change often, and agents quote their own figures on top. The calculator totals only published fees and names the embassy fee as excluded, so the number it shows is one you can verify."),
      ("How much does attestation cost for the UAE?",
       "The published Pakistan-side part is HEC Rs 3,000 per degree document (or IBCC Rs 1,200 per school certificate), with MOFA general attestation carrying no MOFA fee. The UAE digital attestation fee is shown inside that application when you apply, so check it there rather than trusting a quoted figure."),
    ]
    body = ('<section class="hero"><p class="kicker">Pakistan · cost calculator</p>'
      "<h1>Attestation cost calculator: your file, at published fees only</h1>"
      '<p class="lede">Agents quote one bundled number and you cannot tell the official fees from their margin. This calculator does the opposite: it totals only the fees HEC, IBCC and MOFA actually publish, line by line, and names what it leaves out.</p></section>'
      '<section class="tool" aria-label="Attestation cost calculator">'
      '<p class="eyebrow">The calculator</p><h2>Add up my file.</h2>'
      '<div class="tool-grid">'
      '<div class="field"><label for="cc-route">My route</label><select id="cc-route">'
      '<option value="apostille">Apostille — Hague destination (Saudi, UK, Italy…)</option>'
      '<option value="general">Embassy chain — UAE, Qatar, Kuwait, Germany…</option></select></div>'
      '<div class="field"><label for="cc-hec">HEC documents (degree, transcript…)</label><input type="number" id="cc-hec" min="0" max="20" value="2" inputmode="numeric"></div>'
      '<div class="field"><label for="cc-ibcc">IBCC certificates (matric, inter…)</label><input type="number" id="cc-ibcc" min="0" max="20" value="0" inputmode="numeric"></div>'
      '</div>'
      '<div class="tool-grid" id="cc-apostille-fields">'
      '<div class="field"><label for="cc-ap-personal">MOFA apostilles — personal / educational</label><input type="number" id="cc-ap-personal" min="0" max="20" value="2" inputmode="numeric"></div>'
      '<div class="field"><label for="cc-ap-legal">MOFA apostilles — legal (power of attorney…)</label><input type="number" id="cc-ap-legal" min="0" max="20" value="0" inputmode="numeric"></div>'
      '<div class="field"><label for="cc-ap-commercial">MOFA apostilles — commercial</label><input type="number" id="cc-ap-commercial" min="0" max="20" value="0" inputmode="numeric"></div>'
      '</div>'
      '<div class="tool-grid" id="cc-general-fields" style="display:none">'
      '<div class="field"><label for="cc-mofa-general">Documents for MOFA general attestation</label><input type="number" id="cc-mofa-general" min="0" max="20" value="2" inputmode="numeric"></div>'
      '</div>'
      '<div class="result" id="cc-result" aria-live="polite"></div>'
      '<p class="small">Preset above: a degree and transcript for a Hague destination — Rs 12,000 in published fees. Change any number and the total follows. Not sure of your route? <a href="/apostille-vs-attestation/">Settle apostille vs attestation first</a>.</p>'
      '</section>'
      '<script src="/assets/js/tool.js" defer></script>'
      + h2("The published fees behind the calculator")
      + table(["Step", "Published fee"], [
        ["HEC e-attestation", "Rs 3,000 per document"],
        ["IBCC attestation", "Rs 1,200 per original certificate"],
        ["MOFA apostille — personal / educational", "Rs 3,000 per document"],
        ["MOFA apostille — legal", "Rs 4,500 per document"],
        ["MOFA apostille — commercial", "Rs 12,000 per document"],
        ["MOFA general attestation", "No MOFA fee (revenue stamps aside)"],
        ["Embassy attestation", "Varies — not a fixed published figure; excluded here, never estimated"],
      ])
      + p("Full detail, including honest timing per stage, is on the <a href=\"/pakistan-fees-and-times/\">fees and times page</a>. And if an agent's quote for the same file is far above the published total, ask for the split between official fees and service charge in writing before you hand over originals — the difference is the price of the queueing, and since the 2026 digital changes most of those queues no longer exist.")
      + faq_block(faqs))
    reg("/attestation-cost-calculator/", "Attestation Cost Calculator Pakistan — Published Fees | PaperChain",
        "Free attestation cost calculator for Pakistan: total HEC, IBCC and MOFA apostille published fees for your exact file. Embassy fees named, never guessed.",
        body, "app", extra_schema=schema_faq(faqs))

    body = ('<section class="hero"><p class="kicker">About</p><h1>About PaperChain</h1></section>'
      + p("PaperChain turns one confusing question — <em>what do I do with this document, in what order?</em> — into a personal checklist. It is built from primary sources: the Hague Conference's status table for which countries take the apostille, and the published processes and fee schedules of the authorities that run each step (for Pakistan: HEC, IBCC and the Ministry of Foreign Affairs).")
      + p("PaperChain is an information tool. It is not a government website, it is not connected to any ministry or embassy, and it never handles, submits or 'arranges' documents. Anyone who charges you to skip a step in these chains is selling something the system does not contain.")
      + p("Facts are re-checked against the official sources and each page carries its checked date. If you find a figure here that an official portal contradicts, the portal is right and we want to know.")
      + note("Information, not legal advice. For a disputed or unusual case — a document from a country at war, a record that does not exist, a name that cannot be corrected at source — the destination authority's own ruling is the only answer that counts."))
    reg("/about/", "About PaperChain — Sources & How It Works",
        "About PaperChain: an independent attestation chain builder built from the HCCH status table and official ministry sources. Never handles documents.",
        body)

    body = ('<section class="hero"><p class="kicker">Privacy</p><h1>Privacy</h1></section>'
      + p("The chain builder runs entirely in your browser — there is no account and no upload anywhere on this site, and PaperChain never asks for, and must never be sent, copies of your documents.")
      + p("Your selections, ticked progress and recent chains ARE stored — in localStorage on your own device only, so you can pick up where you left off. They are never sent to a server and never shared; clearing your browser storage removes them.")
      + p("This site loads a Google Analytics (GA4) tag (measurement ID G-4XHN2KYMS9) on every page, which collects standard usage statistics. Like most websites, the host may keep standard server logs (pages visited, approximate region, browser type) for security and maintenance. This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.")
      + p("Downloading a checklist also opens a sponsored link in a new tab, once per session. The download itself is never blocked or delayed by that link."))
    reg("/privacy/", "Privacy — PaperChain", "PaperChain privacy: selections stay in localStorage on your device only, GA4 analytics runs on every page, and no documents are ever requested.", body)

    # 404
    html404 = head("Page not found — PaperChain", "This page does not exist on PaperChain.", "/404.html", noindex=True) + header("") + \
      '<section class="hero"><h1>That page is not in the chain</h1><p class="lede">The page you asked for does not exist. Start again from the <a href="/">chain builder</a>.</p></section>' + footer()
    with open(os.path.join(ROOT, "404.html"), "w") as f: f.write(html404)

    # favicon (logo programme, 8 Dec 2026 — linked-pages mark; PNG/ICO set rendered from logo.svg)
    with open(os.path.join(ROOT, "favicon.svg"), "w") as f:
        f.write(FAVICON_SVG)

    # robots + sitemap + indexnow key
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    urls = [p[0] for p in PAGES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f: f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, INDEXNOW_KEY + ".txt"), "w") as f: f.write(INDEXNOW_KEY + "\n")
    manifest = {"name": NAME, "short_name": NAME, "start_url": "/", "display": "standalone",
                "background_color": "#ffffff", "theme_color": ACCENT,
                "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                          {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}
    with open(os.path.join(ROOT, "site.webmanifest"), "w") as f: f.write(json.dumps(manifest) + "\n")
    # Related-pages blocks (round 2 internal linking): every non-home page
    # links onward to five sibling pages, inserted before the sisters block.
    for _i, (_pth, _ttl, _d) in enumerate(PAGES):
        if _pth == "/":
            continue
        _out = os.path.join(ROOT, _pth.strip("/"), "index.html")
        with open(_out) as _f:
            _html = _f.read()
        if "Related pages" in _html:
            continue
        _others = [PAGES[(_i + _k) % len(PAGES)] for _k in range(1, len(PAGES))]
        _picks = [_o for _o in _others if _o[0] != "/"][:5]
        _links = "".join(
            f'<li><a href="{_o[0]}">{_o[1].split(" \u2014 ")[0].split(" | ")[0].replace("&", "&amp;")}</a></li>'
            for _o in _picks)
        _block = f'<section><h2>Related pages</h2><ul class="notes">{_links}</ul></section>\n'
        _html = _html.replace('<section class="sisters">', _block + '<section class="sisters">', 1)
        with open(_out, "w") as _f:
            _f.write(_html)

    print(f"PaperChain built: {len(PAGES)} pages + 404")

if __name__ == "__main__":
    build()
