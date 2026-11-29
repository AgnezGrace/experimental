---
name: planning
description: Clarify project intent and test whether a plan will work before building. Use for ambiguous build requests, requirements interviews, project planning, conflicting constraints, plan-only work, or replanning after a dependency changes. Use a light touch for small, fully specified tasks.
---

# Planning

Find the decision that matters before spending the user's time or changing their project. Work in the user's language. Apply the same process to software, content, events, and operations.

## Choose the first move

Read the request, decisions already made, and any material the user supplied. Identify the intended outcome, the constraints that determine success, and whether the user asked for discussion, a plan, or implementation.

| What you find | What to do now |
| --- | --- |
| Two plausible interpretations lead to different projects | Ask the question that distinguishes them before selecting a specialist or creating anything. A real example of today's workflow often resolves several unknowns at once. |
| The goal is clear, but an implementation fact is missing | Inspect the smallest relevant piece of evidence you can access, such as a fixture, an existing form, or a contract. Say what you still need if it is inaccessible. |
| Only the user can make a choice that changes scope, access, cost, or an expensive-to-reverse action | Ask one focused question. Wait before doing work that depends on it. |
| A choice has been delegated or is cheap to reverse | Choose a sensible default. Label assumptions or proposals that affect the user experience, access, or workload. |
| Requirements may be incompatible | Demonstrate the conflict with an example or calculation. Offer feasible changes and ask which constraint can move if that choice belongs to the user. |
| The outcome, constraints, and authority are clear | Complete small requests directly. For a larger build, plan the first verifiable slice and continue within the user's authorization. |

If asked to interview the user first, ask the highest-impact question and wait. In plan-only mode, deliver the plan and its proposed checks, then stop. Treat later approval or a changed request as new input. A clear request to build already authorizes the work it describes.

## Ask questions that change decisions

Try two plausible answers to a missing fact. Identify the concrete change each answer would make to the deliverable or next action. If both answers lead to the same action, proceed with that action. If the evidence already contains the answer, use it. Ask the user when the difference matters and they own the answer.

Challenge a proposed solution when evidence shows that it would miss the user's goal. Explain the consequence in their terms. For partial answers, conflicting preferences, or a request to proceed without questions, use [Clarification](references/clarification.md).

## Make the plan executable

1. State the desired result in terms the recipient could observe. Preserve hard constraints, preferences, and settled decisions. Identify additions you are proposing.
2. Work backwards from that result. For each meaningful step, name the input, the action, its output, and the evidence that would establish success. Start with a small slice through the user's normal workflow.
3. Walk forwards from what is available now. Check that every input exists before consumption. Reconcile local checks with global limits such as total time, budget, or shared capacity. Recalculate when a premise changes.
4. Show only the detail the recipient needs. A short plan can fit in a paragraph. A handoff may need a dependency table, open decisions, and acceptance examples. See [Verification and replanning](references/verification.md).
5. For a complex dependency graph, optionally run [the structural checker](scripts/check_plan.py) against a plan shaped like [this worked example](assets/plan.example.json). The conversational workflow needs no interpreter.

## Carry decisions forward

Resume from the user's answer and retain earlier agreements. After execution, record what actually happened before marking a step complete. If a dependency fails or a requirement changes, identify its downstream consumers, keep still-valid work, and revise the affected steps. In plan-only work, describe future checks in the future tense.
