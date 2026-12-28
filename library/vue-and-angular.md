---
name: vue-and-angular
roles: developer
use-when: Vue, Nuxt or Angular apps
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Vue 3 Architecture and Reactivity
- Use `<script setup lang="ts">` with `PascalCase.vue` components, `useCamelCase.ts` composables, and Pinia Setup Stores (`defineStore`).
- Keep presentational components pure (props in, events out); never mutate props or combine `v-if` and `v-for` on the same element.
- Use stable IDs for `v-for` `:key` (never array index), `ref()` instead of `reactive()` for replaceable state, and `DOMPurify` before any `v-html`.
- In composables, accept `MaybeRef` / `toValue()`, return reactive refs, avoid module-scope side effects, and clean up in `onUnmounted` or `onCleanup`.
- In Vue 3.5+, destructured `defineProps()` stay reactive (watch them via getter `watch(() => prop, ...)`), and use `useTemplateRef()`, `onWatcherCleanup()`, `useId()`, and `<Teleport defer>`.
- Lazy-load non-critical routes with `() => import(...)`, use `router.beforeEach` for auth redirects, and watch computed route params when components stay mounted.
- Test with Vitest, Vue Test Utils, `@pinia/testing`, and Playwright.
## Nuxt 4 Hydration and Routing
- Everything under `runtimeConfig.public` reaches the browser. Keys and secrets go in private `runtimeConfig` and are used only in server routes.
- Browser form checks are only for comfort. Check every input again on the server, along with who is asking.
- Keep the first SSR render deterministic: move `Date.now()`, `Math.random()`, and browser APIs into `onMounted()`, `import.meta.client`, `<ClientOnly>`, or `.client.vue`.
- Use Nuxt's `useRoute()`, never `vue-router`'s, and avoid driving SSR markup from `route.fullPath` (fragments are client-only).
- Fetch page data with `await useFetch()` or `useAsyncData()` using a stable key; reserve `$fetch()` for user actions and `lazy: true` / `server: false` for non-critical UI.
- Trim payload size with `pick`, use `NuxtLink` for internal prefetching, and set per-route `routeRules` (`prerender`, `swr`, `isr`, `ssr: false`, `cache`) in `nuxt.config.ts`.
- Use `Lazy` component prefixes with `v-if` or `hydrate-on-visible` for below-the-fold interactive islands.
## Angular Signals, Forms, and CLI
- Check the project's Angular version first; scaffold new apps with `ng new <name>` if `ng version` succeeds, or `npx @angular/cli@latest new <name>` (or `@<version>`).
- Use `signal`, `computed`, `linkedSignal` for dependent state, `resource` for async data, and `effect()` only for side effects, never for derived state.
- Prefer Signal Forms on supported versions: initialize fields with `''`, `0`, or `[]` (not `null`/`undefined`), read state via `form.field().valid()`, and set constraints in schema rules rather than HTML attributes.
- Call `inject()` only inside an injection context (or `runInInjectionContext`), and in nested `@for` loops alias `let outerIdx = $index` instead of `$parent.$index`.
- Use `RouterTestingHarness` and component harnesses for tests, and run `ng build` after generating code to catch and fix build errors.
## Screenshot-to-Vue Conversion
- Group design exports by module and state (`Page/State/cut-images`) so repeated regions extract cleanly into shared `components/`.
- Do not send private customer designs to external model APIs, and never commit local config files like `.ui-to-vue.config.json` or credentials.
- Review generated Vue code, router output, CSS units, and placeholder copy before committing.
## Check before done
- Vue: no prop mutations, no `v-if` + `v-for` on one element, no index keys, and watchers clean up side effects.
- Nuxt: SSR and client markup match, page reads use `useFetch`/`useAsyncData`, and `routeRules` fit each route.
- Angular: `ng build` passes with zero errors, no `inject()` outside context, and Signal Forms avoid `null`/`undefined` defaults.
- Generated UI: formatter, linter, type checker, and build all pass with no committed secrets or mock data.
