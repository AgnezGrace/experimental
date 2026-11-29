# Planning

A portable Agent Skill for projects where the next useful action may be a question. It helps an agent clarify the outcome, challenge conflicting requirements, and build a plan with observable acceptance checks. A request for a plan stays in discussion until the user asks to build.

## Add it to a skill collection

Place the entire `planning/` directory under `skills/` in your repository. The entry point should be `skills/planning/SKILL.md`. Keep the relative paths beneath it intact.

After publishing, users can run the following commands from their own project. Replace `OWNER/COLLECTION` with the GitHub owner and repository name.

```sh
npx skills add OWNER/COLLECTION --list
npx skills add OWNER/COLLECTION --skill planning -a codex
```

For Claude Code, replace `codex` with `claude-code`. To install from a checkout before publication, replace `OWNER/COLLECTION` with a path to that checkout.

## Install directly from the ZIP

Extract the folder in the target project, using the appropriate destination below. Open a fresh agent session from that project. Check its skill list and try the example prompt.

| Agent | Entry point after extraction | Explicit invocation |
| --- | --- | --- |
| Codex | `.agents/skills/planning/SKILL.md` | `$planning` |
| Claude Code | `.claude/skills/planning/SKILL.md` | `/planning` |

**Example prompt**

> Our volunteers want a better way to handle equipment requests. Ask what you need to know before designing anything.

A useful first response asks about a recent request or a choice that changes the workflow. Try a second turn with an actual constraint and ask for a plan only. Check that the agent retains the answer and stops at the plan.

## Use in a custom agent

Index the `name` and `description` in the YAML frontmatter. When a request matches or the user invokes the skill, load the body of [SKILL.md](SKILL.md) as instructions for that task. Resolve resource links relative to this folder. Keep the question and the user's reply in conversation state. A custom host can use the text workflow without a shell.

## Check the package

Run these optional checks from the extracted `planning/` folder with Python 3.9 or later. They use the standard library.

```sh
python3 scripts/check_plan.py assets/plan.example.json
python3 -m unittest discover -s tests -v
```

The checker validates declared dependencies and requirement coverage. Real-world feasibility still needs evidence such as actual capacity, measured durations, or a working example. [Acceptance scenarios](evals/acceptance.md) cover clarification, constraint conflicts, replanning, and direct work on simple tasks.
