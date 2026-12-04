# Backend, Data, and Integrations Reference

## APIs
Choose REST, GraphQL, RPC, events, or a hybrid based on consumers and data needs. Define contracts, validation, authentication, authorization, rate limits, error semantics, versioning, documentation, and tests.

## Databases
Choose relational, document, key-value, search, vector, or other storage based on query patterns and consistency requirements. Plan schema, integrity, indexes, transactions, migrations, access controls, backups, and recovery. Test migrations on safe data before production.

## Identity and permissions
Separate authentication (who the user is) from authorization (what they may do). Use least privilege, secure sessions/tokens, appropriate password handling, account recovery, and server-side permission checks. Never rely only on hiding UI controls.

## SaaS and multi-tenancy
Choose single-tenant or multi-tenant architecture deliberately. Enforce tenant isolation at every data and service boundary. Model organizations, memberships, roles, invitations, quotas, and billing only when needed. Test cross-tenant access denial.

## Real-time and collaboration
Choose polling, server-sent events, WebSockets, or another protocol based on latency, scale, directionality, and infrastructure. Plan reconnection, ordering, conflict resolution, idempotency, presence, authorization, and offline behavior.

## Integrations and automation
Use official APIs and documented auth flows. Protect credentials, validate webhook signatures, handle retries/idempotency, rate limits, timeouts, observability, and partial failure. Human approval is required for consequential external actions.

## Import and export
Validate file type and size, parse safely, map fields explicitly, detect duplicates, report row-level errors, preserve encoding and data types, and protect against formula injection where relevant. Use streaming/background jobs for large files. Confirm before destructive overwrite or bulk deletion.

## Data visualization
Use truthful scales, labels, units, source dates, accessible color/labels, and responsive interaction. Clearly identify sample, synthetic, incomplete, or stale data.
