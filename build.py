#!/usr/bin/env python3
"""PaperChain — apostille & attestation chain builder. Run: python3 build.py
Colour: hard deep navy #0D47A1 on pure white.
Facts checked 5 Dec 2026 against HCCH status table, MOFA Pakistan, HEC and IBCC
published material. Unverified fees (embassy fees) are never printed as figures.
Host (planned): paperchain.pages.dev"""
import json, os

BASE = "https://paperchain.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "5 Dec 2026"
CHECKED_LONG = "5 December 2026"
INDEXNOW_KEY = "19af1c65a39c09660ee6a418aecb09de"
ACCENT = "#0D47A1"
NAME = "PaperChain"

LOGO = ('<svg width="22" height="22" viewBox="0 0 64 64" aria-hidden="true">'
        '<path d="M24 40a10 10 0 0 1 0-14l8-8a10 10 0 1 1 14 14l-4 4" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>'
        '<path d="M40 24a10 10 0 0 1 0 14l-8 8a10 10 0 1 1-14-14l4-4" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/></svg>')

NAV = [("/", "Chain Builder"), ("/pakistan-degree-chain/", "Pakistan degrees"),
       ("/hague-checker/", "Hague checker"), ("/pakistan-fees-and-times/", "Fees & times"),
       ("/about/", "About")]

SIBLINGS = ('<div class="sib-box"><p><strong>Related free tools from the same desk:</strong> '
            '<a href="https://web.scholarpath.workers.dev" target="_blank" rel="noopener">ScholarPath</a> — scholarships and study routes for Pakistani students · '
            '<a href="https://citizenship-atlas.pages.dev" target="_blank" rel="noopener">Descent Atlas</a> — citizenship by descent, official sources · '
            '<a href="https://work-abroad-finder.pages.dev" target="_blank" rel="noopener">Work-Abroad Finder</a> — official work schemes by passport and age.</p></div>')

def esc(s):
    return s.replace("&", "&amp;")

