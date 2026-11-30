<p align="center">
  <img src="logo.jpg" alt="Experimental" width="480">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-experimental-orange" alt="status: experimental">
  <img src="https://img.shields.io/badge/ai-skills-blue" alt="ai skills">
  <img src="https://img.shields.io/badge/for-AI%20assistants-blueviolet" alt="for AI assistants">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="license: MIT">
  <img src="https://img.shields.io/badge/work--in--progress-yellow" alt="work in progress">
</p>

# Experimental

A small collection of experimental skills I am trying out. Works in progress, things may change or disappear. Copy what you need.

## Skills

| Skill | What it does |
| --- | --- |
| [sculpted-cel-illustration](skills/sculpted-cel-illustration/SKILL.md) | Create, revise, or critique graphic 2D character illustrations, fantasy portraits, full-body art, visual novel sprites, comic panels, and illustrated posters using clean contours, broad grouped hair and fur, crisp cel shading, restrained detail, and clear visual hierarchy. |
| [planning](skills/planning/SKILL.md) | Clarify project intent and test whether a plan will work before building; ask the question that changes the decision, plan the first verifiable slice, and replan when a dependency changes. |
| [i-dont-know](skills/i-dont-know/SKILL.md) | Build or review product interfaces against concrete usability criteria: trim redundant copy, organize crowded navigation, and verify controls, dialogs, and feedback under real interaction. |
| [line-artifact-cleanup](skills/line-artifact-cleanup/SKILL.md) | Diagnose, prevent, or locally repair unwanted web-like lines in illustrations: tangled micro-strands, connected scratches across skin, spurious mesh in cel shading, while preserving intentional linework. |

## Install

### Automatic: ask your AI assistant

Paste this prompt into your AI coding assistant:

```
Install the skills from https://github.com/AgnezGrace/experimental

1. Clone the repository.
2. Ask me which skills to install, or install all of them.
3. For each skill, copy its folder from the skills/ directory into my agent's skills directory.
4. Tell me which skills were installed and where.
```

### Manual: clone and copy

```bash
git clone https://github.com/AgnezGrace/experimental.git
```

Then copy the skill you want into your agent's skills directory, for example:

```bash
cp -r experimental/skills/sculpted-cel-illustration <your-skills-dir>/sculpted-cel-illustration
```

Adjust the destination path to match your agent.

### Single skill: direct download

Download one file, no clone needed:

- Sculpted Cel Illustration: https://raw.githubusercontent.com/AgnezGrace/experimental/main/skills/sculpted-cel-illustration/SKILL.md
- Planning: https://raw.githubusercontent.com/AgnezGrace/experimental/main/skills/planning/SKILL.md
- I-don't-know: https://raw.githubusercontent.com/AgnezGrace/experimental/main/skills/i-dont-know/SKILL.md
- Line Artifact Cleanup: https://raw.githubusercontent.com/AgnezGrace/experimental/main/skills/line-artifact-cleanup/SKILL.md

Save it as `SKILL.md` inside a folder named after the skill.

## License

MIT. See [LICENSE](LICENSE).
