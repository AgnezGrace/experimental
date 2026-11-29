# Evaluation protocol

## A. Discovery and trigger tests
Install the entire folder using a supported host. Confirm the metadata is listed. Run each case in `cases.json` in a fresh session with the skill discoverable, without mentioning its name. If logs are exposed, record whether SKILL.md was read and which references were loaded. Otherwise record activation as unverified rather than inferring it from prose. Compare to expected `activate`; report false positives and false negatives. For edit and critique cases supply a suitable image, or record that the missing input blocked execution.

## B. Agent behavior
Explicitly invoke the skill and check each case's requirements. Use real image tools if available and requested, otherwise test prompt-only fallback separately. Check that the agent does not ask unnecessary questions, use the wrong output modality, overwrite locked content, or pretend to have verified unavailable pixels.

## C. Visual A/B
Follow `references/visual-review.md`. Keep prompt and image inputs identical for both conditions; omit the skill in the baseline session. Generate at least 3 samples per condition per selected image case if feasible. Avoid selecting only favorable outputs. Score actual pixels using the rubric, blind reviewers to the condition, retain failures and original outputs, and record model/version, settings, tool capabilities, and limitations. Report per-case scores, hard-gate failure counts, and average differences; do not generalize beyond the sampled models and tasks.

## D. Reproducible record
For each run record: case ID, condition, host/model/version, activation evidence, references read, image output path (if any), rubric scores, gate failures, unverified checks, and notes. Do not treat these expected outcomes as observed results.
