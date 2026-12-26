# Forms and auth

Load this file for any form, login, sign-up, checkout, password, search, or session timeout.

## Labels

Use a visible `<label for>`. If a design truly needs a hidden label (a search field), use a visually hidden `<label>`. Use `aria-label` only when no text is possible, and the name must still describe the purpose. Fields without a visible label score poorly — check them twice. (1.3.1, 3.3.2)

```css
.visually-hidden {
  position: absolute !important; width: 1px; height: 1px; padding: 0; margin: -1px;
  overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0;
}
```

## Help text

Goes below the field, linked with `aria-describedby`. When there are several descriptions, list their IDs separated by spaces.

## Errors

Name the field and the fix: "Enter a date in the format DD.MM.YYYY," not "Invalid input." Set `aria-invalid="true"` and link the message with `aria-describedby`. On submit, show an error summary at the top with links to each field, and move focus to the summary (or to the first invalid field). Never use color alone to show an error. (3.3.1, 3.3.3)

## Required fields

Mark them in the visible label text (for example "(required)") and with the `required` attribute.

## Autocomplete

Use `name`, `given-name`, `email`, `tel`, `street-address`, `postal-code`, `cc-number`, `one-time-code`, and so on. (1.3.5)

## Password fields

Use `autocomplete="current-password"` or `"new-password"`, and allow paste. (3.3.8) A "Show password" control is a `<button type="button" aria-pressed>` with a clear name. Show password requirements **before** the user types, linked with `aria-describedby`. Never use puzzle CAPTCHAs without an accessible alternative. (3.3.8)

```html
<label for="password">Password</label>
<input id="password" name="password" type="password" autocomplete="current-password" />
<button type="button" aria-pressed="false">Show password</button>
```

## Search fields

Wrap them in `<search>` (or a `<form role="search">`). Use `type="search"`, a label (visible or visually hidden), and a submit button with a name. Announce the result count through `role="status"`.

## Multi-step and checkout

Do not ask again for information already entered, such as the shipping address for billing. Offer "same as shipping." (3.3.7)

If the product offers help, contact, or chat, keep that mechanism in the same relative place across pages in the flow. (3.2.6)

## Session timeouts

Avoid time limits that are not needed. Browsing, news, and shopping do not need them. Justified cases: ticket holds, shared computers, timed exams (with extended time available).

Tell users the time limit up front, and say whether it can be changed. Warn **at least 2 minutes** before expiry. WCAG's minimum is 20 seconds to respond; aim far higher. Let users extend with one click ("Stay signed in"), or turn the limit off. (2.2.1)

Announce the warning **once**, through a dialog or a single live-region message. Never announce a countdown every second. Update the visible countdown without announcing each tick.

Auto-save progress (`sessionStorage`, `localStorage`, or the server). Restore it after the user signs in again, and offer "Continue where you left off." Never store passwords or payment data in browser storage.
