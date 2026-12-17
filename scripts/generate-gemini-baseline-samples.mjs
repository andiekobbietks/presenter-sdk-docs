#!/usr/bin/env node
/**
 * Generate a small Gemini TTS prebuilt voice sample set sized to a measured free-tier baseline.
 *
 * Default set: 5 voices (5 requests) to fit an observed baseline of RPM 3 / RPD 10.
 *
 * Usage:
 *   $env:GEMINI_API_KEY="..."   # set locally, do not commit
 *   node scripts/generate-gemini-baseline-samples.mjs --out public/audio/gemini
 *   node scripts/generate-gemini-baseline-samples.mjs --dry-run
 */

import fs from 'node:fs';
import path from 'node:path';

const DEFAULT_VOICES = ['Kore', 'Puck', 'Charon', 'Aoede', 'Fenrir'];
const DEFAULT_TEXT = 'Hello. This is a Presenter SDK Gemini voice sample. The voice should sound clear, steady, and easy to follow.';

function arg(name, fallback = undefined) {
  const i = process.argv.indexOf(name);
  if (i === -1) return fallback;
  return process.argv[i + 1] ?? fallback;
}

const dryRun = process.argv.includes('--dry-run');
const outDir = arg('--out', 'public/audio/gemini');
const model = arg('--model', 'gemini-3.8-flash-tts');
const text = arg('--text', DEFAULT_TEXT);
const voicesArg = arg('--voices', '');
const voices = voicesArg ? voicesArg.split(',').map(s => s.trim()).filter(Boolean) : DEFAULT_VOICES;
const apiKey = process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY || process.env.GOOGLE_GENAI_API_KEY;

if (dryRun) {
  console.log(JSON.stringify({ dryRun: true, model, outDir, count: voices.length, voices, baseline: { rpm: 3, tpm: 10000, rpd: 10, observed: '2026-12-17' } }, null, 2));
  process.exit(0);
}

if (!apiKey) {
  console.error('Missing GEMINI_API_KEY (or GOOGLE_API_KEY / GOOGLE_GENAI_API_KEY) in environment.');
  process.exit(2);
}

fs.mkdirSync(outDir, { recursive: true });

async function generate(voice) {
  const res = await fetch('https://generativelanguage.googleapis.com/v1beta/interactions', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'x-goog-api-key': apiKey
    },
    body: JSON.stringify({
      model,
      input: [{
        type: 'user_input',
        content: [{
          type: 'text',
          text,
          annotations: [{ type: 'speech_metadata', style: 'clear, neutral narration' }]
        }]
      }],
      response_format: { type: 'audio' },
      generation_config: {
        speech_config: [{ voice }]
      }
    })
  });

  if (!res.ok) {
    const body = await res.text();
    throw new Error(`HTTP ${res.status} for ${voice}: ${body.slice(0, 300)}`);
  }

  const data = await res.json();
  const parts = [];
  for (const step of data.steps || []) {
    for (const c of step.content || []) {
      if (c.type === 'audio' && c.data) parts.push(c.data);
    }
  }
  const b64 = data.output_audio?.data || parts[parts.length - 1];
  if (!b64) throw new Error(`No audio data returned for ${voice}`);

  const file = path.join(outDir, `${voice.toLowerCase()}.wav`);
  fs.writeFileSync(file, Buffer.from(b64, 'base64'));
  return file;
}

const results = [];
for (const voice of voices) {
  try {
    const file = await generate(voice);
    results.push({ voice, status: 'ok', file });
    console.log(`OK ${voice} -> ${file}`);
  } catch (err) {
    results.push({ voice, status: 'error', error: String(err.message || err) });
    console.error(`ERR ${voice}: ${err.message || err}`);
  }
}

const manifest = path.join(outDir, 'baseline-manifest.json');
fs.writeFileSync(manifest, JSON.stringify({ model, text, baseline: { rpm: 3, tpm: 10000, rpd: 10, observed: '2026-12-17', model: 'Gemini 3.8 Flash Lite TTS (limit row observed)' }, results }, null, 2));
console.log(`Manifest: ${manifest}`);

const failed = results.filter(r => r.status !== 'ok');
if (failed.length) process.exit(1);
