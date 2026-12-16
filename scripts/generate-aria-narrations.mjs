import { mkdir, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..');
const outDir = path.resolve(repoRoot, 'public/audio/narration');
const sdkDist = 'C:/Users/Admin/presenter-sdk/dist/narration-engine/edgeTtsNative.js';

const voiceId = 'en-US-AriaNeural';
const outputFormat = 'audio-24khz-96kbitrate-mono-mp3';

const items = [
  {
    file: 'gemini-tts-local-first-setup-aria.mp3',
    text: `Local-first setup for Gemini TTS in Presenter SDK. Step one: set a server-side environment variable. In PowerShell, run: dollar env colon GEMINI underscore API underscore KEY equals your key. Keep this key on the server side only. Do not put a real Gemini API key in browser source code. Step two: run a local relay or server that exposes POST slash A P I slash presenter slash T T S. The relay should read GEMINI underscore API underscore KEY from the environment, call Gemini TTS server side, and return audio base sixty four or an audio U R L to the browser. Step three: configure the SDK in the app before synthesis runs. Create a Presenter T T S instance with gemini endpoint set to your local relay, for example http localhost port three thousand one slash A P I slash presenter slash T T S, and set gemini cooldown milliseconds as needed. Step four: keep the fallback order. Use Gemini as an optional provider. Keep Edge as the primary path, and keep Web Speech as the last resort. This gives you a local-first setup with a safe fallback chain.`
  },
  {
    file: 'gemini-tts-measure-your-own-limits-aria.mp3',
    text: `How to measure your own Gemini TTS limits safely. Step one: set GEMINI underscore API underscore KEY locally as a server-side environment variable only. Do not paste the key into chat, browser code, or a committed file. Step two: run a small test script that makes counted requests and logs H T T P 200 and 429 responses. Step three: record request timestamps, text size, model name, and response status for each call. Step four: compare the observed 429 thresholds with the A I Studio rate limit page for your project. Remember that limits are project specific and can vary by account, model, and time. Step five: keep Edge fallback enabled during tests so narration still works when Gemini is rate limited or unavailable. This gives you real evidence for your own account instead of guessing from someone else's limits.`
  },
  {
    file: 'gemini-tts-safe-defaults-aria.mp3',
    text: `Safe defaults for Gemini TTS in Presenter SDK. Step one: keep Edge as the primary provider. It is the default path and should remain the first choice. Step two: use Gemini as an optional provider for selected voices or quality comparisons, not as the only path. Step three: keep Web Speech as the last resort only. Do not make it the primary production path. Step four: cache generated audio so the same text is not regenerated repeatedly. This reduces cost, rate-limit pressure, and latency. Step five: for production or team use, plan for paid tier billing and server-side quota controls. Free tier is useful for local testing, but it is rate limited and account specific.`
  }
];

async function main() {
  await mkdir(outDir, { recursive: true });
  const mod = await import(pathToFileURL(sdkDist).href);
  const synth = mod.synthesizeEdgeTTS || (mod.EdgeTTSNative ? async (text, voiceId, options) => new mod.EdgeTTSNative().synthesize(text, voiceId, options) : null);
  if (!synth) throw new Error('No synthesizeEdgeTTS export found');
  for (const item of items) {
    console.log('Generating', item.file);
    const result = await synth(item.text, voiceId, { outputFormat });
    const audio = result.audioBlob ? Buffer.from(await result.audioBlob.arrayBuffer()) : Buffer.from(result.audio);
    const out = path.join(outDir, item.file);
    await writeFile(out, audio);
    console.log('  bytes=', audio.length, 'duration=', result.duration || 0, 'format=', result.format || outputFormat);
  }
}

main().catch((e) => { console.error(e); process.exit(1); });
