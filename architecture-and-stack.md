# Architecture and Stack Reference

## Selection criteria
Choose a stack based on requirements, existing code, developer familiarity, ecosystem health, compatibility, hosting, budget, security, accessibility, performance, and long-term maintenance.

Potential technologies include HTML, CSS, JavaScript, TypeScript, React, Next.js, Vue, Nuxt, Svelte, SvelteKit, Angular, Astro, Tailwind CSS, and other suitable options. Do not treat this list as a mandate.

## Architecture
- Prefer the simplest architecture that satisfies current requirements.
- Separate UI, domain logic, data access, and external integrations where useful.
- Define component and state ownership.
- Document important trade-offs and constraints.
- Preserve existing project conventions unless there is a clear reason to change them.

## Monorepos
Use a monorepo only when shared packages, coordinated releases, tooling, or team structure justify it. Define package boundaries, dependency direction, build/test orchestration, ownership, and deployment boundaries. Avoid unnecessary workspace complexity.

## Cross-platform
Decide among responsive web, PWA, native mobile, cross-platform mobile, and desktop based on platform needs, offline behavior, device APIs, UX expectations, team skills, and maintenance cost. Do not promise identical UX or a single shared codebase where platform differences matter.

## Dependencies
Prefer native capabilities when practical. Evaluate maintenance, security, license, compatibility, bundle size, accessibility, community health, and recurring costs. Pin and update dependencies deliberately; do not install packages without a reason.
