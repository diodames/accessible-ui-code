# Watchlist

Recheck these on later Kerning passes. Do not change the skill's WCAG 2.2 AA bar until the underlying standard, browser support, or assistive-technology support actually changes.

## Standards

- **WCAG 3** — still a work in progress. Core requirements are expected to land near WCAG 2.2 AA, but conformance is not a drop-in replacement. Source: [TetraLogical, 15 Oct 2026](https://tetralogical.com/blog/2026/10/15/wcag3/).
- **EN 301 549 v4.1.1** — published 2 Sep 2026 with WCAG 2.2 AA; presumed-standard status still depends on Official Journal citation. See [eu-compliance.md](../eu-compliance.md).
- **ADA Title II web rule** — US state and local government technical standard. Watch for deadline or exception changes that would alter what agents tell public-sector teams. Not legal advice. Source: [UX Collective explainer](https://uxdesign.cc/dojs-ada-title-ii-web-accessibility-rule-explained-deadlines-exceptions-and-other-exceptions-8f628dd6a980).

## Platform and AT support

- **Accessibility Compat Data (ACD)** — machine-readable browser + screen reader support. Still early; keep manual NVDA/VoiceOver checks. [acd.lolaslab.co](https://acd.lolaslab.co).
- **`focusgroup` and `headingoffset`** — promising HTML, not yet the default recommendation. Prefer native widgets, real heading levels, and APG patterns until support is reliable. Source: [24a11y, four new HTML features](https://www.24a11y.com/2026/the-accessibility-of-four-new-elements-and-attributes-in-html/).
- **`<meta name="text-scale" content="scale">`** — lets mobile Chromium honor the OS font size. Safari and Firefox ignore it. Recheck before requiring it. Source: [HTMHell](https://www.htmhell.dev/adventcalendar/2026/19/).
- **`hidden="until-found"`** — find-in-page support is broader, but Safari still has scroll-to-match gaps, and reader mode keeps the content hidden.
- **Haptic feedback** — useful for deaf and hard-of-hearing users on mobile and wearables. WCAG 2.2 does not treat haptics as a web success criterion.
- **SVG maps and Kerf / SpotCheck** — interesting patterns and tools from the December pool. Recheck before adding a components section or a verification tool.
- **WCAG 3 plain language / nested clauses** — still draft. Do not change the skill's writing rules until WCAG 3 is a published standard.

## Tools

- New agent or CI accessibility tools that appear in Kerning. Adopt them in [verification.md](../verification.md) only after they check meaning or keyboard behavior, not just another overlay score.
