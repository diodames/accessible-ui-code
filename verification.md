# Verification

Five layers: project rules, lint, runtime tests, a CI gate, and accessible component libraries. Each layer misses things, so use all of them **plus** manual testing. Automated tools catch structure, not meaning. A clean axe or lint run is not coverage of accessible names, captions, keyboard paths, or whether the UI makes sense.

## Layer 1: project rules

See the always-on backup in SKILL.md. One line in the agent config file pointing to this skill.

## Layer 2: lint

Lint catches structure only. It cannot see runtime state or the computed accessibility tree.

- React: `eslint-plugin-jsx-a11y`. Use the strict flat config, and fail CI on any warning.

```js
// eslint.config.js
import jsxA11y from 'eslint-plugin-jsx-a11y';
export default [jsxA11y.flatConfigs.strict];
```

Key rules: `click-events-have-key-events`, `no-static-element-interactions`, `no-noninteractive-element-interactions`, `interactive-supports-focus`, `label-has-associated-control`, `alt-text`, `anchor-is-valid`, `aria-props`, `aria-proptypes`, `role-has-required-aria-props`, `role-supports-aria-props`, `no-redundant-roles`.

- Vue: `eslint-plugin-vuejs-accessibility`.
- Svelte: the compiler's built-in a11y warnings, treated as errors in CI.
- Angular: the template accessibility config from `angular-eslint`.

## Layer 3: runtime tests

axe catches structure, not meaning, focus order, live-region timing, voice control, or cognitive load. It also checks a single moment in time, so **test every state** and wait for transitions to finish.

Component level: `jest-axe` or `vitest-axe` with Testing Library. jsdom cannot compute contrast, so check contrast in the browser (Playwright). Query by role and name (`getByRole('button', { name: 'Save address' })`), never by `getByTestId`. Role-based tests fail when semantics are wrong.

```tsx
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { axe, toHaveNoViolations } from 'jest-axe';
expect.extend(toHaveNoViolations);

test('account section is accessible collapsed and expanded', async () => {
  const user = userEvent.setup();
  const { container } = render(<Sidebar />);
  expect(await axe(container)).toHaveNoViolations();
  const toggle = screen.getByRole('button', { name: 'Account' });
  await user.click(toggle);
  expect(toggle).toHaveAttribute('aria-expanded', 'true');
  expect(await axe(container)).toHaveNoViolations();
});
```

Page level: `@axe-core/playwright` with WCAG 2.2 AA tags, plus keyboard tests.

```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('home has no detectable a11y violations @a11y', async ({ page }) => {
  await page.goto('/');
  const { violations } = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
    .analyze();
  expect(violations).toEqual([]);
});

test('settings dialog: Escape closes and focus returns @a11y', async ({ page }) => {
  await page.goto('/');
  const trigger = page.getByRole('button', { name: 'Settings' });
  await trigger.click();
  await expect(page.getByRole('dialog', { name: 'Settings' })).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(page.getByRole('dialog', { name: 'Settings' })).toBeHidden();
  await expect(trigger).toBeFocused();
});
```

## Layer 4: CI gate

Make lint, unit tests, and `@a11y` Playwright jobs required checks on pull requests so failures block the merge.

## Layer 5: accessible primitives

Headless libraries keep ARIA and keyboard logic away from the model, so AI only does the styling.

## Agent loop

When a shell, a browser, or an axe MCP server is available:

1. Render the page.
2. Run axe.
3. Feed the violations back.
4. Fix them.
5. Re-run.

Feedback loops beat prompt wording. Re-test whenever the model, prompt, or design system changes.

## Manual checks

Always list them in the handoff:

- **Keyboard only:** Tab, Shift+Tab, Enter, Space, Escape, and arrow keys inside widgets. Focus is visible, the order is logical, and nothing traps focus.
- **Screen reader:** NVDA + Firefox or Chrome on Windows, VoiceOver + Safari on macOS and iOS, and TalkBack on Android.
- **Zoom** to 200% and 400%, and a 320px viewport.
- **OS reduced-motion** setting turned on.
- **Forced colors / contrast themes:** Windows contrast themes, Firefox custom colors, or Chromium's forced-colors emulation. Focus rings, icons, and borders must remain visible.
- **Content quality:** alt text, link text, and error messages make sense. Decorative icons and emoji inside named controls are silent. Captioned images still need alt.
- **Voice control:** "click <visible label>" works. The accessible name must include the visible label.
- **Media:** captions are present and readable; player controls work from the keyboard; embeds are checked, not assumed.
- **Names:** icon-only and text-plus-icon controls announce the action, not the glyph.
