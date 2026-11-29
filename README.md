# Presenter documentation site

This directory contains the public-facing Astro Starlight documentation.

## Local development

```bash
cd docs-site
npm install
npm run dev
```

## Validation

```bash
npm run check
npm run build
npx playwright install chromium
npx playwright test --config=playwright.config.mjs
```

The repository-level documentation workflow runs Astro diagnostics, a production build, browser tests for the speech preview (including a narrow mobile viewport), OpenAPI linting, and a check that documented OpenAPI paths exist in the Hono relay.

## GitHub Pages publishing

The workflow is configured to deploy `docs-site/dist` from the `master` branch using GitHub's Pages artifact and deployment actions. Before enabling publication:

1. Decide that the repository and all content are intended to be public. The current repository is private.
2. In repository Settings → Pages, select GitHub Actions as the build and deployment source.
3. Ensure the repository plan and organisation policy permit Pages for this repository.
4. Confirm the `github-pages` environment permits the deployment workflow.
5. Merge the documentation PR to `master`; the workflow deploys only after all documentation checks pass.
6. Verify the published project URL, canonical URLs, navigation, links, accessibility, and mobile layout.

The configured project-site base path is `/productTsPresenterSdk`. Do not change it unless the deployment host or custom-domain strategy changes.

## Important scope boundary

The speech preview uses the visitor's browser Web Speech API. It is a local device capability demonstration, not a hosted TTS service, guaranteed voice catalogue, provider certification, or evidence that a language/accent is supported. African language fixtures are explicitly unreviewed until native/fluent speakers complete the documented evaluation protocol.

Do not publish private provider credentials, personal data, unlicensed recordings, or voice samples without documented consent and rights clearance.
