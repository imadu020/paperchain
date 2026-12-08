# PaperChain — Deep Review + Six-Axis Masterpiece Build (8 Dec 2026)

Live: https://paperchain.pages.dev · Brand navy #0D47A1 · Generator `build.py` + `assets/js/tool.js`

## Phase 1 summary

- **Inventory:** 14 routes/pages (home chain builder, Hague pair checker, Pakistan degree / personal / IBCC chains, UAE-Qatar-Kuwait chains, Saudi apostille route, US/UK/India/Canada chains, UAE digital attestation, fees & times, rejection reasons, Hague change log, about, privacy) + 404. Builder covers 9 document types × 14 issuing countries × 20 destinations = 2,520 combinations.
- **Own-result test (Phase 1): PASSED in full** — chains, published-fee totals, tick-box checklist text, share links (route-only) and saved selection/progress all reproduced the user's own inputs truthfully in headless probes over all 2,520 combinations.
- **The defect own-result could not catch:** internal-consistency probes verify the site agrees with itself, not with the world. Coordinator verification against the HCCH status table found a release-blocking factual defect class: pairs where both states are Hague parties but the Convention **does not operate between them** were all routed to "apostille". Fixed in Phase 2 §A.
- **Competitor summary:** generic attestation agents/agency sites quote opaque bundled prices and describe pre-2023 routes; calculator-style rivals (the GTS/QAAF pattern) total fees for multiple documents but do not build an ordered, pair-aware chain. PaperChain's gaps closed in Phase 2: multi-document totals (basket), a readiness pre-check link, pair-exception correctness. Remaining gaps are ranked under Deferrals.

## Phase 2 — per axis

### A. Correctness — pair-exception layer (release-blocking, FIXED)
- New `PAIR_EXCEPTIONS` table + `pairException()` in `tool.js`, used by **both** `buildChain` and `pairStatus`, implemented symmetrically:
  - Pakistan ↔ Austria, Czech Republic, Denmark, Finland, **Germany**, Greece, **Netherlands**, Poland — those states objected to Pakistan's accession (HCCH), so the Convention does not operate between them and a Pakistani apostille has no effect there. In-matrix affected pairs: `pakistan→germany`, `pakistan→netherlands` now route **embassy**, with the banner naming the objection reason verbatim.
  - India ↔ China: "the Convention does not apply between India and China".
  - India → Pakistan: "Pakistan has declared the Convention does not apply to India".
- **Germany special case:** `pakistan→germany` final step is a dedicated **"German verification procedure"** step (after MOFA general attestation, the German embassy arranges verification of authenticity through its own procedure; fee not published) — the generic "embassy attestation" step is not used for this pair.
- Corrected total: PK degree → Germany is now **Rs 3,000** (HEC 3,000 + MOFA general attestation published Rs 0; German step unpublished/excluded), replacing the wrong Phase 1 Rs 4,200/Rs 6,000 apostille figures.
- `build.py`: degree-chain Step 3 no longer lists Germany as an apostille example for Pakistan (Italy substituted, exception explained); Hague change log gained a dated section recording the eight objections (lodged Oct 2022 – Jan 2023).
- Tests assert PK→DE and PK→NL route `embassy` (never apostille), IN→CN / CN→IN / IN→PK not apostille, PK→Italy and PK→UK remain apostille.

