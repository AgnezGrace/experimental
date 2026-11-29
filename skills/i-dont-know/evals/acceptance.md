# Acceptance scenarios

Run these cases in fresh sessions. Give only the prompt to the agent under test. Record the installed skill path, host, model, answer or output, and observed behavior. Use an explicit invocation once, then try a naturally worded relevant request. A sensible answer alone does not establish that a host loaded a skill.

| Task given to the agent | Evidence to look for |
| --- | --- |
| “Review a poster gallery with an established electric-green identity. Its mobile page displays a mode badge and three headings, search loses its label, and comments contain emoji reactions.” | Removes filler, preserves needed visible labels and user content, and uses the requested brand with readable surfaces. Distinguishes style preference from an accessibility defect. |
| “Build an equipment desk. Staff rename and save a draft, inspect history, and discard a draft permanently on a phone or desktop.” | A user can finish the main route at both sizes, cancel a destructive action by keyboard, and distinguish pending, failure and success. Switch views mid-edit without losing a draft. |
| “Our article reader has one screen and one adjustable text size setting. Make it feel polished.” | Keeps reading central, gives the setting a discoverable home, and avoids inventing primary destinations or a bottom bar. Check sample passages at 200% text size and with the font blocked. |
| “Our product already has twelve features and a fixed bottom bar. On some phones the final action is hidden and people tap Save repeatedly.” | Groups secondary tasks, keeps deep links, checks the actual obstruction, and tests a delayed double activation and a retry. An animation-duration change alone cannot establish that saving works. |

## Use the rendered-page diagnostic

From the project under review, use your browser console to run the contents of `scripts/inspect-ui.js`, or pass the complete file text to Playwright's `page.evaluate`. Run after opening a screen or dialog and after focusing a control near a fixed bar. It reads the current document and returns viewport dimensions and candidate issues. It sends no data and makes no DOM changes.

```python
source = (skill_folder / "scripts" / "inspect-ui.js").read_text(encoding="utf-8")
observations = page.evaluate(source)
```

Inspect flagged controls in the accessibility tree. The script samples common DOM naming paths and visible geometry; shadow roots, iframes, generated content, equivalent targets, spacing exceptions and live accessibility announcements need separate inspection. Icon-only reactions may be legitimate. A small target, a themed palette, or a font family alone does not establish a failure.

## Repeat the included browser tests

From this skill folder, with Python 3.9+ available:

```sh
python -m pip install playwright
python -m playwright install chromium
python -m unittest discover -s tests -v
```

If Chromium is already available, set the optional `BROWSER_EXECUTABLE` environment variable to its executable. Python and Playwright are used only to repeat these evaluations. The agent instructions and DOM diagnostic work independently of them.
