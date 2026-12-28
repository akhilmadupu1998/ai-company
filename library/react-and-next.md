---
name: react-and-next
roles: developer
use-when: React, Next.js or Vite apps
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Components, state, and forms
- Compute derived values during render; storing them in `useEffect` adds a render cycle and risks stale data.
- Keep side effects in event handlers or `useEffect`, never in the render body, and clean up every listener or timer.
- Use `useState` locally, lift state to the nearest shared parent, use Context only for low-frequency globals (theme, auth), and use a store or query library for frequent or server state.
- Compose with `children`, named slots, or compound components instead of inheritance; split contexts by concern to avoid extra re-renders.
- Never import a Server Component into a `"use client"` file; pass it as `children` and send only serializable props.
- Authenticate and authorize inside every `"use server"` action, since each one is a public endpoint.
- Prefer React 19 `useActionState` for forms, or React Hook Form / TanStack Form for multi-step or cross-field validation.
## Performance and Next.js
- Slow page: measure first (`use speed <url>`, React Profiler, bundle size), fix the biggest cause, measure again.
- Short-circuit on cheap sync checks before `await`, and run independent fetches with `Promise.all` or sibling Server Components.
- Place `<Suspense>` and error boundaries close to data fetches, and use `React.cache()` to dedupe per-request server queries.
- Import modules directly instead of through barrel `index.ts` files, which can add 200-800ms of first-load JS.
- Use `count > 0 ? <Badge /> : null` instead of `&&` (which renders `0`), and virtualize lists over ~50 complex rows.
- Do not add `React.memo`, `useMemo`, or `useCallback` by default; add them only when profiling proves a win.
- In Next.js 16+, `next dev` uses Turbopack by default (use `--webpack` only for legacy plugins) and middleware lives in `proxy.ts`, not `middleware.ts`.
## Vite builds and config
- `vite build` transpiles without type-checking; run `tsc --noEmit` in CI or add `vite-plugin-checker`.
- Never put secrets in `VITE_` env vars or call `loadEnv(mode, root, '')`; `VITE_` values are inlined into client JS.
- Keep `build.sourcemap: false` in production, exclude `node_modules/.vite` and `.env.local` in `.gitignore`, and use `vite-tsconfig-paths` instead of duplicating aliases.
- Externalize peer dependencies in `build.lib` and emit types with `vite-plugin-dts`; set `server.host: true` for containers.
- Use `vite --profile` to find slow dev plugins, and verify with `vite build && vite preview` (never use `vite preview` as a prod server).
## Testing and accessibility
- Test user-visible behavior with React Testing Library + Vitest or Jest; avoid snapshots of DOM trees and never mock React.
- Query by `getByRole` or `getByLabelText` first, use `getByTestId` last, and interact with `await userEvent.setup()`.
- Mock HTTP at the network layer with MSW (`onUnhandledRequest: "error"`), and use `findBy*` or `waitFor` instead of `setTimeout`.
- Render semantic HTML (`<button>`, `<label htmlFor>`), manage modal focus/Escape keys, and run `axe` in component tests.
- Use Playwright or Cypress when tests need real layout, scrolling, drag-and-drop, or multi-page flows beyond JSDOM.
## Check before done
- Run `tsc --noEmit` and your test suite (`vitest run --coverage` or `jest --coverage`) with no skipped assertions.
- Verify production build output (`next build` or `vite build && vite preview`) and check for accidental `VITE_` secrets.
- Confirm every interactive element is keyboard-reachable, labeled, and passes `axe` checks.
