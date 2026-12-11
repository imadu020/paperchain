/* PaperChain headless logic sweep: every document × issuing country ×
   destination combination (9 × 16 × 28 = 4,032) must build a valid chain
   with zero errors. Run: node tests/logic.test.mjs */
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const PC = require("../assets/js/tool.js");

let combos = 0, errors = 0;
const fail = (msg) => { errors++; if (errors <= 10) console.error("FAIL:", msg); };

for (const doc of Object.keys(PC.DOCS)) {
  for (const from of PC.FROM) {
    for (const to of PC.TO) {
      combos++;
      let r;
      try { r = PC.buildChain(doc, from, to); } catch (e) { fail(`${doc}/${from}/${to} threw ${e.message}`); continue; }
      if (!r) { fail(`${doc}/${from}/${to} returned null`); continue; }
      if (!Array.isArray(r.steps) || r.steps.length === 0) fail(`${doc}/${from}/${to} has no steps`);
      else for (const s of r.steps) {
        if (!Array.isArray(s) || typeof s[0] !== "string" || !s[0] || typeof s[1] !== "string" || !s[1])
          fail(`${doc}/${from}/${to} has a malformed step`);
      }
      if (!r.route || !r.note) fail(`${doc}/${from}/${to} missing route/note`);
      const ps = PC.pairStatus(from, to);
      if (!ps || !ps.kind || !ps.text) fail(`pairStatus ${from}/${to} malformed`);
      /* Cost + share machinery must never throw on any real chain. */
      try {
        const c = PC.chainCost(r);
        if (!c || !Array.isArray(c.totals) || !Array.isArray(c.unpublished)) fail(`${doc}/${from}/${to} cost malformed`);
        for (const t of c.totals) if (!(t.amount >= 0)) fail(`${doc}/${from}/${to} negative total`);
        PC.costLines(c);
        PC.chainToText(doc, from, to, r);
      } catch (e) { fail(`${doc}/${from}/${to} cost/text threw ${e.message}`); }
    }
  }
}

/* Pair-exception assertions (Phase 2, HCCH objections) */
{
  const assertPairs = [
    ["pakistan", "germany", "embassy"], ["pakistan", "netherlands", "embassy"],
    ["india", "china", "embassy"], ["china", "india", "embassy"], ["india", "pakistan", "embassy"],
    ["pakistan", "italy", "apostille"], ["pakistan", "united-kingdom", "apostille"],
    ["pakistan", "austria", "embassy"], ["pakistan", "czech-republic", "embassy"],
    ["pakistan", "denmark", "embassy"], ["pakistan", "finland", "embassy"],
    ["pakistan", "greece", "embassy"], ["pakistan", "poland", "embassy"],
    ["pakistan", "france", "apostille"], ["pakistan", "turkey", "apostille"],
    ["germany", "pakistan", "embassy"], ["netherlands", "pakistan", "embassy"],
    ["germany", "uae", "embassy"], ["netherlands", "united-kingdom", "apostille"],
  ];
  for (const [f, t, want] of assertPairs) {
    const r = PC.buildChain("degree", f, t);
    if (r.route !== want) fail(`pair exception ${f}->${t}: route ${r.route}, want ${want}`);
    const ps = PC.pairStatus(f, t);
    if (want === "embassy" && ps.kind !== "embassy") fail(`pairStatus ${f}->${t} kind ${ps.kind}`);
    if (want === "apostille" && ps.kind !== "apostille") fail(`pairStatus ${f}->${t} kind ${ps.kind}`);
  }
  const de = PC.buildChain("degree", "pakistan", "germany");
  if (!de.steps.some((st) => st[0] === "German verification procedure")) fail("PK->DE missing German verification procedure step");
  if (de.steps.some((st) => /embassy attestation/i.test(st[0]) && st[0] !== "German verification procedure")) fail("PK->DE still uses generic embassy attestation step");
  if (!/objected to Pakistan/.test(de.note)) fail("PK->DE note missing objection reason");
  if (!/does not apply between India and China/.test(PC.buildChain("degree", "india", "china").note)) fail("IN->CN note missing reason");
  if (!/does not apply to India/.test(PC.buildChain("degree", "india", "pakistan").note)) fail("IN->PK note missing reason");
}
console.log(`combinations: ${combos}, errors: ${errors}`);
if (combos !== 4032) { console.error(`expected 4032 combinations, got ${combos}`); process.exit(1); }
if (errors !== 0) process.exit(1);
console.log("logic sweep: PASS (4,032 combinations, 0 errors)");
