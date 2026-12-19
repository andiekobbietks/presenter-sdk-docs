import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
export default defineConfig({
 site:'https://andiekobbietks.github.io', base:'/presenter-sdk-docs',
 integrations:[starlight({
  title:'Strata Studios Workbench',
  description:'A practical guide to the Strata Studios creative production workbench.',
  customCss:['./src/styles/custom.css'],
  head:[{tag:'meta',attrs:{name:'robots',content:'noindex, nofollow, noarchive'}}],
  social:[{icon:'github',label:'Source repository',href:'https://github.com/andiekobbietks/presenter-sdk-docs'}],
  sidebar:[
   {label:'Workbench',items:[{label:'Welcome',slug:'index'},{label:'What it is',slug:'overview'},{label:'Workspace tour',slug:'workspace'}]},
   {label:'Creative workflows',items:[{label:'Artwork to editable vectors',slug:'vector-workflow'},{label:'Brand kit & identity',slug:'brand-identity'},{label:'Mockups & presentation',slug:'mockups'},{label:'Exports & handoff',slug:'exports'}]},
   {label:'Working well',items:[{label:'Offline-first use',slug:'offline'},{label:'Privacy & safe sharing',slug:'privacy'},{label:'Accessibility & guidance',slug:'accessibility'}]}
  ]
 })]
});