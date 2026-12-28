---
name: mobile-apps
roles: developer, designer
use-when: React Native, Flutter or Android apps
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## React Native and Expo
- Keep `app/` route files thin; validate dynamic route and deep-link params with Zod before rendering screens.
- Separate state: server data in TanStack Query/SWR, UI state in Zustand/Jotai/useState, secrets in `expo-secure-store` (never `AsyncStorage`).
- Virtualize long lists with `FlatList` (`initialNumToRender={10}`, `windowSize={5}`, memoized `renderItem`, stable `keyExtractor`) or `FlashList`; never map large arrays in `ScrollView`.
- Use `StyleSheet.create()` or NativeWind consistently; avoid inline style objects on hot paths.
- Wrap native APIs (like `expo-location`) in `use*` hooks with an active flag cleanup so unmounted components ignore stale results.
- Handle loading, error, and empty states explicitly; never ship secret keys in the client bundle.
## Dart and Flutter
- Avoid `!` and `late` overuse; use `?.`, `??`, and Dart 3 pattern matching or `switch` expressions.
- Model async/UI state with `sealed` classes or `freezed` so impossible states (like `isLoading && hasError`) cannot exist.
- Run independent futures concurrently with `.wait` on records; always check `mounted` (or `context.mounted`) after `await` before using `BuildContext`.
- Extract reusable UI into `StatelessWidget` classes with `const` constructors instead of `_build*()` methods to enable element reuse and scoped rebuilds.
- Use `GoRouter` with `refreshListenable` for reactive auth redirects, and `Dio` interceptors with a one-time `_isRetry` flag on 401 token refresh.
## Flutter code review
- Keep `build()` methods under ~80-100 lines with no network calls, file I/O, regex compilation, or collection sorting/filtering.
- Enable `strict-casts`, `strict-inference`, and `strict-raw-types` in `analysis_options.yaml`, and enforce `flutter analyze` in CI.
- Avoid `print()` (use `dart:developer` `log()`), `UniqueKey` in `build()`, and `Opacity` in animations (use `AnimatedOpacity` or `FadeTransition`).
- Use `ListView.builder`/`GridView.builder` for dynamic lists, `cacheWidth`/`cacheHeight` on `Image.asset`, and >=48x48px tap targets with >=4.5:1 contrast.
- Cancel manual `.listen()` subscriptions, close stream controllers, and wire `FlutterError.onError`, `PlatformDispatcher.instance.onError`, and `ErrorWidget.builder`.
## Android and KMP architecture
- Keep `domain` pure Kotlin with zero dependencies on `data`, `presentation`, or Android framework classes.
- Expose single-responsibility UseCases with `operator fun invoke` returning `Result<T>` or `Flow<T>`.
- Map database entities (Room `@Entity`, SQLDelight) and network DTOs (Ktor) to domain models in `data`; never leak entities or DTOs to UI.
- Wire dependencies with Koin (KMP) or Hilt (Android) and share Gradle KMP setup via convention plugins; never use `GlobalScope`.
## Compose Multiplatform UI
- Expose a single `@Immutable` UI state `StateFlow` from `ViewModel` and collect with `collectAsStateWithLifecycle()`, never `mutableStateOf` in ViewModels.
- Use a `sealed interface` event sink for screen actions and `@Serializable` routes for type-safe Compose Navigation 2.8+.
- Apply `Modifier` in order: layout (`padding`), shape (`clip`), drawing (`background`), then interaction (`clickable`).
- Provide stable `key`s in `LazyColumn`, defer scroll reads with `derivedStateOf`, and use `expect`/`actual` for platform-specific UI.
## Check before done
- Confirm all external inputs (route params, deep links, API responses) are validated and tokens use secure platform storage.
- Verify no `build()` or `@Composable` function performs heavy computation, network I/O, or unkeyed allocations.
- Run `flutter analyze`, `flutter pub outdated`, or Gradle/unit tests to confirm zero warnings and passing state-transition tests.
