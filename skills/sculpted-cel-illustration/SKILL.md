---
name: sculpted-cel-illustration
description: Create, revise, or critique graphic 2D character illustrations, fantasy portraits, full-body art, visual novel sprites, comic panels, and illustrated posters using clean contours, broad grouped hair and fur, crisp cel shading, restrained detail, and clear visual hierarchy. Use for requests for flat shaded illustration, sharp graphic shadows, simplified hair, non-photorealistic character art, or converting over-rendered art into a cleaner 2D image. Do not activate for unrelated graphic design, factual diagrams, or explicitly photorealistic requests unless the user asks for this treatment.
metadata:
  version: "1.0.0"
---
# Sculpted Cel Illustration

Create expressive, intentionally designed 2D images through shape construction and selective detail rather than accumulated rendering effects. Apply the method, not a named aesthetic or a fixed subject, palette, or composition.

## 1. Establish the deliverable

- Identify subject, pose, expression, framing, aspect ratio, background, intended use, exact text, and elements to preserve. Respect explicit instructions over defaults. Infer reversible artistic choices when the brief permits them.
- Distinguish generation, editing, critique, and prompt-only requests. If an image is requested and an image-generation or editing tool is available, use it; do not substitute a prompt. If no suitable tool is available, provide a clearly labeled production brief and state that no image was rendered.
- When editing, inventory locked elements, then specify only requested changes. Preserve subject identity where requested, composition, text, and other unaffected attributes. Do not insert personal appearance details without evidence.
- Ask only for missing information that materially changes the required output; do not ask for routine artistic choices.

## 2. Build from large shapes

1. Establish a readable silhouette and a clear focal point before describing surface details.
2. Construct the head, neck, rib cage, pelvis, limbs, and pose with convincing anatomy and perspective; stylization must not conceal structural errors. Keep the neck proportionate to shoulder width and head size. For hands, preserve plausible joints, visible finger count and contact.
3. Divide hair, fur, cloth, and accessories into large coherent shape groups. Use tapered, directional secondary shapes only to explain overlap, motion, or form. Suppress repetitive micro-strands, scratches, and ornamental noise.
4. Use purposeful outlines and internal edges. Silhouette edges are generally stronger than internal structure; vary weight by overlap and focus. Avoid sketch residue, doubled contours, and indiscriminate strokes.
5. Use coherent local colors with one clear lighting direction. Apply a flat base, a distinct shadow plane, and optional selective highlights or deeper contact shadows. Main shadow boundaries are hard or deliberately shaped. Gradients may support atmosphere or a specifically requested effect; they must not replace the cel-shaded construction.
6. Maintain hierarchy with value separation, shape scale, and edge contrast. Concentrate detail near the main focal region; simplify secondary objects and background. A quiet area is useful when it improves reading order, not a mandatory empty margin.

## 3. Control the rendering budget

- Default to a small set of dominant color families with optional accents; adapt to the subject and user. Do not force black, red, gold, a fantasy setting, a particular gender, or a specific pose.
- Render volume through planar shadow shapes, not pervasive airbrushing, realistic subsurface scattering, gloss, or three-dimensional material simulation.
- Large flat surfaces should remain readable. Add marks only if they explain construction, material, motion, narrative, or focus. Keep the most important edges clean; avoid incidental particle storms, excessive decorative symbols, and generic quality buzzwords.
- Select one level of detail: sparse for sprites/icons, moderate for most characters, selectively rich for posters or covers. Rich does not mean uniform micro-detail.
- Do not confuse flat shading with flat composition: overlap, perspective, relative scale, and atmospheric separation can give depth without realistic rendering.

## 4. Load only relevant references

- Read [shape and shading](references/shape-and-shading.md) when developing or correcting the technical style, including hair, fur, skin, fabric, anatomy, and lighting.
- Read [composition and deliverables](references/composition-and-deliverables.md) for portraits, sprites, full-body figures, sequential panels, posters, or typography.
- Read [prompt construction and revision](references/prompt-and-revision.md) when translating user intent into tool instructions or troubleshooting an output.
- Read [visual review](references/visual-review.md) when evaluating a generated image or conducting an evaluation. Do not load unrelated references merely because they exist.

## 5. Produce

Compose a concrete visual brief in the tool's supported format: subject and action; framing and composition; construction and shading; palette and lighting; detail hierarchy; output constraints; and preservation requirements for edits. Use positive instructions first and a short list of relevant exclusions. Do not rely on style names, celebrity references, unsupported model parameters, or generic quality tokens as substitutes for technical direction.

For images with required lettering, preserve exact supplied copy and the requested language. Reserve legible space and check rendered text. For transparent sprites, request real alpha when the tool supports it; otherwise state the limitation. Never claim transparency, typography accuracy, or image inspection that was not verified.

## 6. Review before delivery

If pixels are accessible, inspect the image against the brief: subject/framing, silhouette, anatomy, grouped hair and fur, clean edges, coherent shadow planes, detail hierarchy, background, text, and requested output properties. If a critical defect is present and revision is available, make a targeted correction while preserving successful parts. Limit routine corrective iterations to one or two unless the user requests more; stop and disclose unresolved material defects. If pixels are not accessible, evaluate only the production brief and disclose that visual verification is unavailable.

Do not claim visual quality from successful skill loading or a passing structural test. The user's intended medium and preferences remain authoritative.
