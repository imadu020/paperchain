/* PaperChain headless logic sweep: every document × issuing country ×
   destination combination (9 × 14 × 20 = 2,520) must build a valid chain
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

console.log(`combinations: ${combos}, errors: ${errors}`);
if (combos !== 2520) { console.error(`expected 2520 combinations, got ${combos}`); process.exit(1); }
if (errors !== 0) process.exit(1);
console.log("logic sweep: PASS (2,520 combinations, 0 errors)");
