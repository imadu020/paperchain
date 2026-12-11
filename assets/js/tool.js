/* PaperChain — attestation chain builder.
   Pure logic (buildChain / pairStatus) is exported for headless tests;
   DOM wiring runs only in the browser. Facts checked 11 Dec 2026 against
   HCCH, MOFA Pakistan, HEC and IBCC published material. */
(function () {
  "use strict";

  /* Hague status re-checked 5 Dec 2026 against the HCCH status table
     (table last updated 30 June 2026, 130 contracting parties). Corrections
     in this pass: Bangladesh is IN FORCE since 30 March 2025; Nigeria and
     Nepal do NOT appear in the table; Viet Nam in force 11 Sep 2026 and
     Algeria 9 Jul 2026 added; Thailand acceded 30 Jun 2026 but is not in
     force until 28 Feb 2027, so it stays false here. */
  var HAGUE = {
    pakistan: true, india: true, "united-states": true, "united-kingdom": true,
    canada: true, philippines: true, bangladesh: true, nepal: false,
    "uae-origin": false, "saudi-arabia": true, nigeria: false, china: true,
    vietnam: true, algeria: true, thailand: false,
    uae: false, qatar: false, kuwait: false, oman: true, bahrain: true,
    germany: true, australia: true, italy: true, spain: true, netherlands: true,
    austria: true, "czech-republic": true, denmark: true, finland: true,
    greece: true, poland: true, france: true, turkey: true
  };

  var NAMES = {
    pakistan: "Pakistan", india: "India", "united-states": "United States",
    "united-kingdom": "United Kingdom", canada: "Canada", philippines: "Philippines",
    bangladesh: "Bangladesh", nepal: "Nepal", "saudi-arabia": "Saudi Arabia",
    nigeria: "Nigeria", china: "China", vietnam: "Viet Nam", algeria: "Algeria",
    thailand: "Thailand",
    uae: "United Arab Emirates", qatar: "Qatar", kuwait: "Kuwait", oman: "Oman",
    bahrain: "Bahrain", germany: "Germany", australia: "Australia",
    italy: "Italy", spain: "Spain", netherlands: "Netherlands",
    austria: "Austria", "czech-republic": "Czech Republic", denmark: "Denmark",
    finland: "Finland", greece: "Greece", poland: "Poland", france: "France",
    turkey: "Türkiye"
  };

  /* Pair exceptions (HCCH status table): even where both states are Hague
     parties, the Convention does NOT operate between certain pairs.
     Austria, Czech Republic, Denmark, Finland, Germany, Greece, Netherlands
     and Poland objected to Pakistan's accession (objections lodged
     Oct 2022–Jan 2023), so it does not operate between Pakistan and any of
     them. It also does not apply between India and China, and Pakistan has
     declared it does not apply to India. Checked symmetrically. */
  var PAIR_EXCEPTIONS = {};
  ["austria", "czech-republic", "denmark", "finland", "germany", "greece", "netherlands", "poland"].forEach(function (c) {
    PAIR_EXCEPTIONS["pakistan|" + c] = "objection";
    PAIR_EXCEPTIONS[c + "|pakistan"] = "objection";
  });
  PAIR_EXCEPTIONS["india|china"] = "india-china";
  PAIR_EXCEPTIONS["china|india"] = "india-china";
  PAIR_EXCEPTIONS["india|pakistan"] = "india-pakistan";
  PAIR_EXCEPTIONS["pakistan|india"] = "india-pakistan";

  function pairException(from, to) {
    var kind = PAIR_EXCEPTIONS[from + "|" + to];
    if (!kind) return null;
    if (kind === "objection") {
      var other = from === "pakistan" ? NAMES[to] : NAMES[from];
      return other + " objected to Pakistan's accession to the Hague Apostille Convention (recorded by the HCCH), so the Convention does not operate between them and an apostille has no effect there — the full embassy chain applies.";
    }
    if (kind === "india-china") return "The Convention does not apply between India and China (recorded by the HCCH), so an apostille has no effect for this pair — the full embassy chain applies.";
    if (kind === "india-pakistan") return "Pakistan has declared the Convention does not apply to India, so an apostille has no effect for this pair — the full embassy chain applies.";
    return null;
  }

  var FROM = ["pakistan", "india", "united-states", "united-kingdom", "canada",
    "philippines", "bangladesh", "nepal", "saudi-arabia", "nigeria", "china",
    "vietnam", "algeria", "thailand", "germany", "netherlands"];
  var TO = ["uae", "qatar", "kuwait", "saudi-arabia", "oman", "bahrain",
    "united-kingdom", "united-states", "germany", "canada", "australia",
    "china", "italy", "spain", "netherlands", "france", "turkey",
    "austria", "czech-republic", "denmark", "finland", "greece", "poland",
    "pakistan", "bangladesh", "vietnam", "algeria", "thailand"];

  var DOCS = {
    degree: "Degree or transcript (university)",
    school: "Matric / intermediate certificate",
    birth: "Birth certificate",
    marriage: "Marriage certificate",
    frc: "Family Registration Certificate (FRC)",
    police: "Police character certificate",
    poa: "Power of attorney / affidavit",
    commercial: "Commercial / company document",
    invoice: "Commercial invoice / certificate of origin"
  };

  function preSteps(from, doc) {
    if (from === "pakistan") {
      switch (doc) {
        case "degree": return [
          ["Your university verifies your record", "HEC sends your attestation application to the university that issued the degree. Nothing moves until the university confirms your record — a slow university is the most common delay."],
          ["HEC e-attestation", "Apply on HEC's e-services portal. Fee: Rs 3,000 per document — a degree and its transcript are two documents. HEC now issues a digital e-attestation; there are no originals to post."]];
        case "school": return [
          ["Your board verifies the certificate", "IBCC sends the certificate to the board that issued it for verification before it attests anything."],
          ["IBCC attestation", "Apply on the IBCC attestation portal. Published fee: Rs 1,200 per original certificate."]];
        case "birth": return [
          ["Hold the computerised certificate", "You need the computerised birth certificate issued through the Union Council / NADRA record. The old manual certificate is one of the most common rejection reasons at the foreign-ministry step."]];
        case "marriage": return [
          ["Hold the computerised marriage certificate", "For foreign use you normally need the NADRA computerised Marriage Registration Certificate from the Union Council — the Nikah Nama alone is usually not accepted abroad."]];
        case "frc": return [
          ["Get the FRC from NADRA first", "NADRA issues the Family Registration Certificate from its own database record — by birth, by marriage, by adoption, or a combined certificate — through the Pak ID app or a NADRA centre. A family member who is missing from the NADRA record cannot appear on the FRC, so correct the record first; the FRC itself is the document MOFA then attests."]];
        case "invoice": return [
          ["Chamber of Commerce countersignature first", "MOFA Pakistan's own attestation SOPs require commercial and business documents to be signed by the company executives and countersigned by the local Chamber of Commerce & Industry, and licences of manufacture, invoices and certificates of origin are attested or issued by the concerned chamber. MOFA will not take the document before that step."]];
        case "police": return [
          ["Get the police character certificate", "Issued by your district police; many districts run it through the provincial police online portal or a Khidmat centre. It usually carries a short validity (often around six months), so get it late in your chain, not first."]];
        case "poa": return [
          ["Execute it the way the destination accepts", "A power of attorney for use abroad is normally signed before a notary or before the destination country's embassy, depending on that country's rule. Check which one your destination wants before you sign — the wrong one has to be redone."]];
        default: return [
          ["Issuing body first", "Commercial papers start with the body that issued or endorses them (for example your chamber of commerce). The foreign ministry cannot attest a document the issuer has not confirmed."]];
      }
    }
    if (from === "india") {
      if (doc === "degree" || doc === "school") return [
        ["State attestation first", "Education documents are attested first by your state's HRD / education authority (some states use the Home Department) before the national MEA step."]];
      return [
        ["State Home Department first", "Personal documents are attested by your state's Home Department before the national MEA step."]];
    }
    if (from === "united-states") return [
      ["State step first", "Most US documents are handled by the Secretary of State of the state that issued them. Federal documents go to the US Department of State instead."]];
    if (from === "united-kingdom") return [
      ["No pre-step for most documents", "The FCDO Legalisation Office is the single national step. You need the original document or a certified copy — a plain photocopy is refused."]];
    if (from === "canada") return [
      ["Competent authority first", "Since Canada joined the Hague Convention (in force 11 January 2024), documents go to Global Affairs Canada or a provincial competent authority (for example Ontario, British Columbia or Alberta), depending on the document."]];
    if (from === "philippines") {
      if (doc === "degree" || doc === "school") return [
        ["School certification first", "School records usually need certification from CHED or DepEd before the DFA step."]];
      return [["DFA is the national authority", "Civil documents come from the PSA; the DFA handles the national legalisation step."]];
    }
    return [
      ["Issuer verification first", "The office that issued the document confirms it before any foreign-ministry step. A foreign ministry cannot attest a document the issuer has not verified."]];
  }

  function apostilleStep(from, doc) {
    if (from === "pakistan") {
      var fee = (doc === "commercial" || doc === "invoice") ? "Rs 12,000" : (doc === "poa" ? "Rs 4,500" : "Rs 3,000");
      return ["MOFA apostille — the last step",
        "Register first on MOFA's apostille portal (online registration has been compulsory since 27 July 2026), submit the application, pay the fee — " + fee + " per document for this document type — and complete the process at your chosen MOFA office or through the digital system. Since 12 October 2026 MOFA runs a Digital Attestation System that emails an e-Certificate for most cases."];
    }
    if (from === "india") return ["MEA apostille — the last step", "The Ministry of External Affairs issues the apostille through its authorised outsourced agencies. No embassy step follows."];
    if (from === "united-states") return ["Apostille — the last step", "The Secretary of State (or the US Department of State for federal documents) issues the apostille. No embassy step follows."];
    if (from === "united-kingdom") return ["FCDO apostille — the last step", "The FCDO Legalisation Office issues the apostille, by post or through a legalisation provider. No embassy step follows."];
    if (from === "canada") return ["Apostille — the last step", "Global Affairs Canada or your provincial competent authority issues the apostille. No embassy step follows."];
    return ["Apostille — the last step", "Your country's Hague competent authority issues a single apostille certificate. No embassy step follows — the document is accepted as it stands in the destination country."];
  }

  function embassySteps(from, to, doc) {
    var steps = [];
    if (from === "pakistan") {
      steps.push(["MOFA general attestation",
        "MOFA attests the document itself (this is ordinary attestation, not the apostille). MOFA charges no fee for ordinary attestation itself; since 12 October 2026 the Digital Attestation System issues e-Certificates for most cases."]);
    } else {
      steps.push(["Foreign ministry attestation",
        "Your own foreign ministry attests the document. This stamp is what the destination's embassy will build on — the embassy will not touch the document without it."]);
    }
    if (to === "uae" && from === "pakistan") {
      if (doc === "invoice") {
        steps.push(["eDAS 2.0 — not the embassy attestation service",
          "The UAE Embassy in Islamabad does not attest commercial invoices or certificates of origin. The UAE Ministry of Foreign Affairs directs those documents to its eDAS 2.0 service on the UAE MoFA website instead (UAE MoFA's own attestation page for Islamabad, checked 5 December 2026)."]);
      } else {
        steps.push(["UAE digital attestation — embassy + UAE MoFA in one application",
          "You no longer queue at the embassy counter. Apply on the UAE MoFA website with a UAE Pass login, select Pakistan as the country of issuance, fill in the application and pay. A MoFA-approved service provider arranges collection of your ORIGINAL documents within 24 hours of a successful submission, and you receive the digitally attested document by email — certified by both the UAE Embassy in Islamabad and the UAE Ministry of Foreign Affairs. UAE MoFA states most requests complete within 2–3 business days, with originals returned by courier within 24–48 hours of release (48–72 hours for remote areas). 'Digital' describes the certificate, not the paper: the original physical document is still required, and a laminated document cannot be attested."]);
      }
      return steps;
    }
    if (from === "pakistan" && to === "germany") {
      steps.push(["German verification procedure",
        "German missions do not legalise Pakistani documents in the normal embassy-attestation way. After MOFA general attestation, the German embassy arranges verification of the document's authenticity through its own procedure. Follow the embassy's current instructions for that verification procedure; its fee is not published."]);
      return steps;
    }
    steps.push([NAMES[to] + " embassy attestation",
      "The " + NAMES[to] + " embassy or consulate in " + NAMES[from] + " adds its attestation. Embassy fees and appointment rules change often and differ by document — check the embassy's own current fee list before you go; do not trust an agent's figure."]);
    if (to === "uae") steps.push(["UAE MoFA attestation on arrival",
      "When the document is used officially inside the UAE, the UAE Ministry of Foreign Affairs adds its own attestation as the final step. Employers and authorities usually arrange or direct this after you arrive."]);
    else steps.push(["Destination foreign ministry may add its own stamp",
      "When the document is used officially in " + NAMES[to] + ", its foreign ministry may add a final attestation of its own. The authority asking for the document will tell you if this step is needed."]);
    return steps;
  }

  function buildChain(doc, from, to) {
    if (!DOCS[doc] || !NAMES[from] || !NAMES[to]) return null;
    if (from === to || (from === "saudi-arabia" && to === "saudi-arabia")) {
      return { route: "same", steps: [[
        "No legalisation chain",
        "A document used in the country that issued it normally needs no attestation chain at all. If an office inside " + NAMES[to] + " asked you for 'attestation', it usually means verification by the issuing authority — ask them exactly which stamp they want before paying anyone."]],
        note: "Same-country use." };
    }
    var steps = preSteps(from, doc);
    var exc = pairException(from, to);
    if (exc) {
      steps = steps.concat(embassySteps(from, to, doc));
      return { route: "embassy", steps: steps, note: exc };
    }
    var fromHague = !!HAGUE[from], toHague = !!HAGUE[to];
    if (fromHague && toHague) {
      steps.push(apostilleStep(from, doc));
      return { route: "apostille", steps: steps,
        note: "Both " + NAMES[from] + " and " + NAMES[to] + " are Hague Apostille countries, so one apostille replaces the whole embassy chain." };
    }
    var chain = embassySteps(from, to, doc);
    steps = steps.concat(chain);
    var note;
    if (!toHague) note = NAMES[to] + " is not a Hague Apostille country, so the apostille does not work there — the full embassy chain applies.";
    else note = NAMES[from] + " is not a Hague Apostille country, so it cannot issue an apostille — the full embassy chain applies even though " + NAMES[to] + " accepts apostilles from other countries.";
    return { route: "embassy", steps: steps, note: note };
  }

  function pairStatus(from, to) {
    if (!NAMES[from] || !NAMES[to]) return null;
    if (from === to) return { kind: "same", text: "Same country — no legalisation chain is normally needed." };
    var exc = pairException(from, to);
    if (exc) return { kind: "embassy", text: NAMES[from] + " → " + NAMES[to] + ": full embassy chain. " + exc };
    if (HAGUE[from] && HAGUE[to]) return { kind: "apostille", text: NAMES[from] + " → " + NAMES[to] + ": apostille route. Both countries are Hague parties, so a single apostille from " + NAMES[from] + " is accepted in " + NAMES[to] + " with no embassy step." };
    if (!HAGUE[to]) return { kind: "embassy", text: NAMES[from] + " → " + NAMES[to] + ": full embassy chain. " + NAMES[to] + " is not a Hague party, so documents need foreign-ministry attestation plus " + NAMES[to] + " embassy attestation." };
    return { kind: "embassy", text: NAMES[from] + " → " + NAMES[to] + ": full embassy chain. " + NAMES[from] + " is not a Hague party, so it cannot issue an apostille even though " + NAMES[to] + " accepts them." };
  }

  /* ---- Chain cost total (Wave C) ----
     Sums ONLY the fees a step itself publishes in its own text. A step whose
     text names no fee is "fee not published": it is listed as such and
     EXCLUDED from the total — a missing fee is never estimated. Fees are
     summed per currency only; currencies are never converted or combined
     (the site holds no exchange rates). */
  function stepFee(step) {
    var text = (step && step[1]) || "";
    var m = text.match(/(Rs|AED|USD|EUR|GBP|\$|€|£)\s*([\d,]+(?:\.\d+)?)/);
    if (m) return { currency: m[1], amount: parseFloat(m[2].replace(/,/g, "")) };
    /* The one step that publishes "no fee" is MOFA Pakistan general
       attestation — a published fee of Rs 0. */
    if (/charges no fee/i.test(text)) return { currency: "Rs", amount: 0 };
    return null;
  }

  function chainCost(r, count) {
    count = (typeof count === "number" && count >= 1) ? Math.floor(count) : 1;
    var totals = [], published = [], unpublished = [];
    ((r && r.steps) || []).forEach(function (s) {
      var f = stepFee(s);
      if (!f) { unpublished.push(s[0]); return; }
      published.push({ title: s[0], currency: f.currency, amount: f.amount * count });
      var slot = null;
      totals.forEach(function (t) { if (t.currency === f.currency) slot = t; });
      if (!slot) { slot = { currency: f.currency, amount: 0 }; totals.push(slot); }
      slot.amount += f.amount * count;
    });
    return { totals: totals, published: published, unpublished: unpublished, count: count };
  }

  function formatFee(currency, amount) {
    var fixed = amount % 1 === 0 ? String(amount) : amount.toFixed(2);
    var parts = fixed.split(".");
    parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, ",");
    return currency + " " + parts.join(".");
  }

  /* Plain-text cost lines, shared verbatim by the on-page cost box and the
     downloadable checklist so the two can never disagree. */
  function costLines(cost, count) {
    var n = (typeof count === "number" && count >= 1) ? Math.floor(count) : (cost.count || 1);
    var lines = [];
    if (cost.totals.length === 1) {
      if (n > 1) {
        var perDoc = cost.totals[0].amount / n;
        lines.push("Published fees total: " + formatFee(cost.totals[0].currency, cost.totals[0].amount) + " (total of published fees only — " + formatFee(cost.totals[0].currency, perDoc) + " per document × " + n + " documents)");
      } else {
        lines.push("Published fees total: " + formatFee(cost.totals[0].currency, cost.totals[0].amount) + " (total of published fees only)");
      }
    } else if (cost.totals.length > 1) {
      var base = "Published fees total (total of published fees only), by currency: " +
        cost.totals.map(function (t) { return formatFee(t.currency, t.amount); }).join(" · ") +
        " — currencies are never converted or combined.";
      if (n > 1) base += " Totals cover " + n + " documents (" +
        cost.totals.map(function (t) { return formatFee(t.currency, t.amount / n) + " per document"; }).join(" · ") + ").";
      lines.push(base);
    } else {
      lines.push("Published fees total: no step in this chain publishes a fee, so there is no total to show — check each step's official portal for its current fee.");
    }
    cost.unpublished.forEach(function (t) {
      lines.push("Fee not published: " + t + " — excluded from the total.");
    });
    return lines;
  }

  function chainToText(doc, from, to, r, count) {
    var n = (typeof count === "number" && count >= 1) ? Math.floor(count) : 1;
    var lines = ["PaperChain — my attestation chain",
      DOCS[doc] + " · " + NAMES[from] + " → " + NAMES[to] + (n > 1 ? " · " + n + " documents" : ""), "", r.note, ""];
    r.steps.forEach(function (s, i) { lines.push((i + 1) + ". [ ] " + s[0], "   " + s[1], ""); });
    lines.push.apply(lines, costLines(chainCost(r, n)));
    lines.push("", "Take with you at every step: the original document, your CNIC/passport and a copy, and the receipt or printout from the previous step. Names must match across your ID and your document.",
      "", "Information, not legal advice. Fees and rules checked 11 December 2026 against MOFA, HEC, IBCC and HCCH published material — always confirm the current fee on the official portal before you pay.",
      "Built free at https://paperchain.pages.dev/");
    return lines.join("\n");
  }

  /* ---- Chain share link (Wave C) ----
     Encodes document / issuing country / destination ONLY. The visitor's
     ticked progress is personal, lives in localStorage, and is never put
     in the link — opening a link rebuilds the identical route, unticked. */
  function encodeChainParams(doc, from, to) {
    if (!DOCS[doc] || !NAMES[from] || !NAMES[to]) return null;
    return "doc=" + encodeURIComponent(doc) + "&from=" + encodeURIComponent(from) + "&to=" + encodeURIComponent(to);
  }

  function parseChainParams(search) {
    if (!search) return null;
    var params = {};
    String(search).replace(/^\?/, "").split("&").forEach(function (pair) {
      var kv = pair.split("=");
      if (kv.length !== 2) return;
      try { params[decodeURIComponent(kv[0])] = decodeURIComponent(kv[1].replace(/\+/g, " ")); } catch (e) {}
    });
    if (!DOCS[params.doc] || !NAMES[params.from] || !NAMES[params.to]) return null;
    return { doc: params.doc, from: params.from, to: params.to };
  }

  function chainShareUrl(doc, from, to, base) {
    var q = encodeChainParams(doc, from, to);
    if (!q) return null;
    return (base || "https://paperchain.pages.dev/") + "?" + q;
  }

  /* ---- Attestation cost calculator (Pakistan published fees only) ----
     Sums ONLY published per-document fees: HEC Rs 3,000, IBCC Rs 1,200,
     MOFA apostille Rs 3,000 / 4,500 / 12,000 by document class. MOFA
     general attestation publishes no fee (Rs 0, revenue stamps aside).
     Embassy fees are not a fixed published figure: never included,
     always named as excluded. Counts are clamped 0-20 per line. */
  var PUBLISHED_FEES = { hec: 3000, ibcc: 1200, apostillePersonal: 3000,
    apostilleLegal: 4500, apostilleCommercial: 12000 };
  function attestationCost(input) {
    input = input || {};
    function n(v) { v = Math.floor(Number(v) || 0); return v < 0 ? 0 : (v > 20 ? 20 : v); }
    var route = input.route === "general" ? "general" : "apostille";
    var lines = [
      { key: "hec", label: "HEC e-attestation", count: n(input.hec), unit: PUBLISHED_FEES.hec },
      { key: "ibcc", label: "IBCC attestation", count: n(input.ibcc), unit: PUBLISHED_FEES.ibcc }
    ];
    if (route === "apostille") {
      lines.push(
        { key: "apostillePersonal", label: "MOFA apostille — personal / educational", count: n(input.apostillePersonal), unit: PUBLISHED_FEES.apostillePersonal },
        { key: "apostilleLegal", label: "MOFA apostille — legal", count: n(input.apostilleLegal), unit: PUBLISHED_FEES.apostilleLegal },
        { key: "apostilleCommercial", label: "MOFA apostille — commercial", count: n(input.apostilleCommercial), unit: PUBLISHED_FEES.apostilleCommercial });
    } else {
      lines.push({ key: "mofaGeneral", label: "MOFA general attestation (no MOFA fee published)", count: n(input.mofaGeneral), unit: 0 });
    }
    var total = 0;
    lines.forEach(function (l) { l.amount = l.count * l.unit; total += l.amount; });
    return { route: route, lines: lines, total: total, currency: "Rs",
      excluded: route === "general"
        ? ["Embassy attestation fee — varies by embassy and document, not a fixed published figure; excluded, never estimated.",
           "Revenue stamps, courier and any agent service charge — excluded."]
        : ["Courier and any agent service charge — excluded. No embassy step follows an apostille."] };
  }

  var api = { attestationCost: attestationCost, PUBLISHED_FEES: PUBLISHED_FEES, buildChain: buildChain, pairStatus: pairStatus, pairException: pairException, HAGUE: HAGUE, NAMES: NAMES, FROM: FROM, TO: TO, DOCS: DOCS,
    stepFee: stepFee, chainCost: chainCost, formatFee: formatFee, costLines: costLines, chainToText: chainToText,
    encodeChainParams: encodeChainParams, parseChainParams: parseChainParams, chainShareUrl: chainShareUrl };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }

  function fillSelect(id, values, labels) {
    var sel = document.getElementById(id);
    if (!sel) return;
    values.forEach(function (v) {
      var o = document.createElement("option");
      o.value = v; o.textContent = labels[v]; sel.appendChild(o);
    });
  }

  /* ---- Saved state (this device only, via localStorage) ---- */
  var LS_SEL = "paperchain.selection", LS_PROG = "paperchain.progress", LS_RECENT = "paperchain.recent";
  var SMARTLINK_URL = "https://araplhn.org/4/401f1bb105238dc8ea97f7902fb964db";
  function lsGet(k, fallback) {
    try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : fallback; }
    catch (e) { return fallback; }
  }
  function lsSet(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function chainKey(doc, from, to) { return doc + "|" + from + "|" + to; }

  function currentCount() {
    var el = document.getElementById("pc-count");
    var v = el ? parseInt(el.value, 10) : 1;
    return (v >= 1 && v <= 10) ? v : 1;
  }

  function downloadChecklist() {
    var doc = document.getElementById("pc-doc").value;
    var from = document.getElementById("pc-from").value;
    var to = document.getElementById("pc-to").value;
    var r = buildChain(doc, from, to);
    if (!r) return;
    var blob = new Blob([chainToText(doc, from, to, r, currentCount())], { type: "text/plain;charset=utf-8" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "paperchain-" + doc + "-" + from + "-to-" + to + ".txt";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 400);
    /* Sponsored link: opens once per session, in a new tab; the download above is never blocked or delayed by it. */
    try {
      if (!sessionStorage.getItem("paperchain.sponsored")) {
        sessionStorage.setItem("paperchain.sponsored", "1");
        window.open(SMARTLINK_URL, "_blank", "noopener");
      }
    } catch (e) {}
  }

  function renderRecent() {
    var box = document.getElementById("pc-recent");
    if (!box) return;
    var recent = lsGet(LS_RECENT, []);
    if (!recent.length) { box.innerHTML = ""; return; }
    var html = '<p class="recent-label">My recent chains <span class="small">(saved on this device only — nothing is uploaded)</span></p><div class="recent-chips">';
    recent.forEach(function (it) {
      html += '<button type="button" class="chip" data-doc="' + it.doc + '" data-from="' + it.from + '" data-to="' + it.to + '">' +
        DOCS[it.doc] + ": " + NAMES[it.from] + " → " + NAMES[it.to] + "</button>";
    });
    html += "</div>";
    box.innerHTML = html;
    box.querySelectorAll(".chip").forEach(function (chip) {
      chip.addEventListener("click", function () {
        suppressPersist = false;
        document.getElementById("pc-doc").value = chip.getAttribute("data-doc");
        document.getElementById("pc-from").value = chip.getAttribute("data-from");
        document.getElementById("pc-to").value = chip.getAttribute("data-to");
        renderChain();
      });
    });
  }

  var suppressPersist = false;
  var recentTimer = null;

  function renderChain() {
    var doc = document.getElementById("pc-doc").value;
    var from = document.getElementById("pc-from").value;
    var to = document.getElementById("pc-to").value;
    var count = currentCount();
    var out = document.getElementById("pc-result");
    var r = buildChain(doc, from, to);
    if (!r) { out.innerHTML = ""; return; }
    var key = chainKey(doc, from, to);
    if (!suppressPersist) {
      lsSet(LS_SEL, { doc: doc, from: from, to: to, count: count });
      if (recentTimer) clearTimeout(recentTimer);
      recentTimer = setTimeout(function () {
        var recent = lsGet(LS_RECENT, []).filter(function (it) { return chainKey(it.doc, it.from, it.to) !== key; });
        recent.unshift({ doc: doc, from: from, to: to });
        lsSet(LS_RECENT, recent.slice(0, 5));
        renderRecent();
      }, 1200);
    } else if (recentTimer) { clearTimeout(recentTimer); recentTimer = null; }
    var done = lsGet(LS_PROG, {})[key] || [];
    var html = '<div class="route-banner route-' + r.route + '">' + r.note + "</div><ol class=\"chain\">";
    r.steps.forEach(function (s, i) {
      html += '<li class="chain-step" style="animation-delay:' + (i * 80) + 'ms"><strong><input type="checkbox" class="chain-check" data-step="' + i + '"' + (done.indexOf(i) >= 0 ? " checked" : "") + ' aria-label="Mark step done"> ' + s[0] + "</strong><span>" + s[1] + "</span></li>";
    });
    html += "</ol>";
    html += '<p class="precheck-line">Before you start: <a href="/rejection-reasons/">the 8 reasons chains get rejected — check yours in two minutes</a></p>';
    var cost = chainCost(r, count);
    var costHtml = '<div class="cost-box">';
    costLines(cost).forEach(function (line, i) {
      costHtml += i === 0 ? '<p class="cost-head"><strong>' + line + "</strong></p>" : '<p class="cost-line">' + line + "</p>";
    });
    costHtml += '<p class="small">The fees above are the published figures named on the steps of this chain, per document. PaperChain gives you the route only — the official portal named on each step is the final word on what you will actually pay.</p></div>';
    html += costHtml;
    var shareUrl = chainShareUrl(doc, from, to, window.location.origin + window.location.pathname);
    if (shareUrl) {
      html += '<p class="share-row no-print"><a class="btn btn-ghost" href="' + shareUrl + '">Share this chain</a> <button type="button" class="btn btn-ghost" id="pc-copy-link">Copy share link</button> <span class="small">The link shares the route only — your ticked progress is personal, stays on this device, and is never in the link.</span></p>';
    }
    html += '<p class="print-row"><button type="button" class="btn print-btn" onclick="window.print()">Print my checklist</button> <button type="button" class="btn dl-btn" id="pc-download">Download checklist (.txt)</button> <span class="small">Your ticks and choices are saved on this device only, so you can come back and pick up where you left off — nothing is uploaded. Downloading also opens a sponsor page in a new tab once per session — your download starts first and is never blocked by it.</span></p>';
    html += '<p class="take-note"><strong>Take with you at every step:</strong> the original document, your CNIC/passport and a copy, and the receipt or printout from the previous step. Names must match across your ID and your document — a spelling mismatch is the single most common reason a chain stalls.</p>';
    html += '<p class="fine-note">Information, not legal advice. Fees and rules checked 11 December 2026 against MOFA, HEC, IBCC and HCCH published material — always confirm the current fee on the official portal before you pay.</p>';
    out.innerHTML = html;
    out.querySelectorAll(".chain-check").forEach(function (cb) {
      cb.addEventListener("change", function () {
        var prog = lsGet(LS_PROG, {});
        var arr = [];
        out.querySelectorAll(".chain-check").forEach(function (c) { if (c.checked) arr.push(parseInt(c.getAttribute("data-step"), 10)); });
        prog[key] = arr;
        lsSet(LS_PROG, prog);
      });
    });
    var dl = document.getElementById("pc-download");
    if (dl) dl.addEventListener("click", downloadChecklist);
    var cp = document.getElementById("pc-copy-link");
    if (cp) cp.addEventListener("click", function () {
      var url = chainShareUrl(document.getElementById("pc-doc").value,
        document.getElementById("pc-from").value,
        document.getElementById("pc-to").value,
        window.location.origin + window.location.pathname);
      if (!url) return;
      function done() {
        cp.textContent = "Link copied ✓";
        setTimeout(function () { cp.textContent = "Copy share link"; }, 2000);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(done, function () { window.prompt("Copy this share link:", url); });
      } else { window.prompt("Copy this share link:", url); }
    });
    renderRecent();
  }

  function renderPair() {
    var from = document.getElementById("pp-from").value;
    var to = document.getElementById("pp-to").value;
    var out = document.getElementById("pp-result");
    var r = pairStatus(from, to);
    if (!r) { out.innerHTML = ""; return; }
    out.innerHTML = '<div class="route-banner route-' + r.kind + '">' + r.text + "</div>";
  }

  document.addEventListener("DOMContentLoaded", function () {
    if (document.getElementById("pc-doc")) {
      fillSelect("pc-doc", Object.keys(DOCS), DOCS);
      fillSelect("pc-from", FROM, NAMES);
      fillSelect("pc-to", TO, NAMES);
      /* A shared link (?doc=&from=&to=) rebuilds that exact chain and wins
         over the saved selection. It carries the route only — no progress. */
      var linked = parseChainParams(window.location.search);
      var savedSel = lsGet(LS_SEL, null);
      var preset = (typeof window !== "undefined" && window.PC_PRESET &&
        DOCS[window.PC_PRESET.doc] && NAMES[window.PC_PRESET.from] && NAMES[window.PC_PRESET.to])
        ? window.PC_PRESET : null;
      var saved = linked || preset || savedSel;
      if (saved) {
        if (DOCS[saved.doc]) document.getElementById("pc-doc").value = saved.doc;
        if (NAMES[saved.from]) document.getElementById("pc-from").value = saved.from;
        if (NAMES[saved.to]) document.getElementById("pc-to").value = saved.to;
      }
      if (!linked && !preset && savedSel && savedSel.count) {
        var countEl = document.getElementById("pc-count");
        if (countEl) countEl.value = String(savedSel.count);
      }
      ["pc-doc", "pc-from", "pc-to", "pc-count"].forEach(function (id) {
        var el = document.getElementById(id);
        if (el) el.addEventListener("change", function () { suppressPersist = false; renderChain(); });
      });
      var ex = document.getElementById("pc-example");
      if (ex) ex.addEventListener("click", function () {
        suppressPersist = true;
        document.getElementById("pc-doc").value = "degree";
        document.getElementById("pc-from").value = "pakistan";
        document.getElementById("pc-to").value = "uae";
        var countEl2 = document.getElementById("pc-count");
        if (countEl2) countEl2.value = "1";
        renderChain();
        document.getElementById("pc-result").scrollIntoView({ behavior: "smooth", block: "nearest" });
      });
      document.querySelectorAll("[data-preset-doc]").forEach(function (chip) {
        chip.addEventListener("click", function () {
          suppressPersist = false;
          document.getElementById("pc-doc").value = chip.getAttribute("data-preset-doc");
          document.getElementById("pc-from").value = chip.getAttribute("data-preset-from");
          document.getElementById("pc-to").value = chip.getAttribute("data-preset-to");
          renderChain();
          document.getElementById("pc-result").scrollIntoView({ behavior: "smooth", block: "nearest" });
        });
      });
      renderChain();
    }
    if (document.getElementById("cc-hec")) {
      var ccIds = { hec: "cc-hec", ibcc: "cc-ibcc", apostillePersonal: "cc-ap-personal",
        apostilleLegal: "cc-ap-legal", apostilleCommercial: "cc-ap-commercial", mofaGeneral: "cc-mofa-general" };
      function renderCost() {
        var input = { route: document.getElementById("cc-route").value };
        Object.keys(ccIds).forEach(function (k) { input[k] = document.getElementById(ccIds[k]).value; });
        var c = attestationCost(input);
        var html = '<div class="cost-box"><p class="cost-head"><strong>Published fees total: ' +
          formatFee("Rs", c.total) + '</strong> <span class="small">(published fees only)</span></p>';
        c.lines.forEach(function (l) {
          if (l.count > 0) html += '<p class="cost-line">' + l.label + ": " + formatFee("Rs", l.unit) +
            " × " + l.count + " = <strong>" + formatFee("Rs", l.amount) + "</strong></p>";
        });
        if (c.total === 0) html += '<p class="cost-line">Add at least one document above and your published-fee total appears here.</p>';
        c.excluded.forEach(function (x) { html += '<p class="cost-line">Not included: ' + x + "</p>"; });
        html += "</div>";
        document.getElementById("cc-result").innerHTML = html;
        var ap = document.getElementById("cc-apostille-fields");
        var gen = document.getElementById("cc-general-fields");
        if (ap) ap.style.display = c.route === "apostille" ? "" : "none";
        if (gen) gen.style.display = c.route === "general" ? "" : "none";
      }
      ["cc-route"].concat(Object.keys(ccIds).map(function (k) { return ccIds[k]; })).forEach(function (id) {
        var el = document.getElementById(id);
        if (el) el.addEventListener("input", renderCost);
        if (el) el.addEventListener("change", renderCost);
      });
      renderCost();
    }
    if (document.getElementById("ready-verdict")) {
      var readyBoxes = document.querySelectorAll(".ready-check");
      function renderReady() {
        var ticked = 0;
        readyBoxes.forEach(function (b) { if (b.checked) ticked++; });
        var left = readyBoxes.length - ticked;
        var el = document.getElementById("ready-verdict");
        if (left === 0) el.innerHTML = '<div class="route-banner route-apostille">All ' + readyBoxes.length +
          ' checks pass — your chain is ready to start. Build it on the <a href="/">chain builder</a> and tick each step off as you finish it.</div>';
        else el.innerHTML = '<div class="route-banner route-embassy">' + ticked + " of " + readyBoxes.length +
          " checks pass — " + left + (left === 1 ? " thing" : " things") +
          " still to fix before you pay anyone. Each unticked line above names the fix and where it happens.</div>";
      }
      readyBoxes.forEach(function (b) { b.addEventListener("change", renderReady); });
      renderReady();
    }
    if (document.getElementById("pp-from")) {
      fillSelect("pp-from", FROM, NAMES);
      fillSelect("pp-to", TO, NAMES);
      ["pp-from", "pp-to"].forEach(function (id) {
        document.getElementById(id).addEventListener("change", renderPair);
      });
      renderPair();
    }
  });
})();
