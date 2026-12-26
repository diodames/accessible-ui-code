# Visual and motion

Load this file for theming, colors, focus styles, animation, or responsive layout.

## Contrast

Text needs 4.5:1. Large text (24px, or 18.66px bold) needs 3:1. Non-text elements (input borders, icons, focus rings, chart lines) need 3:1. Check hover, disabled-looking, placeholder, and dark-mode states. Low contrast is the most common failure on the web. (1.4.3, 1.4.11)

## Focus

Never write `outline: none` without a replacement. Use:

```css
:focus-visible {
  outline: 3px solid var(--focus-ring);
  outline-offset: 2px;
}
```

The ring needs 3:1 against nearby colors. Prefer `outline` over a `box-shadow`-only ring: shadows disappear in forced-colors mode and wrap poorly on multi-line links. Sticky headers and cookie banners must not cover the focused element. Use `scroll-padding-top` for sticky headers. Check the page in forced-colors / contrast-theme mode. (2.4.7, 2.4.11, 1.4.11)

## Color alone

Errors, required fields, status, and inline links need a second cue (an icon, text, or underline). (1.4.1)

## Reflow and zoom

No horizontal scrolling at 320 CSS px, and nothing clipped at 200% or 400% zoom. Use relative units, and avoid fixed heights on text containers. Respect user text spacing (line height 1.5, paragraph spacing 2×, letter spacing 0.12em, word spacing 0.16em). (1.4.10, 1.4.4, 1.4.12)

## Motion

Guard spatial motion (transforms, position, scale, parallax, auto-scroll) with `prefers-reduced-motion`. In Tailwind, use `motion-safe:` / `motion-reduce:`. Simple color or opacity transitions do not need a guard. WCAG 2.3.3 is AAA; treat this as required.

No flashing more than 3 times per second. (2.3.1) Auto-playing background video needs a pause control, and text must never sit on video without enough contrast. (2.2.2) Spoken video also needs captions; see the media section in [components.md](components.md).

```css
@media (prefers-reduced-motion: no-preference) {
  .card { transition: transform 200ms ease; }
  .card:hover { transform: translateY(-4px); }
}
```
