#!/usr/bin/env python3
"""PaperChain — apostille & attestation chain builder. Run: python3 build.py
Colour: hard deep navy #0D47A1 on pure white.
Facts checked 5 Dec 2026 against HCCH status table, MOFA Pakistan, HEC and IBCC
published material. Unverified fees (embassy fees) are never printed as figures.
Host (planned): paperchain.pages.dev"""
import json, os, datetime

BASE = "https://paperchain.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "5 Dec 2026"
CHECKED_LONG = "5 December 2026"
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
       ("/hague-checker/", "Hague checker"), ("/pakistan-fees-and-times/", "Fees & times"),
       ("/about/", "About")]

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
<link rel="stylesheet" href="/assets/css/style.css">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{extra}</head>
"""

def header(current):
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in NAV)
    return f"""<body>
<header class="site-header">
  <div class="wrap header-in">
    <a class="logo" href="/"><span class="logo-mark">{LOGO}</span>{NAME}</a>
    <nav class="main-nav" aria-label="Main">{links}</nav>
  </div>
</header>
<main class="wrap">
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
    <p class="foot-links"><a href="/">Chain Builder</a> · <a href="/hague-checker/">Hague checker</a> · <a href="/hague-change-log/">Hague change log</a> · <a href="/uae-digital-attestation/">UAE digital attestation</a> · <a href="/pakistan-fees-and-times/">Fees &amp; times</a> · <a href="/rejection-reasons/">Rejection reasons</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a> · <a href="https://araplhn.org/4/401f1bb105238dc8ea97f7902fb964db" target="_blank" rel="sponsored noopener">Sponsored</a></p>
    <p class="foot-note">Information, not legal advice. Facts checked on {CHECKED_LONG} against the HCCH status table and the official pages of MOFA, HEC and IBCC. Fees and rules change — the official portal named on each page is the final word.</p>
  </div>
