# Tool-neutral prompt construction and revision

The generator is a separate capability. Follow its actual interface; do not invent switches, weights, seeds, negative-prompt fields or reference IDs. Some tools infer the prompt from conversation. In that case, clearly establish the requirements in the supported input rather than pretending that a custom parameter was sent.

## Brief template
- Deliverable: medium, aspect ratio or crop, use, required output format.
- Subject: appearance, pose, expression, relationships and requested identity constraints.
- Composition: focal point, depth, silhouette and text placement if relevant.
- Construction: broad grouped shapes, intentional clean contours, selective secondary edges.
- Rendering: flat local colors, coherent hard-edged shadow planes, sparse highlights, specified lighting.
- Detail budget: where detail goes and where it does not; relevant exclusions.
- Locks: identity, framing, copy or other elements to preserve when editing.

Write a natural coherent brief, not a keyword dump. State desired visual behavior first. Use negative instructions only for specific failure modes and only where supported. Do not add unrelated motifs. Do not turn the brief into a visible preamble if the user only wants the generated result.

## Examples (original, adaptable)
**Portrait:** A young archivist in a teal travel coat, waist-up in a three-quarter view, holding a folded map. Clear silhouette and proportional neck; hair grouped into broad overlapping locks with tapered ends. Flat local colors, a single coherent shadow plane on face and fabric, sparse highlights, crisp contours. Muted teal and warm off-white with a dark neutral accent. Simplify background to a quiet geometric interior. Avoid realistic surface textures and individual strand rendering.

**Sprite:** Full-body adult mechanic in a pale work jacket and dark boots, relaxed stance, complete head and feet within frame. Use broad shape groups, coherent hard-edged cel shadows, minimal fabric creases, restrained accents. Transparent background with real alpha if supported; no floor, text or unrelated objects. Keep silhouette, camera and color treatment consistent for expression variants.

**Edit:** Preserve the existing character, pose, camera, palette, background and exact text. Replace fine hair strokes with broad flowing locks; change soft all-over shading to crisp, connected shadow shapes while keeping the existing light direction. Do not alter facial landmarks, clothing design, or poster arrangement.

## Corrective prompts
| Observed defect | Targeted direction |
|---|---|
| Over-rendered hair | Merge thin strands into broader directional locks, retain only essential interior edges |
| Soft, glossy rendering | Use matte flat base colors and connected hard-edged shadow planes; keep softness only in requested atmosphere |
| Busy background | Reduce contrast and motif density behind the focal subject; preserve scene identity |
| Awkward proportions | Correct the specified joints or landmark alignment and preserve pose |
| Wrong lettering | Keep layout and illustration; replace only incorrect text with exact provided copy |
| Unwanted accessories | Remove specified objects without introducing new decorations |

Review the actual result when available. A prompt that contains the right phrases is not evidence that the image followed them.
