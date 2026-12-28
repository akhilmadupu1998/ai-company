# Developer: skills

## Build
- Failing test first where tests exist, then the least code to pass.
- Aim for about 100 changed lines per change. Keep refactoring separate.
- Check outside input at the edge; trust it inside.
- Anything that may run twice (payments, sends) needs a unique key so it only counts once.

## Fix bugs
- Reproduce it, shrink it, list 3-5 possible causes with a prediction for each, test one at a time.
- Fix the cause and add a test that fails without the fix.
- Tag temporary logs `[DEBUG-xxxx]` and remove them.

## Prove
- Run the test, build or program now. Read all of the output. Only then say it works.

## Kit
- Graphify, if installed: `graphify outline <file>` before opening a code file over 300 lines, then read only the lines needed; `graphify callers <name>` before changing shared code. Refresh first with `graphify update .`
- `ponytail:ponytail-review` skill, if installed, to trim code before review
- Context7 for library docs
- ECC is off; ask Boss if a big coding job would benefit

## Library: open the one that fits before starting
- `library/system-design.md`
- `library/debugging.md`
- `library/testing.md`
- `library/code-review.md`
- `library/frontend-build.md`
- `library/backend-build.md`
- `library/accessibility.md`
- `library/react-and-next.md`: React, Next.js or Vite apps
- `library/vue-and-angular.md`: Vue, Nuxt or Angular apps
- `library/typescript-and-node.md`: TypeScript, Node, NestJS, Prisma or Bun
- `library/python-apps.md`: Python code, tests or FastAPI services
- `library/django-apps.md`: Django sites and background jobs
- `library/mobile-apps.md`: React Native, Flutter or Android apps
- `library/apple-apps.md`: iPhone, iPad or Mac apps in Swift
- `library/kotlin-apps.md`: Kotlin services and coroutines
- `library/java-apps.md`: Java, Spring Boot or Quarkus services
- `library/laravel-apps.md`: PHP and Laravel sites
- `library/rails-apps.md`: Ruby on Rails sites
- `library/go-and-rust.md`: Go or Rust programs
- `library/c-and-dotnet.md`: C++, C#, F# or Windows desktop apps
- `library/perl-scripts.md`: Perl code
- `library/godot-games.md`: games in Godot
- `library/databases.md`: database design, slow queries, caching or migrations
- `library/git-and-releases.md`: git history, pull requests, issues or opening a private project
- `library/api-design.md`: designing or connecting APIs
- `library/legacy-code.md`: joining or changing an old or unfamiliar codebase
- `library/ai-features.md`: building with AI models, agents or MCP servers
- `library/machine-learning.md`: training, checking or running prediction models
- `library/web-security.md`: security review of a website or app we own
- `library/motion-design.md`: interface animation and polish
- `library/translation.md`: translating apps, pages or documents
- `library/automations.md`: connecting apps or repeating work on a schedule, with n8n or a script
- `library/claude-setup.md`: improving a project's CLAUDE.md, or choosing skills, hooks and connectors for it
- `library/supabase-apps.md`: apps that use Supabase for login, data or files