</footer>
<script src="/assets/js/ads.js" defer></script>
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
    html = head(title, desc, path, extra) + header(path) + AD_TOP + body + AD_BOT + (directory() if path == "/" else "") + footer()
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
<div class="stat"><strong>14</strong><span>issuing countries</span></div>
<div class="stat"><strong>20</strong><span>destination countries</span></div>
<div class="stat"><strong>14</strong><span>free pages of chains &amp; guides</span></div>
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
<script src="/assets/js/tool.js"></script>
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
    reg("/", "PaperChain — Apostille & Attestation Chain Builder: Your Chain, Step by Step, by Document and Country",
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
    reg("/pakistan-degree-chain/", "Pakistan Degree Attestation Chain — HEC, MOFA Apostille & Embassy Steps in Order",
        "The Pakistan degree chain in order: university verification, HEC e-attestation (Rs 3,000), MOFA apostille or general attestation, then the embassy step.",
        body)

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
      + note("<strong>Names, again:</strong> for all three documents, the name spelling must match your CNIC and passport character for character. A father's-name or spelling difference between the certificate and the CNIC is fixed at the issuing office, not at MOFA — attestation will not paper over it."))
    reg("/pakistan-personal-documents/", "Pakistan Birth, Marriage & Police Certificate Attestation — The Right Versions and Routes",
        "Attest Pakistani birth, marriage and police certificates: the computerised NADRA versions MOFA accepts, the Rs 3,000 apostille fee, and the Gulf embassy route.",
        body)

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
      + warn("<strong>Do not laminate, do not 'fix' spellings yourself.</strong> A certificate whose name differs from your CNIC must be corrected through the board that issued it. IBCC attests the record the board holds — if the board's record is wrong, the correction happens there first."))
    reg("/ibcc-chain/", "IBCC Attestation Chain — Matric & Intermediate Certificates, Board Verification and Fees",
        "The IBCC chain: board verification first, then IBCC attestation at Rs 1,200 per certificate, then MOFA. Why school certificates never go to HEC.",
        body)

    body = ('<section class="hero"><p class="kicker">The pair checker</p>'
      "<h1>Hague or not? The route between any two countries</h1>"
      '<p class="lede">One question decides your whole process: are both of your countries in the Hague Apostille Convention? If yes, a single apostille replaces the embassy chain. If either is out, the chain applies.</p></section>'
      '<section class="tool" aria-label="Pair checker"><h2>Check a pair</h2>'
      '<div class="tool-grid"><div class="field"><label for="pp-from">Document issued in</label><select id="pp-from"></select></div>'
      '<div class="field"><label for="pp-to">Used in</label><select id="pp-to"></select></div></div>'
      '<div class="result" id="pp-result" aria-live="polite"></div></section>'
      '<script src="/assets/js/tool.js"></script>'
      + h2("The three non-Hague destinations that matter most")
      + p("The <strong>UAE, Qatar and Kuwait</strong> are not Hague parties. Documents for them always run the full chain — education authority where relevant, foreign ministry, then the embassy — however modern the rest of the system becomes. Saudi Arabia is the opposite story: it joined the Convention (in force 7 December 2022), so Saudi-bound documents from Hague countries now take the apostille, and Oman and Bahrain are Hague parties too.")
      + h2("Recent joiners change routes")
      + p("The Convention keeps growing, and every accession rewrites routes overnight: China entered into force in November 2023, Canada in January 2024, Bangladesh in March 2025, Algeria in July 2026 and Viet Nam in September 2026, per the HCCH status table (updated 30 June 2026, listing 130 contracting parties). Pakistan itself has been a party since 9 March 2023. Two corrections this site made on re-checking that table: Bangladesh was still listed as non-Hague in many guides (and in an early version of this checker) long after its March 2025 entry into force, and Nigeria and Nepal do not appear in the table at all — documents from either run the embassy chain. The dated list is on the <a href=\"/hague-change-log/\">Hague change log</a>. If a guide or an agent describes a route from before these dates, check it against the checker above before you follow it.")
      + note("The checker covers the pairs PaperChain has verified against the HCCH status table. For any other pair, the HCCH table itself is the authority — it is a PDF, which is exactly the problem this site exists to soften."))
    reg("/hague-checker/", "Hague Apostille Checker — Is It Apostille or the Full Embassy Chain for Your Country Pair?",
        "Check any country pair: both Hague parties means one apostille; either outside — like the UAE, Qatar or Kuwait — means the full embassy chain.",
        body, "app")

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
    reg("/uae-qatar-kuwait-chains/", "UAE, Qatar & Kuwait Attestation Chains — Why the Apostille Does Not Work and What Does",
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
    reg("/saudi-arabia-apostille-route/", "Saudi Arabia, Oman & Bahrain Apostille Route — The Post-2022 Rules for Your Documents",
        "Saudi Arabia joined Hague in December 2022: Pakistani documents for Saudi, Oman and Bahrain now need HEC/IBCC plus a MOFA apostille — no embassy step.",
        body)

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
    reg("/pakistan-fees-and-times/", "Pakistan Attestation Fees & Times — HEC Rs 3,000, IBCC Rs 1,200, MOFA Apostille Schedule",
        "Published Pakistan attestation fees in one table: HEC Rs 3,000, IBCC Rs 1,200, MOFA apostille Rs 3,000 / 4,500 / 12,000, plus honest timing per stage.",
        body)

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
      + note("Every one of these is cheaper to prevent than to repair: ten minutes of checking names, versions and order before step one is the whole secret of a fast chain."))
    reg("/rejection-reasons/", "Attestation Rejected: The 8 Mistakes That Stall HEC, IBCC, MOFA and Embassy Chains",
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
    reg("/us-uk-india-canada-chains/", "Apostille Chains from the US, UK, India & Canada — Who Issues It and What Comes First",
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
    reg("/uae-digital-attestation/", "UAE Digital Attestation for Pakistani Documents — One Application, Embassy + UAE MoFA",
        "UAE attestation for Pakistani documents is now digital: UAE Pass login, courier pickup in 24 hours, both UAE attestations by email in 2–3 business days.",
        body)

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
    reg("/hague-change-log/", "Hague Apostille Change Log — China 2023, Canada 2024, Bangladesh 2025, Viet Nam 2026 Accessions",
        "The dated Hague Apostille change log: Saudi Arabia, Pakistan, China, Canada, Bangladesh, Algeria and Viet Nam accessions, from the HCCH status table.",
        body)

    body = ('<section class="hero"><p class="kicker">About</p><h1>About PaperChain</h1></section>'
      + p("PaperChain turns one confusing question — <em>what do I do with this document, in what order?</em> — into a personal checklist. It is built from primary sources: the Hague Conference's status table for which countries take the apostille, and the published processes and fee schedules of the authorities that run each step (for Pakistan: HEC, IBCC and the Ministry of Foreign Affairs).")
      + p("PaperChain is an information tool. It is not a government website, it is not connected to any ministry or embassy, and it never handles, submits or 'arranges' documents. Anyone who charges you to skip a step in these chains is selling something the system does not contain.")
      + p("Facts are re-checked against the official sources and each page carries its checked date. If you find a figure here that an official portal contradicts, the portal is right and we want to know.")
      + note("Information, not legal advice. For a disputed or unusual case — a document from a country at war, a record that does not exist, a name that cannot be corrected at source — the destination authority's own ruling is the only answer that counts."))
    reg("/about/", "About PaperChain — How the Chain Builder Works and Where Its Facts Come From",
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
