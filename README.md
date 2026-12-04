# WebCraft Intelligence

**A universal Claude Code skill for web design, UI/UX, frontend, backend, and full-stack product engineering.**

WebCraft Intelligence helps Claude Code plan, research, design, build, audit, test, optimize, document, and prepare web products for release. It adapts its workflow to the project rather than forcing every project through the same stack or process.

## What it covers

- Websites, landing pages, portfolios, e-commerce, SaaS, dashboards, admin tools, internal apps, AI products, CMS, and utilities
- Product discovery, UX research, visual direction, design systems, responsive design, and motion
- Frontend, backend, APIs, databases, authentication, integrations, and real-time features
- Accessibility, security, privacy, SEO, performance, analytics, and conversion optimization
- Testing, browser-based visual verification, deployment readiness, documentation, and handover
- Specialized patterns for PWA/offline apps, multi-tenant SaaS, collaboration, workflow builders, files, media, maps, IoT, and more

The skill is adaptive: a small portfolio should stay simple; a complex SaaS product may need a full product, architecture, security, and release workflow.

## Install

### Personal installation (available across your Claude Code projects)

Copy the `webcraft-intelligence` folder into:

```text
~/.claude/skills/webcraft-intelligence/
```

The final structure should include:

```text
~/.claude/skills/webcraft-intelligence/SKILL.md
~/.claude/skills/webcraft-intelligence/references/
~/.claude/skills/webcraft-intelligence/examples/
```

### Project installation (available only in one repository)

Copy the folder into:

```text
your-project/.claude/skills/webcraft-intelligence/
```

Commit it if the rest of the project team should use it.

> Claude Code reads skills from supported skill directories. Do not put this folder directly in the project root and expect it to load automatically.

## Use

### Automatic

Ask Claude Code for a relevant task, for example:

- "Build a responsive website for my design studio."
- "Audit this dashboard and redesign its navigation."
- "Create a secure multi-tenant SaaS starter."
- "Improve this page's accessibility and Core Web Vitals."
- "Review this e-commerce checkout flow."

The skill description tells Claude when the skill is relevant. Automatic invocation is model-selected, so it is not a hard guarantee for every ambiguous request.

### Manual

Invoke it directly:

```text
/webcraft-intelligence
```

You can also add your task after the command:

```text
/webcraft-intelligence Design and build a premium portfolio website for a photographer.
```

## Repository structure

```text
WebCraft-Intelligence/
├── SKILL.md
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── references/
├── examples/
└── scripts/
    └── validate_skill.py
```

`SKILL.md` is the concise entry point. It links to focused reference files so Claude can load only the guidance relevant to the current task.

## Safety and limitations

- The skill does not grant tools, network access, credentials, or permissions that Claude Code does not already have.
- It does not guarantee production readiness, security certification, legal compliance, search rankings, or accessibility conformance.
- It requires approval for consequential or destructive actions, paid commitments, and unauthorized production changes.
- Always review a third-party skill before installing it in a sensitive repository.

## License

MIT. See [LICENSE](LICENSE).
