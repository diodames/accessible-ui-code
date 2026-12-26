---
name: accessible-ui-code
description: >-
  Prevents accessibility debt in generated front-end code. Enforces WCAG 2.2 AA:
  semantic HTML, keyboard and screen-reader support, plus an automated and
  semantic check-and-fix loop. Use whenever creating, editing, or reviewing any
  user interface or front-end code (HTML, JSX/TSX, React, Vue, Svelte, Angular,
  templates, CSS, design-system components, email HTML), even when accessibility
  is never mentioned. Not for backend-only code.
---

# Accessible UI code

Make UI that works for keyboard, screen-reader, voice-control, low-vision, cognitive, and motion-sensitive users — not only UI that looks right. Native HTML first. ARIA only fills gaps native HTML cannot. Wrong ARIA is worse than none.

## Quick Reference

| Category | When to Use |
| --- | --- |
| [Components](components.md) | Dialog, popover, nav, menu, tabs, select, switch, slider, accordion, tooltip, toast, carousel, table, media, drag and drop |
| [Forms and auth](forms-and-auth.md) | Labels, errors, autocomplete, password, search, session timeouts |
| [Visual and motion](visual-and-motion.md) | Contrast, focus, reflow, text spacing, color-alone, motion |
| [Verification](verification.md) | Lint, axe, Playwright, CI, manual checks |
| [Review and audit](review-audit.md) | Search patterns, severity, audit report |
| [EU notes](eu-compliance.md) | EAA, statements, overlays — not legal advice |

## Workflow

1. **Reuse** — existing project components, design-system primitives, or a headless library already in `package.json`
2. **Plan the accessibility tree** — for each interactive element: role, accessible name, state, keyboard
3. **Write** — follow the rules below and the matching reference
4. **Automated check** — lint and/or axe when the environment allows; scan every state (collapsed/expanded, open/closed, error/success)
5. **Semantic self-review** — read names, labels, alt, headings, and links out of context
6. **Fix and repeat** — up to 3 rounds. "I followed the rules" is not verification
7. **Hand off** — use the notes format below

## Core principles

### 1. Native HTML first

If a native element does the job, use it. Actions: `<button type="button">` (or `type="submit"`). Navigation: `<a href>`. Never `<div onClick>`, `<span onClick>`, `<a href="#">`, `<a>` without `href`, or `javascript:` URLs. (4.1.2, 2.1.1)

### 2. Reuse before building

Look for the project's accessible components first. For dialog, menu, tabs, select/listbox, combobox, or date picker, use a vetted headless library already in the project, or recommend one: React — Radix UI, Headless UI, React Aria; Vue — Reka UI, Headless UI; Svelte — Bits UI, Melt UI. Hand-build only when none fits, then follow the W3C APG pattern in full. See [components.md](components.md).

### 3. Settle the accessibility tree

For every interactive element, decide four things before writing it: **role**, **accessible name**, **state** (expanded, selected, checked, pressed, current, invalid), and **keyboard behavior**. The visible layer is what AI gets right. The accessibility tree is what it misses.

### 4. Name every control, and leave no placeholders

Icon-only buttons get `aria-label` or visually hidden text; the icon gets `aria-hidden="true"`. If a named control also contains a decorative icon, image, or emoji, hide that decoration (`alt=""` or `aria-hidden="true"`) so it does not leak into the accessible name. If a control has visible text, its accessible name must contain that text (Label in Name). Do not replace visible text with a different `aria-label`. (4.1.2, 2.5.3)

