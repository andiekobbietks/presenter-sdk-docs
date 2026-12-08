// Public edition gate.
//
// This site is a courtesy page: it explains the product without publishing
// provider arrangements, internal limits or client details. Content is synced
// from the private source, so a re-sync can quietly restore those details.
// This check fails the build if that happens.
//
// Run: npm run check:public
// Waiver: add "public-edition-allow" to a line when the match is genuine public
// information, and say why in the same line.

import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const ROOT = process.cwd();
const TARGETS = ['src', 'public', 'README.md', 'playwright.config.mjs'];
const SKIP = new Set(['node_modules', 'dist', '.astro', '.git']);
// Binary media is not prose: random bytes in an image or audio file can
// spell a banned word by accident. Scan text formats only.
const BINARY = new Set([
  '.png', '.jpg', '.jpeg', '.gif', '.webp', '.avif', '.ico',
  '.mp3', '.mp4', '.webm', '.ogg', '.wav', '.woff', '.woff2', '.ttf', '.pdf',
]);
const WAIVER = 'public-edition-allow';

const RULES = [
  {
    id: 'provider-name',
    re: /\b(?:edge|gemini|azure|hono|cloudflare|wrangler)\b/i,
    why: 'names a specific provider or host; keep the public edition vendor neutral',
  },
  {
    id: 'free-tier-pitch',
    re: /\bfree-tier\b|no api key required|400\+ voices/i,
    why: 'publishes the commercial arrangement',
  },
  {
    id: 'capacity',
    re: /\b\d+\s*api keys?\b|exponential backoff|\b(?:rpm|rpd|tpm)\b/i,
    why: 'publishes quota or retry internals',
  },
  {
    id: 'private-package',
    re: /@aktcloud|producttspresentersdk/i,
    why: 'names the private package scope',
  },
  {
    id: 'internal-path',
    re: /presentersdk\/|docs-site\//i,
    why: 'publishes internal source layout',
  },
  {
    id: 'client-detail',
    re: /dietetic|clinician/i,
    why: 'carries client or vertical detail into the public edition',
  },
  {
    id: 'ip-address',
    re: /\b(?:\d{1,3}\.){3}\d{1,3}\b/,
    why: 'publishes a network address',
  },
  {
    id: 'secret-name',
    re: /\b(?:LOVABLE_API_KEY|SUPABASE_SERVICE_ROLE_KEY)\b|service[- ]role key/i,
    why: 'names a server-side secret',
  },
  {
    id: 'builder-workspace',
    re: /lovable\.dev\/projects|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/i,
    why: 'links or identifies a private builder workspace',
  },
  {
    id: 'private-clone',
    re: /git clone[^\n]*creative-compute-switchboard/i,
    why: 'tells readers to clone a private repository',
  },
];

function walk(target, out) {
  let st;
  try {
    st = statSync(target);
  } catch {
    return out;
  }
  if (st.isFile()) {
    out.push(target);
    return out;
  }
  for (const name of readdirSync(target)) {
    if (SKIP.has(name)) continue;
    walk(join(target, name), out);
  }
  return out;
}

const files = TARGETS.flatMap((t) => walk(join(ROOT, t), []));
const findings = [];

for (const file of files) {
  const dot = file.lastIndexOf('.');
  if (dot > 0 && BINARY.has(file.slice(dot).toLowerCase())) continue;
  let text;
  try {
    text = readFileSync(file, 'utf8');
  } catch {
    continue;
  }
  text.split(/\r?\n/).forEach((line, index) => {
    if (line.includes(WAIVER)) return;
    for (const rule of RULES) {
      if (rule.re.test(line)) {
        findings.push({
          file: file.slice(ROOT.length + 1),
          line: index + 1,
          rule: rule.id,
          why: rule.why,
          text: line.trim().slice(0, 120),
        });
      }
    }
  });
}

if (findings.length > 0) {
  console.error(`Public edition check failed: ${findings.length} finding(s).`);
  for (const f of findings) {
    console.error(`  ${f.file}:${f.line} [${f.rule}] ${f.why}`);
    console.error(`    ${f.text}`);
  }
  console.error('Fix the content or add a stated waiver, then rebuild.');
  process.exit(1);
}

console.log(`Public edition check passed: ${files.length} files, 0 findings.`);