def head(title, desc, path, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/assets/css/style.css">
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

def footer():
    return f"""{SIBLINGS}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p><strong>{NAME}</strong> — the attestation chain builder. Pick your document and your two countries; get your exact ordered steps. An independent information tool, not a government website and not an attestation service — we never handle your documents.</p>
    <p class="foot-links"><a href="/">Chain Builder</a> · <a href="/hague-checker/">Hague checker</a> · <a href="/pakistan-fees-and-times/">Fees &amp; times</a> · <a href="/rejection-reasons/">Rejection reasons</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a></p>
    <p class="foot-note">Information, not legal advice. Facts checked on {CHECKED_LONG} against the HCCH status table and the official pages of MOFA, HEC and IBCC. Fees and rules change — the official portal named on each page is the final word.</p>
  </div>
</footer>
</body>
</html>
"""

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
    return f'<table class="data"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>'

def page(path, title, desc, body, schema="page", tool=False):
    extra = schema_webapp(path, desc) if schema == "app" else schema_page(title, desc, path)
    html = head(title, desc, path, extra) + header(path) + body + footer()
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f: f.write(html)
    return path

PAGES = []
def reg(path, title, desc, body, schema="page"):
    PAGES.append((path, title, desc))
    return page(path, title, desc, body, schema)

# ---------------------------------------------------------------- home / builder
TOOL_HTML = """
<section class="hero">
<p class="kicker">Attestation, step by step</p>
<h1>Your document. Your two countries. Your exact chain.</h1>
<p class="lede">Attestation is the step nobody explains properly: which office first, what it costs, and where people get rejected. Pick your document, the country that issued it, and the country where you will use it — PaperChain builds your ordered chain.</p>
</section>
<section class="tool" aria-label="Chain builder">
<h2>Build my chain</h2>
<div class="tool-grid">
  <div class="field"><label for="pc-doc">My document</label><select id="pc-doc"></select></div>
  <div class="field"><label for="pc-from">Issued in</label><select id="pc-from"></select></div>
  <div class="field"><label for="pc-to">I will use it in</label><select id="pc-to"></select></div>
</div>
<div class="result" id="pc-result" aria-live="polite"></div>
</section>
<script src="/assets/js/tool.js"></script>
"""

HOME_CARDS = """
<h2>The chains people build most</h2>
<div class="cards">
<a class="card" href="/pakistan-degree-chain/"><span class="card-title">Pakistan degree chain</span><span class="card-ex">University → HEC → MOFA → embassy, in the right order, with the fees HEC and MOFA actually publish.</span><span class="card-go">Read the chain →</span></a>
<a class="card" href="/pakistan-personal-documents/"><span class="card-title">Pakistan personal documents</span><span class="card-ex">Birth, marriage and police certificates — which version counts, and why the old manual certificates get rejected.</span><span class="card-go">Read the chain →</span></a>
<a class="card" href="/ibcc-chain/"><span class="card-title">IBCC chain for matric &amp; inter</span><span class="card-ex">School certificates do not go to HEC. Board verification first, then IBCC — the full sequence.</span><span class="card-go">Read the chain →</span></a>
<a class="card" href="/uae-qatar-kuwait-chains/"><span class="card-title">UAE, Qatar &amp; Kuwait chains</span><span class="card-ex">The three big Gulf destinations are not Hague countries. The embassy chain, step by step.</span><span class="card-go">Read the chains →</span></a>
<a class="card" href="/saudi-arabia-apostille-route/"><span class="card-title">Saudi, Oman &amp; Bahrain: apostille</span><span class="card-ex">These three Gulf states now take the apostille. What changed, and what it saves you.</span><span class="card-go">Read the route →</span></a>
<a class="card" href="/rejection-reasons/"><span class="card-title">Rejected because…</span><span class="card-ex">The eight mistakes that stall chains: name mismatches, wrong document versions, expired police certificates and more.</span><span class="card-go">Avoid them →</span></a>
</div>
"""

HOME_BODY = TOOL_HTML + HOME_CARDS + h2("Why this exists") + p(
    "Every scholarship winner and every Gulf worker passes through the same wall: a foreign office will not accept your document until a chain of offices back home has stamped it, in the right order. The official information exists — the Hague Conference (HCCH) publishes the country table, and each ministry publishes its own step — but nobody assembles <em>your</em> document and <em>your</em> two countries into one ordered list. That assembly is all PaperChain does, and it is free.") + p(
    "Two routes exist. If both of your countries are in the Hague Apostille Convention, one <strong>apostille</strong> certificate replaces the whole chain of embassy stamps. If either country is outside it, you run the <strong>full embassy chain</strong>: issuer, education authority where relevant, foreign ministry, then the destination's embassy. The builder above knows which route your pair takes — and if you only want the route verdict, use the <a href=\"/hague-checker/\">Hague checker</a>.") + note(
    "<strong>Pakistan changed this year:</strong> MOFA made online registration compulsory for apostilles on 27 July 2026, and on 12 October 2026 its Digital Attestation System began issuing e-Certificates for most attestation and apostille cases. Pages here carry those dates; if a blog or an agent gives you the old walk-in-only routine, it is out of date.")

# ---------------------------------------------------------------- content pages
def build():
    reg("/", "PaperChain — Apostille & Attestation Chain Builder: Your Exact Steps by Document and Country",
        "Pick your document, the country that issued it and the country where you'll use it — PaperChain builds your exact attestation chain: HEC, IBCC, MOFA apostille or the full embassy chain, with published fees.",
        HOME_BODY, "app")

    body = ('<section class="hero"><p class="kicker">Pakistan · degrees</p>'
      "<h1>The Pakistan degree chain: university → HEC → MOFA → embassy</h1>"
      '<p class="lede">A Pakistani degree used abroad passes through up to four stamps. The order is fixed, and doing them out of order is the most expensive mistake in the whole process.</p></section>'
      + h2("Step 1 — your university verifies you")
      + p("HEC does not take your word for your degree. When you apply for attestation, HEC sends your record to the university that issued it, and the file waits until the university confirms it. This is the stage whose speed you do not control — allow for it in your timing, and make sure the name and details on your degree match your CNIC exactly before you start, because a mismatch stops the verification cold.")
      + h2("Step 2 — HEC e-attestation")
      + p("HEC attestation is now fully online through its e-services portal, and the result is a digital e-attestation. The published fee is <strong>Rs 3,000 per document</strong> — and a degree and its transcript are <em>two</em> documents, so a bachelor's degree with transcript costs Rs 6,000, and bachelor's plus master's with both transcripts costs Rs 12,000. HEC states that a fee paid against a wrongly selected document is not refunded or transferred, so check your document list once more before you pay through the 1-Link bill the portal generates.")
      + h2("Step 3 — MOFA: apostille or general attestation")
      + p("Which MOFA step you need depends entirely on the destination. If it is a Hague Apostille country — Saudi Arabia, Germany, the UK and most of Europe, for example — you take the <strong>apostille</strong>: register on MOFA's apostille portal first (online registration has been compulsory since 27 July 2026), submit, pay <strong>Rs 3,000 per document</strong> for personal and educational documents, and complete the process. Since 12 October 2026, MOFA's Digital Attestation System issues an e-Certificate for most cases, so most applicants no longer queue at a MOFA office. If the destination is <strong>not</strong> a Hague country — the UAE, Qatar and Kuwait — you take <strong>general attestation</strong> instead, and MOFA charges no fee for the attestation itself.")
      + h2("Step 4 — the embassy (non-Hague destinations only)")
      + p("For the UAE, Qatar or Kuwait, the destination's embassy in Pakistan adds its attestation after MOFA's. Embassy fees change often and differ by document, so read the embassy's own current fee list — never an agent's figure. For the UAE there is one more stamp at the far end: when the document is used officially inside the UAE, the UAE Ministry of Foreign Affairs attests it there, usually arranged through your employer.")
      + warn("<strong>Order matters:</strong> an embassy will not attest a degree that has not passed HEC and MOFA first, and MOFA will not attest a degree HEC has not attested. There is no legitimate shortcut and no agent can change the order — anyone selling one is selling you a second trip.")
      + h2("How long to allow")
      + p("Recent guidance puts the HEC stage at roughly 10 to 15 working days, most of it your university's verification. Add the MOFA stage and, for Gulf destinations, embassy appointment time. The working rule: <strong>start the chain four to six weeks before</strong> the first deadline that will ask for the documents."))
    reg("/pakistan-degree-chain/", "Pakistan Degree Attestation Chain — HEC, MOFA Apostille & Embassy Steps in Order",
        "The full Pakistan degree attestation chain in order: university verification, HEC e-attestation (Rs 3,000 per document), MOFA apostille or general attestation, and the embassy step for UAE, Qatar and Kuwait.",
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
      + note("<strong>Names, again:</strong> for all three documents, the name spelling must match your CNIC and passport character for character. A father's-name or spelling difference between the certificate and the CNIC is fixed at the issuing office, not at MOFA — attestation will not paper over it."))
    reg("/pakistan-personal-documents/", "Pakistan Birth, Marriage & Police Certificate Attestation — The Right Versions and Routes",
        "How to attest Pakistani birth, marriage and police certificates: the computerised NADRA versions MOFA accepts, the Rs 3,000 apostille fee, police-certificate timing, and the embassy route for the Gulf.",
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
        "The IBCC chain explained: board verification first, then IBCC attestation at Rs 1,200 per certificate, then MOFA. Why school certificates never go to HEC, and the equivalence rule for O/A Level documents.",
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
      + p("The Convention keeps growing, and every accession rewrites routes overnight: China entered into force in November 2023, Canada in January 2024, and Viet Nam in September 2026, per the HCCH status table (updated 30 June 2026). Pakistan itself has been a party since 9 March 2023. If a guide or an agent describes a route from before these dates, check it against the checker above before you follow it.")
      + note("The checker covers the pairs PaperChain has verified against the HCCH status table. For any other pair, the HCCH table itself is the authority — it is a PDF, which is exactly the problem this site exists to soften."))
    reg("/hague-checker/", "Hague Apostille Checker — Is It Apostille or the Full Embassy Chain for Your Country Pair?",
        "Check any country pair: if both are Hague Apostille parties you need one apostille; if either is not — like the UAE, Qatar or Kuwait — you need the full embassy chain. Based on the HCCH status table.",
        body, "app")

    body = ('<section class="hero"><p class="kicker">Non-Hague Gulf</p>'
      "<h1>UAE, Qatar and Kuwait: the full embassy chains</h1>"
      '<p class="lede">The three Gulf states that take the most Pakistani workers are not in the Hague Convention. For them, the apostille simply does not exist — this is the chain that does.</p></section>'
      + h2("The chain, for a Pakistani degree")
      + ul([
        "<strong>University verification → HEC e-attestation</strong> (Rs 3,000 per document) — the same first two steps as every degree chain.",
        "<strong>MOFA general attestation</strong> — not the apostille. MOFA charges no fee for ordinary attestation itself, and since 12 October 2026 the Digital Attestation System issues e-Certificates for most cases.",
        "<strong>The destination's embassy in Pakistan</strong> attests the document on top of MOFA's stamp. Fees and appointment rules change often and differ by document — use the embassy's own current list.",
        "<strong>For the UAE, one more stamp at the far end:</strong> the UAE Ministry of Foreign Affairs attests the document inside the UAE when it is used officially. Employers usually arrange or direct this step.",
      ])
      + h2("Why agents quote wildly different prices for these chains")
      + p("Because the middle of the chain is official and cheap, and the edges are not. HEC's fee is published. MOFA's ordinary attestation carries no MOFA fee. What varies is the embassy's fee (real, but check it yourself) and whatever an agent adds for standing in queues that, since the 2026 digital changes, mostly no longer exist. If a quote for a UAE chain does not separate the official fees from the service charge, ask for the split in writing before you hand over originals.")
      + h2("Personal documents follow the same road")
      + p("Birth and marriage certificates for the UAE, Qatar or Kuwait start at the Union Council / NADRA record (computerised versions only), then take MOFA general attestation and the embassy stamp. Police certificates too — and remember their short validity: run this document last, when the rest of your file is nearly ready to travel.")
      + warn("<strong>The apostille trap:</strong> if anyone offers to 'apostille' your document for the UAE, Qatar or Kuwait, stop. Those countries cannot accept an apostille, and a document carrying one still needs the full chain afterwards — you will have paid for a stamp that does no work."))
    reg("/uae-qatar-kuwait-chains/", "UAE, Qatar & Kuwait Attestation Chains — Why the Apostille Does Not Work and What Does",
        "Documents for the UAE, Qatar and Kuwait need the full embassy chain: HEC or IBCC, MOFA general attestation, embassy attestation, and for the UAE a final MoFA stamp on arrival. Fees and traps explained.",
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
      + note("<strong>Oman and Bahrain</strong> work the same way for documents from Hague countries. For documents from a <em>non-Hague</em> country (for example Bangladesh), the embassy chain still applies even to these destinations — the route depends on both ends of the pair, which is what the <a href=\"/\">chain builder</a> checks."))
    reg("/saudi-arabia-apostille-route/", "Saudi Arabia, Oman & Bahrain Apostille Route — The Post-2022 Rules for Your Documents",
        "Saudi Arabia joined the Hague Convention in December 2022: Pakistani documents for Saudi, Oman and Bahrain now need only HEC/IBCC plus a MOFA apostille — no embassy attestation. The current chain, explained.",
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
        "<strong>HEC:</strong> recent guidance puts the full cycle at roughly 10 to 15 working days, most of it your university's verification. A name mismatch or a slow university adds days you cannot buy back.",
        "<strong>IBCC:</strong> paced by your board's verification — plan in weeks, not days.",
        "<strong>MOFA:</strong> the 2026 digital system (registration from July, e-Certificates from 12 October 2026) removed most of the old queueing; appointments and any in-person step are set by the portal when you apply.",
        "<strong>Embassies:</strong> appointment-based and variable. This is the stage to book early once MOFA is done.",
        "<strong>The working rule:</strong> start the whole chain four to six weeks before the first date that needs the documents.",
      ])
      + note("Fees checked on " + CHECKED_LONG + " against HEC, IBCC and MOFA published schedules. Fees change by notification; the figure your portal calculates when you apply is the final word."))
    reg("/pakistan-fees-and-times/", "Pakistan Attestation Fees & Times — HEC Rs 3,000, IBCC Rs 1,200, MOFA Apostille Schedule",
        "The published Pakistan attestation fees in one table: HEC Rs 3,000 per document, IBCC Rs 1,200 per certificate, MOFA apostille Rs 3,000 / 4,500 / 12,000, plus honest timing for each stage.",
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
        "The eight mistakes that stall attestation chains: name mismatches, wrong document versions, the wrong attesting body, expired police certificates, skipped steps, and apostilles bought for non-Hague countries.",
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
        "How document legalisation works from the four biggest origins: US Secretary of State, UK FCDO, India's state-then-MEA system, and Canada's post-January-2024 apostille authorities.",
        body)

    body = ('<section class="hero"><p class="kicker">About</p><h1>About PaperChain</h1></section>'
      + p("PaperChain turns one confusing question — <em>what do I do with this document, in what order?</em> — into a personal checklist. It is built from primary sources: the Hague Conference's status table for which countries take the apostille, and the published processes and fee schedules of the authorities that run each step (for Pakistan: HEC, IBCC and the Ministry of Foreign Affairs).")
      + p("PaperChain is an information tool. It is not a government website, it is not connected to any ministry or embassy, and it never handles, submits or 'arranges' documents. Anyone who charges you to skip a step in these chains is selling something the system does not contain.")
      + p("Facts are re-checked against the official sources and each page carries its checked date. If you find a figure here that an official portal contradicts, the portal is right and we want to know.")
      + note("Information, not legal advice. For a disputed or unusual case — a document from a country at war, a record that does not exist, a name that cannot be corrected at source — the destination authority's own ruling is the only answer that counts."))
    reg("/about/", "About PaperChain — How the Chain Builder Works and Where Its Facts Come From",
        "About PaperChain: an independent attestation chain builder built from the HCCH status table and official ministry sources. Not a government site; never handles documents.",
        body)

    body = ('<section class="hero"><p class="kicker">Privacy</p><h1>Privacy</h1></section>'
      + p("The chain builder runs entirely in your browser. The document type and countries you select are never sent to a server, stored, or shared — there is no account, no form and no upload anywhere on this site. PaperChain never asks for, and must never be sent, copies of your documents.")
      + p("Like most websites, the host may keep standard server logs (pages visited, approximate region, browser type) for security and maintenance. No advertising trackers are installed at launch; if that ever changes, this page changes first."))
    reg("/privacy/", "Privacy — PaperChain", "PaperChain privacy: the builder runs in your browser; nothing you select is sent or stored; no documents are ever requested.", body)

    # 404
    html404 = head("Page not found — PaperChain", "This page does not exist on PaperChain.", "/404.html") + header("") + \
      '<section class="hero"><h1>That page is not in the chain</h1><p class="lede">The page you asked for does not exist. Start again from the <a href="/">chain builder</a>.</p></section>' + footer()
    with open(os.path.join(ROOT, "404.html"), "w") as f: f.write(html404)

    # favicon
    with open(os.path.join(ROOT, "favicon.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#0D47A1"/>'
                '<path d="M24 40a10 10 0 0 1 0-14l8-8a10 10 0 1 1 14 14l-4 4" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>'
                '<path d="M40 24a10 10 0 0 1 0 14l-8 8a10 10 0 1 1-14-14l4-4" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/></svg>')

    # robots + sitemap + indexnow key
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    urls = [p[0] for p in PAGES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>2026-12-05</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f: f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, INDEXNOW_KEY + ".txt"), "w") as f: f.write(INDEXNOW_KEY + "\n")
    print(f"PaperChain built: {len(PAGES)} pages + 404")

if __name__ == "__main__":
    build()
