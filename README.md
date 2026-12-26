[![skills.sh](https://skills.sh/b/diodames/accessible-ui-code)](https://skills.sh/diodames/accessible-ui-code)

An agent skill that keeps generated UI usable with a keyboard, a screen reader, and zoom.

It teaches agents to start with native HTML, plan the accessibility tree, and run a check-and-fix loop against WCAG 2.2 AA — the same bar described on [martinandrle.com](https://martinandrle.com/skills/accessibility.html).

## Install

```bash
npx skills add diodames/accessible-ui-code
```

Works with Claude Code, Codex, Cursor Agent, and other agents that support the open skills format. After install, ask the agent to build or review any interface. The skill should still load when nobody mentions accessibility.

## What it covers

- **Native HTML first** — `<button>` for actions, `<a href>` for navigation; ARIA only fills gaps
- **Accessibility tree** — role, name, state, and keyboard for every control
- **Check-and-fix loop** — lint or axe when possible, then a semantic review of names, labels, alt, and links
- **Honest handoff** — report what ran and what still needs a person; never claim compliance

## Keeping the skill current

Kerning (`kerningdigest.com`) is the discovery feed. A weekly collector writes unseen accessibility candidates; proposed rule changes land as pull requests. See `.cursor/skills/updating-accessible-ui-code/SKILL.md`.

## Learn more

[martinandrle.com/skills/accessibility](https://martinandrle.com/skills/accessibility.html)