Never ship `alt="image"`, `aria-label="button"`, `"Field 1"`, `"Click here"`, `TODO`, or lorem ipsum in accessible names. When real content needs human knowledge (a product photo's alt text), write the best version possible and flag it in the handoff.

### 5. Forms, images, structure

Every field has a visible `<label>`. A placeholder is never the label. Errors are text, linked with `aria-describedby`, and set `aria-invalid="true"`. Personal-data fields get `autocomplete`. See [forms-and-auth.md](forms-and-auth.md).

Informative images get alt that describes the job the image does, not a generic inventory of pixels. Decorative ones get `alt=""`. Never omit `alt`. A `<figcaption>` does not replace alt: `alt=""` hides the image from assistive technology even when a caption is visible. Do not wrap a lone data table in `<figure>` and drop `<caption>`. AI-generated alt is a first draft. Set `<html lang>` and a descriptive `<title>`. Use landmarks, one `h1`, and never skip heading levels. Link text must make sense on its own. (1.1.1, 3.1.1, 2.4.2, 1.3.1, 2.4.1, 2.4.4)

### 6. ARIA fills gaps; it does not paper over them

Do not duplicate native semantics (`<button role="button">`, `<nav role="navigation">`). Site navigation is `<nav>` + links + disclosure buttons, never `role="menu"` or `menubar`. A widget role (tabs, combobox, listbox, menu, tree, grid) requires its full APG keyboard pattern — or a library. Never put `aria-hidden="true"` on a focusable element or an ancestor of one. Expose state with `aria-expanded`, `aria-pressed`, `aria-checked`, `aria-selected`, `aria-current="page"`. Async status goes in `role="status"` or `aria-live="polite"`; `role="alert"` only for urgent errors. (4.1.2, 4.1.3)

Never use positive `tabindex`. Use `tabindex="0"` only on a custom widget that also has a role and full keyboard support. Every pointer action has a keyboard path. Targets are at least 24×24 CSS px, or have enough spacing. Keep live regions in the DOM before updating their text. (2.4.3, 2.1.1, 2.5.7, 2.5.8, 4.1.3)

### 7. Visual and motion

Text contrast at least 4.5:1 (3:1 large text). UI parts, icons, and focus rings at least 3:1. Check light and dark. Focus is always visible (`:focus-visible`). Never use color as the only signal. Layout works at 320 CSS px, 200% text zoom, and user text-spacing overrides. Spatial motion respects `prefers-reduced-motion`. See [visual-and-motion.md](visual-and-motion.md).

## Top-six gate

Check these every time. They cause most real-world failures:

1. Contrast
2. Alt text
3. Form labels
4. Empty links
5. Empty buttons
6. Page `lang`

## Semantic self-review

Automated tools cannot do this. Read every accessible name, label, alt text, heading, and link as a screen-reader user would hear them, out of context, and fix any that are:

- **Generic buttons** — "Submit", "Click", "OK" when a specific action exists. Name the action: "Place order", "Save address"
- **Vague links** — "Read more", "Learn more", "Here". Add the destination or topic
- **Useless alt** — "image", "photo", the file name, or a repeat of the caption
- **Generic labels** — "Field 1", "Input", "Enter text"
- **Generic or wrong ARIA text** — `aria-label="button"`, or a label that does not match the control
- **Headings that do not describe their section**
- **Leftover placeholders or TODOs** in accessible names

## Anti-patterns

| Mistake | Fix |
| --- | --- |
| `<div onClick>` / `<span onClick>` | `<button>` for actions, `<a href>` for navigation |
| Placeholder as the only label | Visible `<label for>` |
| `role="menu"` on site navigation | `<nav>` + links + disclosure buttons |
| `outline: none` with no replacement | `:focus-visible` ring |
| Overlay / accessibility widget as a fix | Fix the code |
| `eslint-disable` on a jsx-a11y rule | Fix the markup |
| Hand-rolled combobox when a library exists | Use the project's primitive or recommend one |
| "Fully accessible" / "WCAG compliant" | Report what was checked and what was not |

## Never

- Never add an overlay or widget as an accessibility fix. Fix the code.
- Never add ARIA to native elements that already have the semantics.
- Never disable a11y lint rules to get a green build.
- Never claim "fully accessible", "WCAG compliant", or "ADA/EAA compliant."
- Never hand-roll a complex widget when the project already has an accessible primitive for it.

## Always-on backup

Skills load on demand, and inline completions skip them. If the repo has `CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`, or `.cursor/rules/*`, and none of them mentions accessibility, **offer** to add one line. Do not write it silently:

> For any UI or front-end work, follow the accessible-ui-code skill (WCAG 2.2 AA): native HTML first, run the a11y check loop, never claim compliance.

## Handoff

End every UI deliverable with a short block, five to ten lines:

```
Accessibility notes
- Handled: <key decisions, e.g. "native <dialog>, focus returns to trigger, switch uses role=switch">
- Checked: <what ran: eslint-jsx-a11y ✓, axe (Playwright) ✓ 0 violations / not run because …>
- Needs your input: <alt text for product photos, error copy, etc.>
- Manual checks left: keyboard-only pass, screen reader (NVDA/VoiceOver), 200% zoom + 320px, reduced motion
- Exceptions: <any deliberate deviation + reason, or "none">
```

Record what was checked, how, what was not checked, and which manual tests remain. Record any deliberate exception and why.

## Review checklist

- [ ] Native elements used; no clickable divs/spans
- [ ] Every control has a real accessible name; no placeholders
- [ ] Forms have visible labels; errors are text + `aria-invalid` + `aria-describedby`
- [ ] Images have purposeful alt or `alt=""`; page has `lang`
- [ ] Top-six gate passed
- [ ] Semantic names read well out of context
- [ ] Automated check run when the environment allows; looped up to 3 rounds
- [ ] Handoff notes included; no compliance claim

## Reference files

- [components.md](components.md) — dialog, popover, nav, menu, tabs, select, switch, slider, accordion, tooltip, toast, carousel, table, media, drag and drop
- [forms-and-auth.md](forms-and-auth.md) — labels, errors, autocomplete, password, search, timeouts
- [visual-and-motion.md](visual-and-motion.md) — contrast, focus, reflow, motion
- [verification.md](verification.md) — lint, tests, CI, manual checks
- [review-audit.md](review-audit.md) — review search patterns, severity, report template
- [eu-compliance.md](eu-compliance.md) — EAA / EN 301 549 notes; not legal advice
