# Review and audit

Load this file when reviewing or auditing existing code or a PR.

## Search patterns

```bash
rg -nP '<(div|span|li|img)\b[^>]*\bon[Cc]lick'                      # clickable non-interactive elements
rg -nP '<img\b(?![^>]*\balt=)'                                      # images without alt
rg -nP 'alt="(image|photo|picture|img|logo|icon)?"'                 # empty or useless alt (verify decorative)
rg -n  'href="#"|href="javascript:'                                 # fake links
rg -n  'outline:\s*(none|0)|outline-none'                           # removed focus rings
rg -n  'role="(menu|menubar|button|navigation|main|banner)"'        # suspicious or redundant roles
rg -nP 'tabindex="[1-9]'                                            # positive tabindex
rg -n  'placeholder='                                               # confirm each has a real label
rg -niP '>(click here|read more|learn more|here|submit)<'           # generic link/button text
rg -n  'eslint-disable.*jsx-a11y'                                   # suppressed a11y rules
```

## Severity scale

- **Blocker:** a task cannot be completed with a keyboard or screen reader. Examples: div buttons, focus traps, unlabeled required fields, a modal you cannot escape.
- **Serious:** missing names or labels, broken landmark or heading structure, contrast failures, errors shown by color only.
- **Moderate:** redundant ARIA, weak alt or link text, a missing reduced-motion guard, targets under 24px.
- **Minor:** best-practice gaps that do not fail a WCAG SC.

## Audit report template

| # | Severity | WCAG SC | Location | Problem (user impact) | Fix |
|---|---|---|---|---|---|

End the report with what was tested automatically, what was tested manually, and what was not tested. Never claim compliance.
