/* PaperChain Wave C tests: chain cost total + chain share link.
   Run: node tests/cost-share.test.mjs */
import { createRequire } from "node:module";
import assert from "node:assert";
const require = createRequire(import.meta.url);
const PC = require("../assets/js/tool.js");

let n = 0;
const ok = (cond, msg) => { assert.ok(cond, msg); n++; };

/* 1 — Seeded chain total equals the hand-summed published fees.
   Pakistan degree → Germany (apostille route): university step publishes no
   fee; HEC publishes Rs 3,000; MOFA apostille publishes Rs 3,000.
   Hand sum: 3,000 + 3,000 = Rs 6,000. */
{
  const r = PC.buildChain("degree", "pakistan", "germany");
  const c = PC.chainCost(r);
  ok(c.totals.length === 1 && c.totals[0].currency === "Rs", "single Rs total");
  ok(c.totals[0].amount === 3000 + 3000, "total equals hand-summed published fees (Rs 6,000)");
  ok(PC.costLines(c)[0] === "Published fees total: Rs 6,000 (total of published fees only)", "total line wording + label");
}

/* MOFA apostille fee varies by document type — each published figure sums as-is. */
{
  ok(PC.chainCost(PC.buildChain("poa", "pakistan", "germany")).totals[0].amount === 4500, "POA chain total Rs 4,500");
  ok(PC.chainCost(PC.buildChain("commercial", "pakistan", "germany")).totals[0].amount === 12000, "commercial chain total Rs 12,000");
}

/* 2 — A chain with an unpublished-fee step excludes it and labels the total.
   Pakistan school certificate → UAE: board step no fee; IBCC Rs 1,200;
   MOFA general attestation publishes "no fee" (Rs 0, published);
   UAE digital attestation publishes NO fee → excluded + listed. */
{
  const r = PC.buildChain("school", "pakistan", "uae");
  const c = PC.chainCost(r);
  ok(c.totals.length === 1 && c.totals[0].amount === 1200, "total is IBCC Rs 1,200 only");
  ok(c.unpublished.length === 2, "board + UAE digital steps unpublished");
  ok(c.unpublished.some((t) => t.indexOf("UAE digital attestation") === 0), "UAE step listed as unpublished");
  const lines = PC.costLines(c);
  ok(lines[0] === "Published fees total: Rs 1,200 (total of published fees only)", "labelled total of published fees only");
  ok(lines.some((l) => l.indexOf("Fee not published: UAE digital attestation") === 0 && l.indexOf("excluded from the total") > 0),
    "unpublished step line says fee not published + excluded");
  const mofa = c.published.find((p) => p.title === "MOFA general attestation");
  ok(mofa && mofa.amount === 0, "MOFA 'charges no fee' counts as published Rs 0");
}

/* Example chain (degree, Pakistan → UAE): HEC 3,000 + MOFA no-fee 0 = Rs 3,000. */
{
  const c = PC.chainCost(PC.buildChain("degree", "pakistan", "uae"));
  ok(c.totals[0].amount === 3000, "example chain total Rs 3,000");
}

/* 3 — Mixed-currency chain: per-currency subtotals, no converted figure. */
{
  const synthetic = { steps: [
    ["Step A", "Fee: Rs 3,000 per document."],
    ["Step B", "Fee: $ 40 per document."],
    ["Step C", "Published fee: € 25."],
    ["Step D", "Bring the original document; nothing about money here."]
  ] };
  const c = PC.chainCost(synthetic);
  ok(c.totals.length === 3, "three currency subtotals");
  const byCur = Object.fromEntries(c.totals.map((t) => [t.currency, t.amount]));
  ok(byCur["Rs"] === 3000 && byCur["$"] === 40 && byCur["€"] === 25, "subtotals per currency, unconverted");
  const line = PC.costLines(c)[0];
  ok(line.indexOf("Rs 3,000") >= 0 && line.indexOf("$ 40") >= 0 && line.indexOf("€ 25") >= 0, "line shows all subtotals");
  ok(line.indexOf("by currency") >= 0 && line.indexOf("never converted") >= 0, "line states per-currency, never converted");
  ok(c.unpublished.length === 1 && c.unpublished[0] === "Step D", "fee-less step excluded");
}

/* No step publishes a fee → honest no-total line, nothing invented.
   India degree → UAE: state step, foreign-ministry step, embassy step and
   UAE MoFA step publish no fee in the data. */
{
  const c = PC.chainCost(PC.buildChain("degree", "india", "uae"));
  ok(c.totals.length === 0, "no totals when nothing is published");
  ok(PC.costLines(c)[0].indexOf("no step in this chain publishes a fee") >= 0, "honest no-total line");
}

/* 4 — Share link round-trips to the identical chain steps (all 2,520 combos). */
{
  let trips = 0;
  for (const doc of Object.keys(PC.DOCS)) {
    for (const from of PC.FROM) {
      for (const to of PC.TO) {
        const url = PC.chainShareUrl(doc, from, to, "https://paperchain.pages.dev/");
        const parsed = PC.parseChainParams(url.slice(url.indexOf("?")));
        assert.deepStrictEqual(parsed, { doc, from, to });
        const a = PC.buildChain(doc, from, to), b = PC.buildChain(parsed.doc, parsed.from, parsed.to);
        assert.strictEqual(JSON.stringify(b.steps), JSON.stringify(a.steps));
        assert.strictEqual(b.route, a.route);
        trips++;
      }
    }
  }
  ok(trips === 2520, "share round-trip over all 2,520 combinations");
  ok(PC.parseChainParams("?doc=nope&from=pakistan&to=uae") === null, "invalid doc rejected");
  ok(PC.parseChainParams("?doc=degree&from=pakistan") === null, "missing param rejected");
  ok(PC.parseChainParams("") === null && PC.parseChainParams(null) === null, "empty rejected");
  ok(PC.chainShareUrl("degree", "pakistan", "uae") === "https://paperchain.pages.dev/?doc=degree&from=pakistan&to=uae", "share URL shape");
  /* The link encodes route only: no progress-shaped params exist in it. */
  ok(!/[&?](done|progress|steps|tick)=/.test(PC.chainShareUrl("degree", "pakistan", "uae")), "no progress in share link");
}

/* 5 — The downloadable checklist carries the same cost total + caveat. */
{
  const txt = PC.chainToText("degree", "pakistan", "germany", PC.buildChain("degree", "pakistan", "germany"));
  ok(txt.indexOf("Published fees total: Rs 6,000 (total of published fees only)") >= 0, "checklist shows the cost total");
  ok(txt.indexOf("always confirm the current fee on the official portal before you pay") >= 0, "checklist keeps the official-portal caveat");
  const txt2 = PC.chainToText("school", "pakistan", "uae", PC.buildChain("school", "pakistan", "uae"));
  ok(txt2.indexOf("Fee not published: UAE digital attestation") >= 0, "checklist lists unpublished-fee step");
}

console.log(`cost-share tests: PASS (${n} assertions + 2,520 round-trips)`);
