# Components

Load this file for dialog, drawer, popover, menu, nav dropdown, tabs, select, combobox, switch, slider, accordion, tooltip, toast, carousel, table, media, or drag and drop. Prefer a library already in the project (see SKILL.md). Hand-build only when none fits, then follow the APG pattern in full.

## Dialog / modal

Use native `<dialog>` + `showModal()`, label it with `aria-labelledby` pointing at its heading, and use real `<button>`s inside. Restore focus to the trigger **explicitly** on `close` — older WebKit has focus-restoration edge cases. `aria-modal` behaves inconsistently across screen reader and browser pairs. For cross-browser certainty in React, prefer Radix Dialog or Headless UI Dialog.

A modal is labelled, moves focus inside when it opens, keeps Tab and Shift+Tab inside it, closes on Escape, returns focus to its trigger, and makes the background inert. (2.4.3, 2.1.2)

AI failure: a div overlay with no role, no name, no focus trap, no Escape handling, and no focus return.

```html
<button type="button" id="open-settings">Settings</button>
<dialog id="settings" aria-labelledby="settings-title">
  <h2 id="settings-title">Settings</h2>
  <!-- content -->
  <button type="button" id="close-settings">Close</button>
</dialog>
<script>
  const dialog = document.getElementById('settings');
  const opener = document.getElementById('open-settings');
  opener.addEventListener('click', () => dialog.showModal());
  document.getElementById('close-settings').addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => opener.focus());
</script>
```

## Popover / non-modal disclosure

For a non-modal flyout, use the native popover API: a `<button popovertarget="id">` and an element with `popover`. The invoker gets expanded state from the platform, so do not also wire a redundant `aria-expanded` unless you are supporting a browser that lacks popover. Keyboard users move from the invoker into the popover; screen-reader virtual cursor still follows DOM order, so keep the popover near its trigger when you can. Light-dismiss and Escape close it. Do not use popover for a modal task that needs a focus trap — use `<dialog>` instead.

```html
<button type="button" popovertarget="filters">Filters</button>
<div id="filters" popover>
  <!-- filter controls -->
</div>
```

## Site navigation with submenus

Use the disclosure pattern: `<nav aria-label="Main">`, a list of links, and submenu triggers as `<button aria-expanded aria-controls>`. Escape closes the submenu and returns focus to its trigger. Mark the current page with `aria-current="page"`. Not `role="menu"`.

## Application menus

Only here use `role="menu"` / `menuitem`. Follow the APG keyboard rules: arrow keys, Home/End, type-ahead, and Escape returns focus. Prefer a library.

## Tabs

`role="tablist"`, `tab`, and `tabpanel`, with `aria-selected` and `aria-controls`. Arrow keys move between tabs, and there is one tab stop for the whole tab list. Follow the APG pattern or use a library.

## Custom select / listbox / combobox

Prefer native `<select>`. If it has to be custom, use Headless UI Listbox, Radix Select, or React Aria. A correct hand-built version needs around 150 lines of keyboard handling (`aria-expanded`, `aria-activedescendant`, `aria-selected`, arrows, type-ahead, Escape).

## Toggle switch

`<button type="button" role="switch" aria-checked="true|false">` or `<input type="checkbox" role="switch">`, with a visible label. Link the description with `aria-describedby`. A missing description link is the typical failure.

```html
<button type="button" role="switch" aria-checked="false" aria-describedby="dark-mode-hint">
  Dark mode
</button>
<p id="dark-mode-hint">Uses a dark palette across the app.</p>
```

## Slider / range

Prefer `<input type="range">` with a `<label>`. A custom slider needs `role="slider"`, `aria-valuemin`, `aria-valuemax`, `aria-valuenow`, and `aria-valuetext` when the number alone is not meaningful, plus arrow, Page Up/Down, and Home/End keys.

## Accordion / disclosure

Use `<details>/<summary>`, or a heading containing a `<button aria-expanded aria-controls>`.

## Tooltip / toggletip

For a short supplementary description: put `aria-describedby` on the trigger and give the tooltip `role="tooltip"`. It shows on hover **and** on focus. It can be hovered and stays visible while the trigger has focus. Escape or moving focus away closes it, with a short delay after the pointer leaves. Its content is plain text. (1.4.13)

Never put links or other interactive content in a tooltip. Use a click-triggered non-modal dialog or a disclosure instead. Never move focus into a tooltip, and never use `aria-live` for tooltip content. Do not use the `title` attribute. Do not add `title` or `aria-label` to a link just to carry supplementary text.

Definitions inside text should be accessible footnotes, not tooltips. Hint text for a form field goes **below the field**, linked with `aria-describedby`. An icon-only trigger still needs its own `aria-label`.

## Toast / notification

Put toasts in a pre-existing `role="status"` region (or `role="alert"` for errors). Do not auto-dismiss toasts that contain actions, or give users enough time to reach them. (2.2.1)

## Carousel / auto-rotating content

Provide a pause/stop button, and stop rotating on hover and focus. (2.2.2) Give slides labels, and make the previous/next controls real buttons.

## Data tables

Use `<caption>`, `<th scope="col|row">`, and sortable headers as buttons with `aria-sort`. Large or virtualized tables must stay keyboard-reachable and use native table semantics, not canvas or fake scrollbars.

## Media / video

Do not ship autoplaying sound. Any media with speech needs captions; do not treat automatic captions as done until a person has checked names, punctuation, and timing. Provide a transcript when the spoken content matters. Audio description is required when the visuals carry information the soundtrack does not. (1.2.1, 1.2.2, 1.2.3, 1.2.5)

Player controls must be keyboard operable, named, and visible on focus. Native `<video controls>` is a starting point, not a guarantee. Embedded YouTube or Vimeo players are often weaker than the same player on the host site — check the embed, including captions and focus order. Prefer a player that can expose captions, transcripts, and audio description when those tracks exist.

## Drag and drop

Always provide a single-pointer or keyboard alternative, such as "Move up" / "Move down" buttons. (2.5.7)