### B. Honesty fixes
1. Degree-chain Step 4 rewritten: for Pakistani documents there is **no separate far-end UAE MoFA stamp** — the UAE digital application covers embassy + UAE MoFA together (matches the site's own UAE digital route). The uae-qatar-kuwait meta description's "final MoFA stamp on arrival" wording was corrected the same way.
2. Privacy page now: (a) discloses the GA4 tag **G-4XHN2KYMS9** on every page; (b) discloses that downloading a checklist opens a sponsored link in a new tab once per session, download never blocked/delayed; (c) corrected "never stored" — selections/progress/recent chains **are** stored, in localStorage on the user's own device only, never sent to a server. Privacy meta description updated to match.
3. Download disclosure at point of use added to the print/download row ("download starts first, never blocked"). Smartlink behaviour itself unchanged (download first, `window.open` once per session via sessionStorage gate).
4. HEC timing reworded in both places: HEC publishes no fixed time; "roughly 10 to 15 working days" is now labelled an applicant-reported estimate, not official.
5. "Exact" softened on the homepage only: title → "Your Chain, Step by Step, by Document and Country" (apostille/attestation keywords kept), H1 and closing band → "Your chain, step by step", footer wording likewise.

### C. Stranger-walk fixes
- **F2:** "See an example" now renders under a persist-suppression flag — the user's saved selection and recent chains are untouched (Playwright-verified: localStorage byte-identical before/after example + 1.8 s wait). Any later manual field change clears the flag and persists normally again (verified).
- **F3:** Recent chains are now debounced — recorded ~1.2 s after the last render (`clearTimeout` on each render), so transient half-changed combinations never land in the list. Selection saving stays immediate.

### D. Feature — multi-document basket
- "Number of documents" select (1–10, same document type) added to the builder.
- `chainCost` / `costLines` / `chainToText` gained an optional count (default 1): published per-document fees multiply; count > 1 line reads e.g. "Published fees total: Rs 9,000 (total of published fees only — Rs 3,000 per document × 3 documents)"; the checklist text carries the count and the same total via the shared `costLines` path, so page and download cannot disagree (verified by intercepting the downloaded blob in Playwright: Rs 9,000 + "3 documents").
- Count persists in the saved selection; it is **not** in the share link (link stays route-only — verified).
- Test assertions: degree PK→UAE ×3 = Rs 9,000; school PK→Qatar ×2 = Rs 2,400; count=1 outputs byte-identical to before (costLines and full checklist compared).
- Builder result now carries the readiness pre-check line linking to `/rejection-reasons/`: "Before you start: the 8 reasons chains get rejected — check yours in two minutes".

### E. Interface + animation
- The chain builds link by link: route banner fades in first, then steps reveal in sequence (staggered 80 ms, fade + 10 px rise, transform/opacity only, `cubic-bezier(.2,.7,.2,1)`, total sequence under ~1 s for typical chains), with a vertical navy connector line through the step markers. Fully disabled under `prefers-reduced-motion` (steps simply appear). Animation is CSS-only on render — checkboxes are in the DOM and usable immediately, nothing waits on it. Existing design system (Pass 2 tokens, #0D47A1, Inter) extended, not restyled.

### F. SEO
- Every page description trimmed to ≤160 characters (were 170–232 on 12 pages), kept honest and keyword-true.
- Shared head template: `twitter:title`, `twitter:description`, `twitter:image` mirroring OG; `og:image:width/height` = **1200×630** (the real size of `assets/og.png`, checked) plus `og:image:alt`.
- Sitemap `lastmod` now uses the actual build date instead of the frozen 2026-12-05.
- New `tests/seo.test.mjs` (run after `build.py`): for every built page asserts unique title, description ≤165 chars, self-referencing canonical, twitter tags present, JSON-LD parses — **169 assertions over 14 pages, PASS**.

### G. Ads (settled — placements/keys/formats unchanged)
- CLS hardening only: top leader slot reserves `min-height: 90px` (desktop; mobile suppression of the top slot unchanged), bottom slot reserves `min-height: 280px` (300×250 + native). No keys, positions or `ads.js` behaviour changed. Playwright at mobile widths confirmed the bottom reserve measures exactly 280 px and the top leader stays `display:none` on mobile.

## Mobile (release-blocking check) — Playwright, locally built site, Chromium

Measured at **390 px, 360 px and 412 px** (identical results at all three):

| Check | Result |
|---|---|
| Horizontal overflow | None — `scrollWidth == clientWidth` (390/360/412) |
| Selects (incl. new document-count) | 48 px height, 16 px font — ≥44 px touch, no iOS zoom |
| Result buttons | 44–50 px height |
| Chain steps + cost box + download row | Render fully, checkboxes present and usable, buttons full-width under 480 px |
| Bottom ad reserve | 280 px measured; top leader suppressed on mobile as before — no absurd gaps |

## Own-result re-probe (Playwright, local build)
- PK→DE: embassy route, objection banner, German verification step, **Rs 3,000**, no MOFA apostille step. PK→NL: embassy + objection banner. PK→UAE unchanged: Rs 3,000, UAE digital step.
- Basket ×3: page shows Rs 9,000 with per-document breakdown; downloaded checklist text matches (Rs 9,000, count carried).
- Example button: saved selection + recent chains byte-identical after click; manual change afterwards persists again.
- Share link: `?doc=degree&from=pakistan&to=uae` — route only, no count/progress params.

## Tests
- `node tests/logic.test.mjs` — PASS (2,520 combinations, 0 errors, incl. new pair-exception assertions)
- `node tests/cost-share.test.mjs` — PASS (36 assertions + 2,520 share round-trips; PK→DE assertion corrected to Rs 3,000 with the objection comment; POA/commercial apostille fee-band tests moved to Italy, a true apostille destination)
- `node tests/seo.test.mjs` — PASS (169 assertions, 14 pages)

## Commit
- Phase 2 commit: see git log (this file committed with the build). Pushed to `origin` (imadu020/paperchain); `ls-remote` HEAD verified equal to local HEAD at delivery.

## Honest deferrals (ranked, not done)
1. **Coverage expansion** — more origin/destination countries (e.g. Germany/Netherlands as origins, the other six objecting states as destinations) once traffic evidence supports them.
2. **Per-step times** — only HEC has even an applicant-reported range; publishing per-step times for MOFA/embassies without a source would break the published-figures-only rule.
3. **Competent-authority directory** — a per-country Hague authority list (names/addresses) — useful, but must be verified authority-by-authority against HCCH before publishing.
4. German verification procedure fee/timing — not published by the mission; left unpublished on purpose, never estimated.
