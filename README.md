# design101

This repo carries **Design 101**, a design skill for AI coding agents. It builds websites, landing pages, web apps, dashboards and iOS app screens that look hand-designed, not AI-generated.

The skill lives in [`.claude/skills/design101/`](.claude/skills/design101/SKILL.md).

## Install

**Claude Code, in this repo:** nothing to do. Claude Code loads skills from `.claude/skills/` automatically. Open the repo and ask for a design.

**Claude Code, in another project:** copy the folder into that project, or into your user skills so every project gets it:

```bash
# one project
mkdir -p /path/to/project/.claude/skills && cp -r .claude/skills/design101 /path/to/project/.claude/skills/

# every project
mkdir -p ~/.claude/skills && cp -r .claude/skills/design101 ~/.claude/skills/
```

**Any other agent:** point it at `.claude/skills/design101/SKILL.md` and tell it to follow that file. SKILL.md is the entry point, and it links to everything else in the folder.

## Use

Ask for the thing you want, for example:

> Use the Design 101 skill and build me a landing page for a small coffee roaster.

> Install the Design 101 skill from this repo, then design the onboarding screens for a budgeting app.

The skill asks a few option-based questions, writes a short brief, builds, then runs its own slop audit (`scripts/slop_check.py` and screenshots via `scripts/shoot.js`) and fixes what it finds before handing off.

## Hard rules the skill enforces

1. Icons, never emoji.
2. Squircles, never plain rounded rectangles.
3. No pink, purple or glitch effects.
4. No status dots, no monospace labels.
5. No italic text, serif italics included, unless you ask for it.

## What's in the folder

| Path | What it is |
|---|---|
| `SKILL.md` | The workflow and the hard rules. Start here. |
| `references/` | Intake questions, the 10 visual directions, components, imagery, the anti-slop rules, and notes on every reference post. |
| `assets/refs/` | Contact sheets of the 38 reference posts. |
| `assets/squircle.css`, `assets/squircle.js` | Squircle corners for web builds. |
| `scripts/slop_check.py` | Linter for AI-slop tells and the hard rules. |
| `scripts/shoot.js` | Playwright screenshots at desktop and mobile widths. |
