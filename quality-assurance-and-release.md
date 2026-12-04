# Quality Assurance and Release Reference

## Test strategy
Select tests proportionate to risk:
- unit tests for deterministic logic;
- integration tests for service and data boundaries;
- end-to-end tests for critical user journeys;
- API contract tests;
- accessibility checks;
- dependency/security scans;
- performance checks;
- manual exploratory and visual review.

Use existing project tooling where possible. Do not add a large test stack for a trivial change without reason.

## Browser and visual verification
When browser tools are available, launch the actual application and inspect relevant routes, viewport sizes, navigation, forms, dialogs, interactions, and error/empty/loading states. Capture screenshots when useful. Fix and retest discrepancies. If browser tools are unavailable, say so and provide reproducible manual steps.

## Release readiness
Verify build, tests, configuration, environment variables, migrations, secrets, backups, monitoring, domain/TLS, and rollback plan as relevant. Separate staging verification from production deployment.

## Deployment safety
Do not deploy, change DNS, rotate production credentials, run destructive migrations, or trigger user-impacting rollouts without authorization. Explain risks and recovery options.

## Incidents and operations
Use logs, metrics, traces, and alerts proportionate to scale. Protect sensitive log fields. Triage severity, stabilize service, identify root cause, recover safely, and record follow-up actions. Do not claim monitoring exists unless it is configured and verified.
