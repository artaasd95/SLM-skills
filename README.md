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
| Micro-steps-planner | Plan a change or add a feature with small, clear steps | [`Micro-steps-planner/SKILL.md`](./Micro-steps-planner/SKILL.md) |
| root-cause-investigator | Find the root cause of a bug or problem | [`root-cause-investigator/SKILL.md`](./root-cause-investigator/SKILL.md) |
| Test-runner-analyzer | Analyze test runs and help investigate test failures | [`Test-runner-analyzer/SKILL.md`](./Test-runner-analyzer/SKILL.md) |
| critical-self-review | Review AI output critically to catch lazy reasoning, unstated assumptions, and hidden complexity | [`critical-self-review/SKILL.md`](./critical-self-review/SKILL.md) |
| codebase-reviewer-intent-alignment | Draw out the developer's intent for a codebase, then audit the code against that intent and write an improvement plan | [`codebase-reviewer-intent-alignment/SKILL.md`](./codebase-reviewer-intent-alignment/SKILL.md) |
| repo-layered-documenter | Build layered, evidence-backed engineering documentation for an existing repository | [`repo-layered-documenter/SKILL.md`](./repo-layered-documenter/SKILL.md) |
| module-documenter | Document one module in implementation-level depth, including its algorithms, data, flows, and tests | [`module-documenter/SKILL.md`](./module-documenter/SKILL.md) |

## Banner

The README banner is generated locally by [`assets/generator/generate_banner.py`](./assets/generator/generate_banner.py). See [`assets/generator/README.md`](./assets/generator/README.md) to rebuild it.
