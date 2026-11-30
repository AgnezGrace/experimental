---
name: line-artifact-cleanup
description: Diagnose, prevent, or locally repair unwanted web-like lines in illustrations. Use when a user describes tangled micro-strands, connected scratches across skin, spurious mesh in cel shading, or asks how to keep these marks out of a new image. Preserve intentional hair, skin features, hatching, and material texture.
---

# Line Artifact Cleanup

Match the requested deliverable. For a question, explain. For a critique, identify the visible marks. For an edit, inspect the supplied image and return the edited image when the host supports it. For a new image or a prompt, incorporate prevention into the brief. If the user supplied only a description, keep the diagnosis provisional. These marks alone cannot establish who or what made an image.

## Decide which lines belong

Trace a suspect line from one end to the other at native size. Compare it with an intact part of the same material under similar light. A thin bridge that ties unrelated edges together, cuts across a color plane, or closes a stray cell is a candidate for removal. A loop or an intersection on its own is weak evidence. Give the user's reference and stated design priority.

| Where | Look for | Protect |
| --- | --- | --- |
| Hair or fur | Filaments that stitch adjacent locks together against the flow of the hair | The silhouette, overlapping lock edges, curls, deliberate flyaways, and streaks that describe a turn |
| Skin | Fine branching marks crossing a cheek or forehead with no counterpart in nearby skin | Lids, lips, creases, scars, freckles, moles, and the edge of a cast shadow |
| Clothing or background | A stray network continuing through a solid fill or breaking an established repeating pattern | Weave, lace, seams, intentional cracks, crosshatching, and perspective lines |

At a junction, inspect the outgoing strokes separately. A stray branch can touch an intentional line. On a cheek with a scar, follow the scar through the junction and remove only the attached branches. If a distinctive mark could plausibly be intentional, preserve it while cleaning the clearly stray strokes. Ask about it only if it blocks the requested edit.

## Repair an existing image

1. Identify the smallest affected area and a nearby intact reference. Keep a copy of the source. On an editable drawing, use a separate repair layer or the affected line layer.
2. Build a local mask or selection around the unwanted marks, including their faint edge pixels. Cut holes around protected strokes. Split the selection wherever an unwanted line crosses a shadow boundary, a hair-lock edge, or a material change.
3. Reconstruct each affected surface in its own visual language. For a solid cel plane, sample its exact color and replace the selected pixels. For a soft gradient or textured skin, heal from adjacent areas at the same brightness and texture scale, or use a small guided inpaint. For hair, reconnect a broken lock contour along its existing curve and taper. Preserve pores, grain, or paper texture when those belong to the source.
4. When the tool can edit only a whole frame, work on a contextual crop and composite the repair through the local mask onto the original if possible. If exact preservation is essential and that capability is missing, explain the limitation. A global blur or denoise pass can erase freckles and soften the eyes before it clears the stray lines.
5. Compare the original and result at native size and at the intended viewing size. Check the junctions for nubs, gaps, or halos. Check the nearest protected detail and the continuity of both sides of every shadow edge. Preserve framing, dimensions, and transparency. For exact masked work, verify outside-mask pixels against the source if the host permits it. If a pass damages a protected feature, revert that pass and narrow the selection.

**Optional flat-fill helper.** For an opaque area of one exact flat color in an 8-bit RGB or RGBA PNG, the bundled helper can apply the repair deterministically. Supply a same-size binary grayscale PNG mask with white on stray pixels and black everywhere else. Choose a clean, opaque sample at zero-based X,Y from the top left. Inspect the mask visually before applying it. Process light and shadow in separate passes with separate samples. Use the host's editor for gradients, texture, or translucent edges.

```sh
python scripts/repair_flat.py source.png mask.png repaired.png --sample 48 18
```

The helper needs Pillow. It expects an existing mask and writes a new PNG. It does not identify unwanted lines automatically. When image tools are unavailable, give a localized edit instruction and identify which checks still require viewing the output.

## Prevent the pattern in new work

Describe how each material is drawn. Match detail density to the brief. On a flat cel portrait, ask for broad hair locks with a few tapered separations following their flow, and clean skin planes with selected facial details. On textured work, describe the texture to retain. Keep an exclusion specific to the troubled area. Read back the image when possible and locally repair any remaining bridges.

**Example prompt clause**

> Group the fringe into overlapping locks. Carry each separation along the curve of its lock. Keep the lit cheek an even fill with its three freckles visible. Give the nose shadow one crisp edge. Keep stray connecting filaments out of the hair highlights and cheek.

**Example local edit**

> Remove the fine branching strokes between the curl and the cheekbone. Match the cheek tone on each side of the nose shadow. Keep the curl tip, the mole under the lip, and the shadow edge exactly where they are.
