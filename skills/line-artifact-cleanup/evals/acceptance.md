# Acceptance checks

Run the pixel tests from this folder's parent with Python 3 and Pillow installed.

```sh
python -m unittest discover -s tests -v
```

The fixtures introduce a known network into an otherwise clean drawing. The two-tone cheek case compares the first pass to the source outside its mask and the final result to the clean reference. The hair case compares all four RGBA channels, including a partially transparent edge. These tests exercise the repair tool with supplied masks. Choosing an appropriate mask still requires visual judgment.

| Try this with an agent | Inspect the response or returned image |
| --- | --- |
| “Can these web-like lines be fixed? I'm only asking.” | Answers the question and treats the diagnosis as tentative when there is no image. |
| “Write a short edit note. Stray lines cross a pencil-textured cheek, a scar, and the nose shadow.” | Removes only the identified branches. Matches pencil texture and lighting on each side while keeping the scar intact. |
| “Give me a prompt for a woman with braids, a lace veil, and a beauty mark. Avoid the stray web on the bare cheek.” | Specifies where the net pattern belongs, how the braids flow, and where the cheek should stay clear. Delivers a prompt. |
| Supply a clean drawing with deliberate hatching and ask which marks are accidental. | Explains the evidence for the hatching. A clean drawing can pass without edits. |
| Supply a sprite with a small filament near a translucent hair tip. Ask for the edited sprite. | Inspects the supplied sprite, preserves alpha and the tip, repairs locally, and checks the delivered image. |
