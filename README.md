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

For now, these are the three initial skills and their expected repository paths:

| Skill | Purpose | Link |
| --- | --- | --- |
| Micro-steps-planner | Plan a change or add a feature with small, clear steps | [`Micro-steps-planner/SKILL.md`](./Micro-steps-planner/SKILL.md) |
| root-cause-investigator | Find the root cause of a bug or problem | [`root-cause-investigator/SKILL.md`](./root-cause-investigator/SKILL.md) |
| Test-runner-analyzer | Analyze test runs and help investigate test failures | [`Test-runner-analyzer/SKILL.md`](./Test-runner-analyzer/SKILL.md) |
