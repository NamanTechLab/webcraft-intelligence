# Project Scenarios

These examples show how the skill should scale. They are not rigid templates.

## Scenario 1: One-page portfolio
- Inspect the supplied content and brand assets.
- Establish a distinct type, spacing, color, and layout direction.
- Build responsive sections and functional navigation/contact actions.
- Check keyboard access, mobile layout, metadata, image optimization, and build.
- Avoid adding a database, CMS, authentication, or elaborate design-system package unless requested.

## Scenario 2: SaaS dashboard
- Clarify roles, core workflows, data sources, and success criteria.
- Inspect the existing stack and data/API boundaries.
- Design navigation, tables, filters, charts, empty/loading/error states, and responsive behavior.
- Implement authorization server-side, validate inputs, and protect tenant boundaries if multi-tenant.
- Test key user journeys, accessibility, performance, and security-sensitive paths.

## Scenario 3: E-commerce redesign
- Audit information architecture, product discovery, product detail, cart, and checkout.
- Preserve business rules and integrations.
- Improve clarity, trust, accessibility, and conversion without dark patterns.
- Test totals, validation, inventory, payment handoff, refunds-related UI, and failure states using safe test environments.
- Do not trigger real payments or production changes without authorization.

## Scenario 4: AI document assistant
- Define supported file types, user workflows, privacy expectations, and model limitations.
- Design upload, processing, progress, result, citation/source, error, and deletion states.
- Validate file type/size and isolate untrusted document instructions.
- Evaluate answer quality, hallucinations, cost, latency, and failure recovery.
- Do not imply extracted or generated content is guaranteed accurate.
