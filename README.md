<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/github_banners/readme_banner_1600x400_dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/github_banners/readme_banner_1600x400_light.svg">
    <img alt="SLM-skills" src="./assets/github_banners/readme_banner_1600x400_light.png" width="100%">
  </picture>
</p>

# SLM-skills

`SLM-skills` is a simple project for storing and publishing compact agent skills for small models, local models, and lightweight coding agents.

Repository: [github.com/artaasd95/SLM-skills](https://github.com/artaasd95/SLM-skills)

## What this project is

- A collection of simple skill files written in Markdown
- Designed for small coding agents, local models, and simple harnesses
- No plugin required
- No installation required
- Easy to copy, reuse, and adapt

The initial focus is compatibility with OpenCode, but the skills are intended to stay compatible with any simple harness and coding tools.

## Installation

Install skills directly from this repository with the [skills CLI](https://github.com/vercel-labs/skills). It requires [Node.js](https://nodejs.org/) 22.20 or newer. `npx` downloads and runs the CLI, so you don't need to install it permanently.

By default, skills are installed into the current project. Run these commands from your project's root directory.

### See available skills

```bash
npx skills add artaasd95/SLM-skills --list
```

### Install interactively

```bash
npx skills add artaasd95/SLM-skills
```

### Install one skill

Use the skill's name from the [Current skills](#current-skills) table.

```bash
npx skills add artaasd95/SLM-skills --skill microstep-planner
```

### Install for a specific agent

For OpenCode:

```bash
npx skills add artaasd95/SLM-skills -a opencode
```

Install one skill for OpenCode without confirmation prompts:

```bash
npx skills add artaasd95/SLM-skills --skill microstep-planner -a opencode -y
```

Install all skills for OpenCode:

```bash
npx skills add artaasd95/SLM-skills --skill '*' -a opencode -y
```

To target several agents, repeat `-a`, for example `-a opencode -a claude-code`. Other agent identifiers are listed in the [supported agents documentation](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). OpenCode reads project skills from `.agents/skills/`.

### Install globally

Use `-g` to make skills available across all of your projects:

```bash
npx skills add artaasd95/SLM-skills -g
```

For a global OpenCode installation:

```bash
npx skills add artaasd95/SLM-skills --skill microstep-planner -g -a opencode -y
```

### List installed skills

```bash
npx skills list
```

For global skills:

```bash
npx skills list -g
```

### Update skills

Check for updates without changing anything:

```bash
npx skills check
```

Update installed skills:

```bash
npx skills update
```

To limit the update to project skills or global skills:

```bash
npx skills update -p
npx skills update -g
```

### Remove skills

Remove one project skill:

```bash
npx skills remove microstep-planner
```

Remove a global skill:

```bash
npx skills remove --global microstep-planner
```

Remove all project skills installed from this repository:

```bash
npx skills remove artaasd95/SLM-skills
```

### Optional copy mode and telemetry

- Add `--copy` to an `add` command to copy files into agent directories instead of linking them.
- The CLI sends anonymous usage telemetry. Set the environment variable `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` to disable telemetry and security-audit requests. See the [telemetry details](https://github.com/vercel-labs/skills/blob/main/docs/troubleshooting.md#telemetry).

See the [CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for all options.

## How to use it

Use any skill you want from this repository.

Each skill lives in its own folder and uses the same simple structure:

- `skill-name/SKILL.md`

You can copy a skill file into your own setup, adapt the frontmatter if your harness expects a slightly different YAML format, and use it with your preferred lightweight agent workflow.

These skills are intentionally simple and compact, and the collection will grow gradually over time.

## Current skills

These are the skills in this repository and their expected repository paths:

| Skill | Purpose | Link |
| --- | --- | --- |
| microstep-planner | Plan a change or add a feature with small, clear steps | [`microstep-planner/SKILL.md`](./microstep-planner/SKILL.md) |
| root-cause-investigator | Find the root cause of a bug or problem | [`root-cause-investigator/SKILL.md`](./root-cause-investigator/SKILL.md) |
| test-runner-analyzer | Analyze test runs and help investigate test failures | [`test-runner-analyzer/SKILL.md`](./test-runner-analyzer/SKILL.md) |
| critical-self-review | Review AI output critically to catch lazy reasoning, unstated assumptions, and hidden complexity | [`critical-self-review/SKILL.md`](./critical-self-review/SKILL.md) |
| codebase-reviewer-intent-alignment | Draw out the developer's intent for a codebase, then audit the code against that intent and write an improvement plan | [`codebase-reviewer-intent-alignment/SKILL.md`](./codebase-reviewer-intent-alignment/SKILL.md) |
| repo-layered-documenter | Build layered, evidence-backed engineering documentation for an existing repository | [`repo-layered-documenter/SKILL.md`](./repo-layered-documenter/SKILL.md) |
| module-documenter | Document one module in implementation-level depth, including its algorithms, data, flows, and tests | [`module-documenter/SKILL.md`](./module-documenter/SKILL.md) |
| linkedin-content | Set a content strategy, then plan, draft, and review LinkedIn posts and carousels for any creator or topic | [`linkedin-content/SKILL.md`](./linkedin-content/SKILL.md) |
| youtube-content | Generate and develop YouTube video ideas, titles, thumbnail concepts, hooks, and script outlines for any creator or topic | [`youtube-content/SKILL.md`](./youtube-content/SKILL.md) |

## Banner

The README banner is generated locally by [`assets/generator/generate_banner.py`](./assets/generator/generate_banner.py). See [`assets/generator/README.md`](./assets/generator/README.md) to rebuild it.
