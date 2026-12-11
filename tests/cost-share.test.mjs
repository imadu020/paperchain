/* PaperChain Wave C tests: chain cost total + chain share link.
   Run: node tests/cost-share.test.mjs */
import { createRequire } from "node:module";
import assert from "node:assert";
const require = createRequire(import.meta.url);
const PC = require("../assets/js/tool.js");

let n = 0;
const ok = (cond, msg) => { assert.ok(cond, msg); n++; };

/* 1 — Pakistan degree → Germany: CORRECTED (Phase 2 objection fix).
   Germany objected to Pakistan's accession, so this pair is an EMBASSY
   route, never apostille: HEC Rs 3,000 + MOFA general attestation
   published Rs 0; the German verification step publishes no fee and is
   excluded. Hand sum: 3,000 + 0 = Rs 3,000 (was wrongly Rs 6,000 via a
   MOFA apostille step that has no effect in Germany). */
{
  const r = PC.buildChain("degree", "pakistan", "germany");
  ok(r.route === "embassy", "PK->DE route is embassy, never apostille");
  const c = PC.chainCost(r);
  ok(c.totals.length === 1 && c.totals[0].currency === "Rs", "single Rs total");
  ok(c.totals[0].amount === 3000, "PK->DE total equals Rs 3,000 (HEC 3,000 + MOFA general attestation Rs 0)");
  ok(PC.costLines(c)[0] === "Published fees total: Rs 3,000 (total of published fees only)", "total line wording + label");
  ok(PC.buildChain("degree", "pakistan", "netherlands").route === "embassy", "PK->NL route is embassy");
}

/* MOFA apostille fee varies by document type — each published figure sums as-is.
   (Tested via Italy, a true apostille destination for Pakistan.) */
{
  ok(PC.chainCost(PC.buildChain("poa", "pakistan", "italy")).totals[0].amount === 4500, "POA chain total Rs 4,500");
  ok(PC.chainCost(PC.buildChain("commercial", "pakistan", "italy")).totals[0].amount === 12000, "commercial chain total Rs 12,000");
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

/* 4 — Share link round-trips to the identical chain steps (all 4,032 combos). */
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
  ok(trips === 4032, "share round-trip over all 4,032 combinations");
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
  ok(txt.indexOf("Published fees total: Rs 3,000 (total of published fees only)") >= 0, "checklist shows the corrected PK->DE cost total (Rs 3,000)");
  ok(txt.indexOf("always confirm the current fee on the official portal before you pay") >= 0, "checklist keeps the official-portal caveat");
  const txt2 = PC.chainToText("school", "pakistan", "uae", PC.buildChain("school", "pakistan", "uae"));
  ok(txt2.indexOf("Fee not published: UAE digital attestation") >= 0, "checklist lists unpublished-fee step");
}

/* 6 — Multi-document basket (Phase 2): per-document fees multiply by count. */
{
  const r3 = PC.buildChain("degree", "pakistan", "uae");
  const c3 = PC.chainCost(r3, 3);
  ok(c3.totals[0].amount === 9000, "degree PK->UAE x3 = Rs 9,000");
  ok(PC.costLines(c3)[0] === "Published fees total: Rs 9,000 (total of published fees only — Rs 3,000 per document × 3 documents)", "x3 cost line wording");
  const txt3 = PC.chainToText("degree", "pakistan", "uae", r3, 3);
  ok(txt3.indexOf("3 documents") >= 0 && txt3.indexOf("Published fees total: Rs 9,000") >= 0, "checklist carries count + same total");
  const c2 = PC.chainCost(PC.buildChain("school", "pakistan", "qatar"), 2);
  ok(c2.totals[0].amount === 2400, "school PK->Qatar x2 = Rs 2,400");
  /* count=1 is byte-identical to the pre-basket outputs */
  const r1 = PC.buildChain("degree", "pakistan", "uae");
  ok(JSON.stringify(PC.costLines(PC.chainCost(r1, 1))) === JSON.stringify(PC.costLines(PC.chainCost(r1))), "count=1 costLines identical");
  ok(PC.chainToText("degree", "pakistan", "uae", r1, 1) === PC.chainToText("degree", "pakistan", "uae", r1), "count=1 checklist identical");
}

/* 7 — Attestation cost calculator (11 Dec): published fees only. */
{
  const c = PC.attestationCost({ hec: 2, apostillePersonal: 2 });
  ok(c.total === 12000, "degree+transcript HEC+apostille = Rs 12,000");
  const g = PC.attestationCost({ route: "general", hec: 1, ibcc: 2, mofaGeneral: 3 });
  ok(g.total === 3000 + 2400, "general route: MOFA Rs 0, embassy excluded");
  ok(g.excluded.some((x) => /Embassy/.test(x)), "embassy fee named excluded");
  ok(PC.attestationCost({ hec: 99 }).lines[0].count === 20, "counts clamp at 20");
  ok(PC.attestationCost({ hec: -3, apostilleLegal: 1 }).total === 4500, "negative counts clamp at 0; legal band Rs 4,500");
  ok(PC.attestationCost({ apostilleCommercial: 1 }).total === 12000, "commercial band Rs 12,000");
  ok(PC.attestationCost({}).total === 0, "empty calculator totals zero, never invents");
}

console.log(`cost-share tests: PASS (${n} assertions + 4,032 round-trips)`);
