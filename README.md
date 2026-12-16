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

- Voice catalogue: Edge Neural TTS catalogue plus Gemini TTS prebuilt voice catalogue (30 voices), with guidance and sample sources.
- Gemini TTS integration: setup, backend contract, free tier/limits, voice replication notes, and Live/Duplex distinction.
- Edge audio samples: embedded locally generated Presenter SDK samples (Sonia, Aria, Ryan) with voice ID, format, and provenance.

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

Pushes to `main` build and deploy automatically (`.github/workflows/pages.yml`,
GitHub Actions as the Pages source). The project base path is
`/presenter-sdk-docs`; keep `astro.config.mjs`, the playground script tag,
and the Scalar spec URL in step with the repository name.

## Contract

`public/openapi.yaml` is the published copy of the API contract rendered
on the API reference page (served at `/presenter-sdk-docs/openapi.yaml`).
It is synced from the source repository root; do not edit it here without
syncing the source.
