# Specialized Product Patterns

Use only the sections relevant to the product. These are capability patterns, not mandatory features.

## E-commerce and commerce
Catalog, discovery, product detail, cart, checkout, payment provider, inventory, orders, shipping, tax, refunds, customer accounts, fraud controls, and operational workflows. Prioritize clear pricing, accessible checkout, payment security, and honest policies.

## CMS and content platforms
Choose traditional, headless, or custom CMS based on editorial workflows, content model, localization, roles, preview, publishing, SEO, and maintenance. Keep editor experience and public presentation aligned.

## AI-powered web applications
Evaluate model/API choice, prompting, retrieval, vector search, agents, tools, voice, images, and document processing as needed. Address hallucinations, evaluation, prompt injection, privacy, latency, cost, rate limits, human review, and graceful failure. Never claim model output is inherently correct.

## PWA and offline-first
Use installability, service workers, caching, local persistence, background sync, and offline queues only where they improve the product. Define conflict resolution, stale-data indicators, storage limits, and recovery.

## Collaboration and workflow builders
Plan roles, shared workspaces, live presence, concurrency, comments, history, workflow nodes, triggers, conditions, execution logs, retries, and permission boundaries. Use real-time complexity only when required.

## Files and documents
Plan safe upload/download, previews, conversion, generation, extraction, versioning, search, access control, retention, malware scanning where appropriate, and storage costs. Preserve file integrity and clearly report conversion limitations.

## Maps and geospatial
Choose mapping providers based on coverage, licensing, cost, data needs, and privacy. Handle geolocation permission, accuracy, fallback, route data, geofencing, and spatial query performance.

## Audio, video, and streaming
Evaluate browser support, WebRTC or streaming architecture, recording consent, bandwidth adaptation, permissions, captions, transcripts, moderation, and recovery from network interruption.

## IoT and hardware
Use authenticated device communication, secure provisioning, telemetry validation, network-failure handling, firmware/device compatibility, and safety boundaries. Physical-world actions require explicit authorization and safe defaults.

## Scientific and financial tools
Validate formulas, units, precision, rounding, time zones, edge cases, and numerical stability. Independently verify important calculations. Clearly label assumptions and model limitations.

## Enterprise systems
Model organizational hierarchy, granular permissions, approval chains, audit trails, integrations, data isolation, and operational ownership. Avoid enterprise complexity when the project does not need it.
