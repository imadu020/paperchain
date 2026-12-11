# PaperChain — Enhancement + SEO/Query Pass (11 Dec 2026)

Live: https://paperchain.pages.dev · Brand navy #0D47A1 (unchanged) · 14 → 18 pages
Ads: settled placements/keys/formats byte-untouched (`assets/js/ads.js` not in the diff; Smartlink behaviour unchanged).
Halal screen: PASS — document-attestation information only; nothing in the screened categories.
GSC/Bing live query data: PARKED (websites login unavailable) — this pass used keyword/competitor
research instead, stated honestly. Rank #1 is the aim, never promised.

## Queries targeted (evidence: competitor pages ranking for them, checked 11 Dec 2026)

| Query family | Who ranks today | Gap closed |
|---|---|---|
| "apostille vs attestation / which do I need" | law-firm & agency explainers (several factually wrong: one claims Pakistan is not a Hague member, one claims Saudi is not, one implies UAE takes apostilles) | New `/apostille-vs-attestation/` — comparison table, objection exception, live pair checker embedded |
| "HEC degree attestation online apply fee" | pakera.pk, janopk, iubfun, academiamag how-to pages | New `/hec-attestation-online/` — portal steps in true order, fee counting, preset live builder, HowTo+FAQ schema |
| "MOFA apostille online Pakistan fee portal" | pakera.pk, tcstrack, janopk | New `/mofa-apostille-online/` — portal-attestation.mofa.gov.pk steps, 27 Jul / 12 Oct 2026 changes, fee-band table, preset builder, HowTo+FAQ |
| "attestation cost / total fee calculator Pakistan" | agency bundled-price pages (opaque); easyattestation fee tables | New `/attestation-cost-calculator/` — interactive published-fees-only calculator, embassy fee named excluded, never estimated |
| "IBCC attestation online apply matric fee" | pakera.pk, janopk, webstudy.pk | `/ibcc-chain/` enhanced: apply-online steps (attest.ibcc.edu.pk), photocopy/express fees attributed + dated, FAQ+HowTo |
| "marriage certificate attestation UAE family visa" | zahidlaw, harrisandcharms, agency pages | `/pakistan-personal-documents/` gained a dedicated UAE spouse/family-visa section + preset builder link |
| "degree attestation Pakistan for UAE / Saudi Arabia" | blog.wego, falishamanpower, iubfun, islamicmanpower (PKR 32,000 bundled) | Existing chain pages + FAQ schema; home preset chips one-tap these exact routes |
| "is UAE Hague apostille country" | lucent-legal, swlt.ae, inchub.ae | FAQ on `/hague-checker/` + `/apostille-vs-attestation/` |
| "MOFA attestation fee free / general attestation" | rasmi.pk, janopk | FAQ on `/pakistan-fees-and-times/` |

Facts re-verified 11 Dec 2026 against the ranking sources above (which cite MOFA/HEC/IBCC/HCCH
primary material): HEC Rs 3,000/doc, IBCC Rs 1,200, MOFA apostille Rs 3,000/4,500/12,000 since
8 Jul 2024, online registration compulsory 27 Jul 2026, Digital Attestation e-Certificates
12 Oct 2026, portal names. IBCC photocopy (Rs 600) / express (Rs 3,000) fees are attributed
on-page as reported from IBCC's published table in Nov 2026 with a confirm-on-portal caveat.

## Features added / enhanced
1. **Attestation cost calculator** (`attestationCost` pure logic, unit-tested): route-aware
   (apostille vs embassy chain), per-line published fees, counts clamped 0–20, embassy fee
   always named excluded.
2. **Preset chain chips** on the home builder (6 popular routes incl. the Germany exception).
3. **Preset live builder** embedded on HEC + MOFA pages (`window.PC_PRESET`, share-link params
   still win over preset, preset wins over saved selection).
4. **Readiness check** on `/rejection-reasons/` — 8 tick-boxes, live verdict, nothing uploaded.
5. **Coverage expansion** (8 Dec deferral #1, partly closed): destinations +Austria, Czech
   Republic, Denmark, Finland, Greece, Poland (the remaining Pakistan-objectors — all route
   embassy via the existing pair-exception layer), +France, +Türkiye; origins +Germany,
   +Netherlands. 9 × 16 × 28 = **4,032 combinations** (was 2,520).

## SEO fixes
- All 13 long titles trimmed to query-led ≤ ~65 chars, keywords kept; new pages same standard.
- FAQ schema + visible FAQ blocks added to 7 existing pages (degree, personal, IBCC, Hague
  checker, Saudi, fees, UAE digital) — previously home only. HowTo schema on HEC/MOFA/IBCC.
- `site.webmanifest` generated + linked (icons already existed); `og:locale` added.
- `tool.js` now `defer` on every page (was parser-blocking mid-page).
- Nav gained Cost calculator; footer + home cards link all 4 new pages; related-pages internal
  linking covers new pages automatically; sitemap exact at 18 URLs, lastmod = build date.
- Descriptions already ≤160 chars (8 Dec pass) — new pages held to the same; seo test asserts it.

## Verification (own-result + stranger, headless Chromium, local build)
- Preset chip PK→Germany: embassy route, objection banner, German verification step, Rs 3,000;
  downloaded checklist text matches preview (same step + same total).
- Calculator: preset degree+transcript apostille = Rs 12,000; switch to embassy route =
  Rs 6,000 with embassy fee named excluded; +2 IBCC = Rs 8,400.
- HEC page preset builder renders PK degree → Saudi apostille route; pair checker PK→Austria
  = embassy (objection); readiness 0/8 → all ticked = ready verdict.
- Mobile 390px: zero horizontal overflow on home, calculator, HEC, apostille-vs, rejection.
- Tests: logic sweep PASS (4,032 combos, 0 errors, incl. 12 new pair assertions);
  cost-share PASS (43 assertions + 4,032 share round-trips, incl. 7 calculator assertions);
  seo PASS (231 assertions over 18 pages).

## Commit / live / IndexNow
- Commit: see git log (this file committed with the build). Pushed to origin master,
  `ls-remote` verified; live pages verified 200 with new content after deploy.
- IndexNow: changed + new URLs submitted (result recorded in the lane report).

## Deferrals (honest, ranked)
1. Competent-authority directory (per-country Hague authorities) — still needs authority-by-
   authority HCCH verification before publishing.
2. Per-step times beyond HEC's applicant-reported range — no published source, never estimated.
3. German verification fee/timing — unpublished by the mission, left unpublished.
4. Live GSC query data — parked until the websites-account login is available; re-run this
   pass against real queries then.

## Top 5 how-to queries for the tutorial-video lane
1. How to apply for HEC degree attestation online (eservices.hec.gov.pk, step by step)
2. How to get a MOFA apostille online in Pakistan (portal registration to e-Certificate)
3. How to attest a Pakistani degree for the UAE (HEC → MOFA → UAE digital attestation)
4. Apostille vs attestation — which one do you need for your country?
5. How to apply for IBCC attestation online for matric and inter certificates
