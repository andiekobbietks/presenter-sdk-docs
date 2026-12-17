# Presenter SDK documentation (public site)

Public documentation site for the Presenter TTS SDK: guides, voice and
provider references, the OpenAPI contract, a browser speech-preview
playground, and a case study of a narrated event site. Built with
Astro Starlight and published as static files.

Live site: https://andiekobbietks.github.io/presenter-sdk-docs/

## Scope

This repository contains documentation only. The SDK source of truth is a
separate private repository; this site is its public face. Content here is
synced from the source repositories by subtree split, so treat edits made
only here as temporary: land lasting changes in the source first, then
re-sync.

The speech preview uses your browser's own Web Speech API. It is a local
device demonstration, not a hosted text-to-speech service, voice catalogue
guarantee, provider certification, or evidence that a language or accent is
supported. African language fixtures remain explicitly unreviewed until
native or fluent speakers complete the documented evaluation protocol.

## Current documentation highlights

- **Voice catalogue** (`src/content/docs/voices.mdx`, live page `/presenter-sdk-docs/voices/`): Edge Neural TTS catalogue (bundled voice IDs by locale) plus Gemini TTS prebuilt voice catalogue (30 voices with style labels), selection guidance, official sample sources, and voice replication notes (paid tier, consent required, not Gemini Live Duplex).
- **Gemini TTS integration** (`src/content/docs/gemini-tts.mdx`, live page `/presenter-sdk-docs/gemini-tts/`): what is implemented now in `PresenterTTS` (Edge first, Gemini optional, Web Speech last resort), backend endpoint contract (`POST /api/presenter/tts` with `text`/`voiceName`, returns `audioUrl` or `audioBase64`), local-first server-side key setup, Gemini 3.8 TTS model choice, free tier/rate-limit reality, and the difference between Gemini TTS and Gemini Live/Duplex.
- **Embedded Edge audio samples** (`public/audio/edge/`, shown on `/presenter-sdk-docs/voices/`): locally generated Presenter SDK samples with provenance.
  - `sonia-hq-24khz-96k.mp3`: `en-GB-SoniaNeural`, MP3 24 kHz 96 kbps mono, generated with `EdgeTTSNative.synthesize`.
  - `sonia-long-default-24khz-48k.mp3`: `en-GB-SoniaNeural`, MP3 24 kHz 48 kbps mono, generated through local relay `POST /api/v1/tts/edge` (end-to-end path).
  - `aria-hq-24khz-96k.mp3`: `en-US-AriaNeural`, MP3 24 kHz 96 kbps mono, generated with `EdgeTTSNative.synthesize`.
  - `ryan-hq-24khz-48k.mp3`: `en-GB-RyanNeural`, MP3 24 kHz 48 kbps mono, generated with `EdgeTTSNative.synthesize`.
- **Provider and quickstart pages**: `providers.mdx` explains fallback behaviour; `quickstart.mdx` includes optional Gemini TTS setup notes; `playground-tts.mdx` clarifies the browser Web Speech preview is not Edge or Gemini.

## Public edition

This is a courtesy page for people assessing the product. It explains how the
SDK behaves and what an integration looks like.

Provider names may be used where they help explain a real integration (for
example Gemini TTS setup). Content must still avoid private package names,
internal source layout, client-specific details, secrets, private workspace
links, and accidental network addresses.

Because content is re-synced from the private source, a sync can restore
unwanted details. `npm run check:public` fails the build if it finds a private
package name, an internal path, client detail, a network address, a secret
name, or a private builder workspace link in `src/`, `public/` or this file.
The Pages workflow runs the same check before every build.

## Local development

```bash
npm install
npm run dev
```

## Validation

```bash
npm run check
npm run check:public
npm run build
npx playwright install chromium
npx playwright test --config=playwright.config.mjs
```

The publishing workflow runs the same checks (Astro diagnostics, production
build, browser speech-preview tests including a narrow mobile viewport) and
then deploys `dist/` to GitHub Pages.

## Publishing

The site deploys on `v*` tags or published GitHub Releases (`.github/workflows/pages.yml`, GitHub Actions as the Pages source). Manual deploy is also available via `workflow_dispatch`.

The project base path is `/presenter-sdk-docs`; keep `astro.config.mjs`, the playground script tag, and the Scalar spec URL in step with the repository name.

## Contract

`public/openapi.yaml` is the published copy of the API contract rendered
on the API reference page (served at `/presenter-sdk-docs/openapi.yaml`).
It is synced from the source repository root; do not edit it here without
syncing the source.
