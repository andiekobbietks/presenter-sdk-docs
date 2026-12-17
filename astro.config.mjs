import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://andiekobbietks.github.io',
  base: '/presenter-sdk-docs',
  integrations: [starlight({
    title: 'Presenter SDK',
    description: 'Portable voice, narration and guided-experience infrastructure.',
    customCss: ['./src/styles/custom.css'],
    social: [{ icon: 'github', label: 'GitHub', href: 'https://github.com/andiekobbietks/presenter-sdk-docs' }],
    sidebar: [
      { label: 'Start here', items: [
        { label: 'Overview', slug: 'index' },
        { label: 'Quickstart', slug: 'quickstart' },
        { label: 'Architecture', slug: 'architecture' },
      ]},
      { label: 'Voice & language', items: [
        { label: 'Voice catalogue', slug: 'voices' },
        { label: 'Gemini TTS integration', slug: 'gemini-tts' },
        { label: 'African language coverage', slug: 'african-languages' },
        { label: 'African language evaluation', slug: 'african-language-evaluation' },
        { label: 'Provider behaviour', slug: 'providers' },
      ]},
      { label: 'API reference', items: [
        { label: 'OpenAPI contract', slug: 'api' },
        { label: 'Run the relay (Codespaces / local)', slug: 'relay-codespaces' },
        { label: 'Errors, limits & retries', slug: 'reliability' },
      ]},
      { label: 'Playgrounds', items: [
        { label: 'Speech preview', slug: 'playground-tts' },
        { label: 'Narration & tours', slug: 'playground-tours' },
        { label: 'UI toolkit (Storybook)', slug: 'ui-toolkit' },
      ]},
      { label: 'Case study', items: [
        { label: 'AFJ Cardiff, Movement as Memory', slug: 'case-study-afj-cardiff' },
        { label: 'AKCloud Design Editor walkthrough', slug: 'akcloud-walkthrough' },
        { label: 'Board audit briefing (audio)', slug: 'board-audit-briefing' },
      ]},
      { label: 'Engineering', items: [
        { label: 'Security', slug: 'security' },
        { label: 'CI and release', slug: 'delivery' },
        { label: 'Decision records', slug: 'decisions' },
      ]},
    ],
  })],
});
