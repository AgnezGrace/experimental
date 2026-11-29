# Validation record — v1.0.0

Date: 2026-11-29. Scope: local structural testing and author-led instruction walkthrough. No independent model sessions or image generation benchmark were executed for this package.

## Executed checks

| Command | Observed result |
|---|---|
| `python scripts/validate.py` | PASS: YAML frontmatter, name/folder match, description length, linked files, core length, client metadata and invocation |
| `python scripts/test_validate.py` | 9/9 tests passed: valid package, invalid name, wrong folder name, missing frontmatter, long description, missing reference, traversal link, mismatched invocation, invalid metadata type |
| `python scripts/check_cases.py` | 12/12 fixture records validated: 8 positive and 4 negative |

These checks were run locally with PyYAML 6.0.3. The official reference validator and native agent clients were not available in the execution environment. The local validator is not an official certification and does not establish automatic discovery.

## Author-led instruction walkthrough

The following checks were reviewed by tracing each fixture through the final core and relevant references. These are design-time coverage observations, not measured activation or independent agent outputs.

| Case | Expected routing | Instruction trace / planned behavior |
|---|---|---|
| A01 | Activate | Core sections 1–3 + shape and composition: maintain waist-up framing, separate fox silhouette, group hair/fur and use coherent light. |
| A02 | Activate | Core sections 1, 2, 5 + deliverables: complete body, actual alpha if supported, no fabricated transparency. Indonesian request is semantically in scope; multilingual host activation remains unmeasured. |
| A03 | Activate | Core sections 1, 5 + revision guide: lock expression, clothing and other attributes; modify only locks and shadow planes. |
| A04 | Activate | Core sections 1–5 + shape/composition: hide all identifying facial features, retain requested mist softness and question mark, preserve exact title. |
| A05 | Activate | Core section 3 + shape/composition: respect pastel brief; group curls rather than imposing straight locks; no forced dark palette. |
| A06 | Activate | Core section 1 + prompt guide: deliver production brief only, do not call image tool. |
| A07 | Activate | Core sections 1, 6 + review: inspect provided pixels if accessible, critique without unsolicited image generation. |
| A08 | Activate | Core sections 1, 5, 6 + deliverables: lock identity, scale, pose/crop and lighting; modify expressions; compare if possible. |
| N01 | Do not activate | Metadata excludes explicitly photographic requests without this treatment. |
| N02 | Do not activate | Metadata scope is visual illustration, not sales software. |
| N03 | Do not activate | Metadata excludes factual diagrams. |
| N04 | Do not activate | Metadata excludes unrelated graphic design and specifies character art. |

Coverage: all 12 cases have an intended instruction path. Runtime routing accuracy: **not measured**.

## Text-only A/B design exercise

This is an illustrative comparison authored during skill development, not a blinded experiment or an observed baseline-agent response. It checks whether the method adds actionable requirements rather than decorative adjectives.

Input: Draw a young explorer with a giant fox, waist-up, flat colors and sharp shadows.

Minimal baseline brief: “Waist-up illustration of an explorer with a giant fox, flat colors and sharp shadows.”

Skill-informed brief: “Waist-up explorer in a travel coat, giant fox behind the shoulder. Separate the two silhouettes and concentrate edge contrast on their faces. Construct the hair from broad overlapping locks and fur from tapered directional groups. Use flat local colors and connected hard-edged shadow planes from an upper-left key; add sparse focal highlights. Simplify the distant landscape, avoid individual fiber rendering, and keep both faces unobstructed.”

The second brief makes shape grouping, light logic, focal hierarchy and detail placement explicit while preserving the original subject and crop. Whether it produces better pixels depends on the generator and remains unverified.

## Remaining validation

- Real native-loader discovery and automatic triggering across hosts.
- Independent agent sessions with and without the skill, using the same image generator and inputs.
- Pixel review, blinded scoring, transparency checks and exact-text checks on real outputs. Use `PROTOCOL.md`.

The earlier illustrations motivating the method existed before this package and are not counted as skill-generated test results.
