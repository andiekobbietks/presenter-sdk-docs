// Regenerates the AKCloud case study page from the private project README.
//
// The project README is the source of truth for what the product does and what
// is still maturing. This script copies those sections into the public page,
// removes details that must not be published (builder project links, secret
// names, clone commands) and records the source commit.
//
// Run: node scripts/sync-case-study.mjs
// Requires: gh CLI authenticated with read access to the private repo.

import { execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync } from 'node:fs';

const REPO = 'andiekobbietks/creative-compute-switchboard';
const PAGE = 'src/content/docs/case-study-akcloud.mdx';
const GH = process.platform === 'win32' ? 'gh.exe' : 'gh';

function gh(...args) {
  return execFileSync(GH, args, { encoding: 'utf8', maxBuffer: 32 * 1024 * 1024 });
}

function section(text, startHeading, endHeading) {
  const start = text.indexOf(startHeading);
  if (start < 0) throw new Error(`heading not found: ${startHeading}`);
  const bodyStart = start + startHeading.length;
  const end = text.indexOf(endHeading, bodyStart);
  if (end < 0) throw new Error(`end heading not found: ${endHeading}`);
  return text.slice(bodyStart, end).trim();
}

function sanitise(text) {
  return text
    .replace(/the Lovable AI Gateway/gi, 'a server-side AI gateway')
    .replace(/Lovable AI Gateway/gi, 'a server-side AI gateway')
    .replace(/Lovable TanStack configuration/gi, 'the project TanStack configuration')
    .replace(/`LOVABLE_API_KEY`/g, 'a server-side key')
    .replace(/server side key/gi, 'server-side key')
    .replace(/server side AI gateway/gi, 'server-side AI gateway')
    .replace(/Lovable project:[^\n]*\n?/gi, '')
    .replace(/git clone[^\n]*\n?/gi, '')
    .replace(/https:\/\/lovable\.dev\/projects\/[0-9a-f-]+/gi, '')
    .replace(/[ \t]+\n/g, '\n');
}

function replaceBlock(page, name, body) {
  const begin = `{/* BEGIN GENERATED: ${name} */}`;
  const end = `{/* END GENERATED: ${name} */}`;
  const start = page.indexOf(begin);
  const stop = page.indexOf(end);
  if (start < 0 || stop < 0) throw new Error(`generated block missing: ${name}`);
  return `${page.slice(0, start + begin.length)}\n${body}\n${page.slice(stop)}`;
}

const encoded = gh('api', `repos/${REPO}/readme`, '--jq', '.content');
const readme = Buffer.from(encoded.replace(/\s+/g, ''), 'base64').toString('utf8');

const headSha = gh('api', `repos/${REPO}/commits/main`, '--jq', '.sha').trim();
const headDate = gh('api', `repos/${REPO}/commits/main`, '--jq', '.commit.author.date').trim();
const shortSha = headSha.slice(0, 7);
const niceDate = new Date(headDate).toLocaleDateString('en-GB', {
  day: 'numeric',
  month: 'long',
  year: 'numeric',
});

const capabilities = sanitise(
  section(readme, '### Implemented capabilities', '### Integration status and limitations'),
);

const statusTable = sanitise(
  section(readme, '### Integration status and limitations', '## Browser compatibility'),
)
  .split('\n')
  .filter((line) => line.trim().startsWith('|'))
  .join('\n');

const technology = sanitise(section(readme, '## Technology', '## Repository layout'))
  .split('\n')
  .filter((line) => line.trim().startsWith('-'))
  .join('\n');

let page = readFileSync(PAGE, 'utf8');
page = replaceBlock(page, 'capabilities', capabilities);
page = replaceBlock(page, 'limits', statusTable);
page = replaceBlock(page, 'technology', technology);
page = replaceBlock(
  page,
  'source',
  `Content follows the project README at commit \`${shortSha}\` (${niceDate}). Re-run \`node scripts/sync-case-study.mjs\` after the README changes.`,
);

writeFileSync(PAGE, page, 'utf8');
console.log(`synced ${PAGE} from ${REPO}@${shortSha}`);
console.log(`capabilities: ${capabilities.split('\n').length} lines`);
console.log(`limits rows: ${statusTable.split('\n').length}`);
console.log(`technology: ${technology.split('\n').length} items`);
