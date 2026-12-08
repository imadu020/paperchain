/* PaperChain SEO build-output tests. Run AFTER python3 build.py:
   node tests/seo.test.mjs */
import { readdirSync, readFileSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import assert from "node:assert";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const BASE = "https://paperchain.pages.dev";

let pages = [{ path: "/", file: join(ROOT, "index.html") }];
for (const d of readdirSync(ROOT, { withFileTypes: true })) {
  if (!d.isDirectory() || ["assets", "tests", ".git"].includes(d.name)) continue;
  const f = join(ROOT, d.name, "index.html");
  if (existsSync(f)) pages.push({ path: "/" + d.name + "/", file: f });
}

let n = 0;
const ok = (c, m) => { assert.ok(c, m); n++; };
const titles = new Set();

for (const pg of pages) {
  const html = readFileSync(pg.file, "utf8");
  const title = (html.match(/<title>([^<]+)<\/title>/) || [])[1];
  ok(title && title.length > 0, `${pg.path} has a title`);
  ok(!titles.has(title), `${pg.path} title is unique`);
  titles.add(title);
  const desc = (html.match(/<meta name="description" content="([^"]*)">/) || [])[1];
  ok(desc, `${pg.path} has a description`);
  ok(desc.length <= 165, `${pg.path} description <=165 chars (got ${desc.length})`);
  const canon = (html.match(/<link rel="canonical" href="([^"]*)">/) || [])[1];
  ok(canon === BASE + pg.path, `${pg.path} canonical self-referencing (got ${canon})`);
  for (const tag of ["twitter:title", "twitter:description", "twitter:image"]) {
    ok(html.includes(`name="${tag}"`), `${pg.path} has ${tag}`);
  }
  ok(html.includes('property="og:image:width"'), `${pg.path} has og:image:width`);
  const lds = [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)];
  ok(lds.length >= 1, `${pg.path} has JSON-LD`);
  for (const m of lds) { JSON.parse(m[1]); n++; }
}
ok(pages.length >= 14, `at least 14 pages built (got ${pages.length})`);
console.log(`seo tests: PASS (${n} assertions over ${pages.length} pages)`);
