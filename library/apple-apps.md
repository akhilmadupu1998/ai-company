---
name: apple-apps
roles: developer, designer
use-when: iPhone, iPad or Mac apps in Swift
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## SwiftUI & Liquid Glass UI
- Use `@Observable` with `@State` for owned models, `@Bindable` for two-way bindings, and `@Environment` for shared dependencies; avoid `ObservableObject`, `@Published`, `@StateObject`, `@EnvironmentObject`, and `AnyView`.
- Break large views into small subviews so state changes only re-render affected parts, and conform expensive views to `Equatable` to skip redundant redraws.
- Use `NavigationStack` with `NavigationPath` and a `Hashable` destination enum for type-safe routing.
- Use `LazyVStack` or `LazyHStack` with stable `Identifiable` IDs (never array indices), run async work in `.task {}` instead of `body` or `init`, and avoid `.shadow()`, `.blur()`, or `.mask()` inside lists.
- Use `#Preview` macros with inline mock repositories for empty and loaded states.
- On iOS 26+, apply `.glassEffect()` after layout modifiers (or `.buttonStyle(.glass)` / `.glassProminent`), and wrap sibling glass views in `GlassEffectContainer(spacing:)` with `@Namespace` and `glassEffectID` for morphing.
- In UIKit, set `clipsToBounds = true` on `UIVisualEffectView` with corner radii and use `UIGlassContainerEffect`; in WidgetKit, handle `widgetRenderingMode == .accented` and `.widgetAccentable()`.
## Swift 6.2 Concurrency & Persistence
- Enable MainActor default inference in app targets so async functions stay on the calling actor; only offload CPU-heavy work by marking the type `nonisolated` and the method `@concurrent async`.
- Use isolated conformances (`extension Model: @MainActor Protocol`) and `@MainActor` on mutable global or static state instead of `nonisolated` workarounds or `DispatchQueue`.
- Store local data in an `actor` with an in-memory `[String: T]` cache and synchronous init loading from JSON, writing updates with `.atomic` to prevent crash corruption.
- Keep all types crossing actor boundaries `Sendable` and never expose the actor's internal cache dictionary.
## Testing & Dependency Injection
- Abstract external boundaries (file system, network, iCloud) behind small, single-concern `Sendable` protocols; do not mock internal types or use `#if DEBUG` branches.
- Provide production defaults in `init` parameters so app code works out of the box while tests inject mocks with configurable error properties.
- Write tests with Swift Testing (`import Testing`, `@Test`, `#expect(throws:)`) to verify both success and failure paths without real I/O.
## On-Device AI & App Icons
- Check `SystemLanguageModel.default.availability` before creating a `LanguageModelSession`, and handle `.deviceNotEligible`, `.appleIntelligenceNotEnabled`, and `.modelNotReady`.
- Keep instructions, prompt, and output within the 4,096-token limit, send one request per session at a time (`isResponding`), read `response.content` (not `.output`), and use `@Generable` or `streamResponse` for structured data.
- Before generating icons, check existing asset dimensions with `sips -g pixelWidth -g pixelHeight path/to/icon@2x.png`.
- Generate 1x/2x/3x PNG imagesets (68/136/204 px default) directly into `Assets.xcassets` using SF Symbols or Iconify, and visually inspect the `@2x` PNG before committing.
## Check before done
- No `ObservableObject`, `AnyView`, array-index `ForEach` IDs, or I/O in `body`.
- Multiple glass elements are wrapped in `GlassEffectContainer` or `UIGlassContainerEffect`.
- Concurrency uses MainActor defaults, `@concurrent` only for heavy work, and actors for persistence.
- External dependencies use `Sendable` protocols with Swift Testing mocks.
- `SystemLanguageModel.default.availability` is checked and inputs stay under 4,096 tokens.
- Generated `@2x` icon PNGs are visually verified and match existing asset sizes.
