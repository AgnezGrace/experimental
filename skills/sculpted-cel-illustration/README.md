# Sculpted Cel Illustration

A portable Agent Skills package for creating and revising expressive 2D artwork with deliberate shapes, flat color planes, crisp shadows, and selective detail. It is not tied to a named visual source, specific generator, or personal identity.

## Install
Extract the ZIP, keeping the `sculpted-cel-illustration/` directory intact. Install the whole folder (not just this README) in a skill discovery directory supported by your agent.

- Repository distribution: place it at `skills/sculpted-cel-illustration/SKILL.md` or publish the folder as a repository root with `SKILL.md` directly inside.
- CLI: from the extracted folder's parent, if the Vercel skills CLI is available, try `npx skills add ./sculpted-cel-illustration --skill sculpted-cel-illustration`. Review the installation target and any package execution prompts. The archive itself does not install anything.
- Claude Code: place the folder in `.claude/skills/` in the project, or `~/.claude/skills/` for personal use where supported.
- Codex: place the folder in `.agents/skills/` in the project or the skill directory documented by your client. The optional `agents/openai.yaml` supplies interface metadata.
- Other products: use the native skill import if supported; if no skill loader exists, supply `SKILL.md` as instructions and attach only the references it requests. This is manual prompting, not automatic skill discovery.

Reload or refresh skills if the client requires it. Check that the skill name appears and explicitly invoke it once, for example: `Use sculpted-cel-illustration to draw a full-body traveler with clean cel shading.` Then test automatic activation on a new session with a relevant request. Do not assume all clients support the same paths or image tools.

## Package layout
`SKILL.md` is the discovery and runtime entry. `references/` contains optional technique and review guides. `agents/` is optional client metadata. `scripts/` contains local developer checks, not an image engine. `evals/` contains reproducible text cases and an evaluation plan, not runtime requirements.

## Validate
With Python 3.9+ and PyYAML installed, from the skill root:

```sh
python scripts/validate.py
python scripts/test_validate.py
python scripts/check_cases.py
```

Optional official format check (install the reference validator separately): `skills-ref validate .`.

For actual model testing follow `evals/PROTOCOL.md`. No image generation, network access, or execution permission is required to read this skill. Rendering requires an agent with an appropriate image tool. The local checks do not test model activation or image quality.

## Design sources (loading and evaluation conventions)
- Agent Skills specification: https://agentskills.io/specification
- OpenAI skill creator: https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md
- OpenAI interface metadata: https://github.com/openai/skills/blob/main/skills/.system/skill-creator/references/openai_yaml.md
- Anthropic skill creator: https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
- Vercel skills discovery: https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md

The illustration instructions are original technical guidance. The sources inform packaging and evaluation, not a copied art style. No license is assigned on behalf of the recipient; choose a license before public redistribution if desired.
