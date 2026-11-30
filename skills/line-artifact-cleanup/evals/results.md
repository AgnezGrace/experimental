# Evaluation results

| Check | Observed result |
| --- | --- |
| Skill metadata | The skill validator accepted the frontmatter and name. |
| Flat-color correction | All 11 CLI tests passed with Python 3.12 and Pillow 13. The cheek fixture matched its clean reference after two passes. The first pass preserved every pixel outside its mask. The hair fixture matched its original RGBA reference, including the highlight and translucent tip. |
| Local edit brief | A fresh agent explicitly given the skill wrote an Indonesian instruction to repair each side of the nose shadow separately, match the pencil strokes, and preserve the fringe and scar. |
| Prevention prompt | A second fresh agent kept the open mesh and scalloped edge on the veil, preserved a beauty mark, and restricted the exclusion to the bare cheek. It returned the requested two sentences. |

The image checks used synthetic fixtures and hand-specified masks. The two agent checks assessed instructions delivered as text. Automatic activation, real-artwork repair, and the effect of prompting on image generators were not measured.
