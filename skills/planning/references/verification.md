# Verification and replanning

Use the same route as the person who will use the result. For a book export, open an existing manuscript, export it from the normal menu, and inspect the output in the target reader. A visible menu item proves the command is exposed. Opening the exported book is a separate check.

## From requirement to evidence

| Step | Prerequisite | Action and output | Proposed acceptance check |
| --- | --- | --- | --- |
| Capture a baseline | Representative manuscript | Record chapter order and a passage with accented characters | The recorded order and passage match the original manuscript |
| Export the book | Baseline available | Export from the normal menu | The target reader opens the file |
| Compare results | Reader and baseline available | Inspect the exported book | Chapter order and accented text match the baseline |

Trace each mandatory requirement to an observable check. Inspect at least one relevant failure case when a failure would undermine the goal. Examples include a duplicate booking, a legacy file, a closed venue, or a partial import. If the criteria are subjective, agree on a reference or describe what the reviewer will look for.

## Resource and dependency checks

- Walk through the plan in dependency order. Each input must already exist or be produced by an earlier prerequisite.
- Check global constraints independently. Two sessions can each fit a room and still require the same room at the same time. Count transitions as well as work.
- Record the proposed check before execution and the observed result afterwards. Keep an unavailable measurement explicitly unknown.
- When something changes, invalidate its downstream claims. Retain work whose evidence still applies. For a change in brochure fold size, recheck the layout and physical proof. Reopen the approved copy only if text or meaning changes.

## Optional JSON checker

From the installed skill folder, run:

```sh
python3 scripts/check_plan.py assets/plan.example.json
python3 scripts/check_plan.py /path/to/your-plan.json
```

The command requires Python 3.9 or later and reads one UTF-8 JSON file. Exit code 0 means structural checks passed. Exit code 1 means the file could not be read or did not pass validation.

| Field | Meaning |
| --- | --- |
| `goal` | Nonempty description of the desired outcome. |
| `requirements` | Object mapping required IDs to descriptions. |
| `initial` | Array of input names available at the start. |
| `steps` | Array of objects with `id`, `action`, `after`, `needs`, `produces`, and `checks`. |
| `after` | IDs of direct predecessors. Steps may be listed in any order. |
| `needs`, `produces` | Arrays of input and output names. Match names exactly. |
| `checks` | At least one object with an `expect` string and a `covers` array of requirement IDs. Use an empty `covers` array for a supporting check. |

The checker verifies IDs, cycles, input availability through transitive prerequisites, and links from checks to requirements. A successful run establishes consistency of the declarations. Verify actual access, resource contention, consumable inputs, and whether each check demonstrates its requirement separately.
