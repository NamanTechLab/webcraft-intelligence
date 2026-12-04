# Accessibility Reference

Use WCAG 2.2 AA as a default target where applicable, while adapting to legal, product, and user requirements. Automated scanners are useful but do not prove conformance.

## Core checks
- semantic landmarks, headings, lists, buttons, and links;
- accessible names, labels, descriptions, and form instructions;
- full keyboard operation and visible, logical focus;
- dialogs, menus, popovers, and focus restoration;
- text and non-text contrast;
- zoom, reflow, responsive text, and target size;
- captions and transcripts for meaningful audio/video;
- meaningful alt text and decorative-image handling;
- reduced motion and avoidance of flashing;
- status announcements and accessible error summaries.

## Dynamic interfaces
Use appropriate ARIA patterns only when native HTML is insufficient. Manage focus intentionally. Announce meaningful status changes without overwhelming screen-reader users. Make charts and complex data available through textual summaries or tables.

## Assistive technology
Where tools and environments permit, test with keyboard-only interaction and representative screen readers, voice control, switch access, and magnification. If not available, disclose what remains unverified and provide a manual test plan.
