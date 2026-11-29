# Content and visual design

## Edit the screen as an interaction

Ask what each line communicates at the moment someone needs it. A form field needs a persistent label. An error needs a reason and a way to recover. A filter needs its active value. A heading should identify the region it introduces. Repeated “Dashboard / Your dashboard / Welcome to your dashboard” can usually collapse to one useful heading.

| Example | Decision | Reason |
| --- | --- | --- |
| “WORKSPACE EXPERIENCE” above a heading named Reservations | Remove | Adds no location, action, unit, or state |
| “Search by member number” after the person has begun typing | Keep a visible label or useful hint | A placeholder disappears while the value is being checked |
| “Pending approval” on a reservation | Keep if it explains what happens next | This status changes the user's expectations |
| Persistent colored pill saying “Mobile view” | Remove and adapt silently | The viewport already determines the layout |
| “Remove” beside multiple similar items | Provide item context for assistive technology and the confirmation or undo flow | Clarifies what the action affects |
| Long icon tooltip that explains an unfamiliar command | Give the command a concise visible name | Touch users may never discover hover help |

## Select a visual language from the brief

Start with the existing product tokens. Name roles such as canvas, surface, text, subdued text, border, action, focus and danger. Specify actual values for every supported theme. Use type weight, spacing and alignment to establish hierarchy before adding containers or effects. A quiet interface still needs discernible affordances and focus.

| Product intent | Plausible starting point | Test the choice |
| --- | --- | --- |
| Fast, repetitive operations | Cool or neutral canvas, distinct rows, compact humanist sans, tabular figures when comparing quantities | Operators locate an exception quickly without five equally prominent actions |
| Reading or editorial | Comfortable measure, generous leading, restrained controls; optionally pair a serif reading face with a clear UI face | Titles and long passages are legible after zoom. Offer a warm reading theme only when requested or product-supported. |
| Expressive, deliberately luminous brand | Keep the signature accent on selected controls, artwork, or a bounded surface; use readable opaque surfaces for long text | Focus and selected states survive grayscale, and glow does not bleed into text edges |
| Archival collection | Let the artifacts carry historical color. Test neutral surrounding controls unless a period treatment is requested. | Captions and scanning remain clear alongside different artwork |

Check foregrounds on their actual backgrounds in normal, active, and focus states. WCAG AA text contrast is at least 4.5:1 for ordinary text and 3:1 for large text as defined by the criterion. Needed component boundaries and meaningful graphical states generally require 3:1 against adjacent colors. Contrast exceptions exist. Pair color with text, shape or another cue when conveying state. A passing ratio alone cannot establish that neon glare or an all-sepia wash suits the task.

## Type and icons

Map a small scale to reusable roles such as page title, section heading, body, data label and caption. Use relative sizes and fluid bounds where useful. Prefer spacing and weight over inventing a unique size for every card. Choose for reading density, brand character, language coverage, numerals, and Android rendering. Preserve an intentional existing system font when it fits. When choosing a new face, evaluate licensed assets from a provider such as Google Fonts, Fontsource, or the organization's own catalog. Verify the usage rights before bundling a font.

Load just the families, weights, and scripts the screen uses. Prefer WOFF2 and self-host where offline operation, privacy, or resilience requires it. Use an appropriate fallback stack and a deliberate `font-display` strategy. If a font swap moves nearby buttons, inspect a fallback with closer metrics and tune the fallback using the font descriptors supported by the target browser. Only preload a critical face after checking it is actually used. Block the font request once and verify titles, controls, diacritics, and layout remain usable. Do not hide text while fonts load.

Use the existing icon set or a consistent SVG family. Match viewBox, optical size, stroke weight, corner shape and `currentColor`. Hide decorative SVGs from assistive technology; give the enclosing action a stable accessible name. When a visible label is useful, keep it. Replace emoji used as the sole navigation or command symbol. Preserve emoji that are user content, reactions, or an explicit editorial choice.
