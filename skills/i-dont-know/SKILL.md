---
name: i-dont-know
description: Build or review product interfaces against concrete usability criteria. Use for frontend implementation, responsive web and Android layouts, crowded navigation, redundant copy, generic styling, awkward dialogs or motion, and taps that feel slow. Preserve the product's purpose, visual identity, and established workflows.
---

# I-don't-know

Design the shortest understandable path from a user's intention to a verified result. Use the user's language in the interface. Respect the existing product, requested character, platform, and scope. Use these instructions for both new implementations and reviews.

## Establish the criteria

Read the brief and inspect the current screen, adjacent screens, components, and theme tokens when available. Identify the user, their main task, how they arrive, and what tells them it worked. Separate requirements, product conventions, accessibility needs, and discretionary styling. Ask only when two plausible interpretations would materially change the flow. A small reversible choice can proceed with an explicit assumption.

Write two or three observable checks in working notes. Example for a reservations page: “On a phone, a member can find an available room, book it, and see the outcome after one tap. If submission fails, their selections survive.” Keep design rationale in the work notes. Put copy in the interface when someone needs it to act, understand a choice, recover, or recognize their location.

## Make decisions in this order

| Decision | Instruction | Observable check |
| --- | --- | --- |
| Content and scope | Give each visible element a job. Remove ornamental eyebrows, duplicate headings, feature counters, filler claims, decorative badges and unrelated actions. Preserve meaningful labels, units, instructions, errors and status. | Cover the candidate text. Does the user lose information needed to complete the task? |
| Navigation | Separate destinations, commands and filters. Group related features by user task. Put frequent destinations in stable positions and give secondary functions a named, discoverable home. | Can a new user find both the main task and one infrequent task? Does Back return to the expected state? |
| Adaptation | Let available space and input capability drive layout. Preserve routes, selection, unsaved input and reading order across resize. Use one navigation model rendered appropriately. | At narrow and wide sizes the same workflow remains reachable. Nothing requires a visible “mobile / desktop” badge. |
| Hierarchy and controls | Rank the page title, supporting details and next action. Reuse type, spacing and control roles. Distinguish icon artwork, button hit area and bottom-bar height. | Long labels wrap, controls remain reachable, and bars do not cover the last item, keyboard focus or submission action. |
| Product character | Use the product's content, brand, and environment to choose color, type and iconography. Require a concrete use for persistent glow or sepia styling. Begin with readable surfaces and a limited accent palette when the brief leaves them open. | The principal action, focus, selection and errors stay recognizable in each supported theme. |
| Feedback and dialogs | Acknowledge activation immediately, then show pending, success or recoverable error. Prefer inline feedback for local events. Use a themed accessible dialog when a decision must interrupt the task. | A delayed request and repeated activation generate one intended operation. Keyboard users can complete or cancel a dialog. |
| Motion | Animate a meaningful relationship such as opening a disclosure. Keep motion brief, interruptible, and subordinate to input. Honor reduced motion and preserve useful state cues. | Rapid taps and Back still work mid-transition. Reduced motion removes movement while the state change remains clear. |

On the web, use a visible field label and an accessible button name, plus SVG for control icons. Preserve emoji in user content. Size the entire hit area, allow text zoom, and check safe-area and keyboard clearance at the bottom. Choose a typeface with the needed glyphs and a readable fallback. Test one primary interaction by keyboard and touch with the network delayed. For interrupting decisions, style a semantic dialog with a title, initial focus, cancellation and focus restoration. Check crowded screens at 320 CSS pixels and at a wide viewport.

For desktop and Android web layouts, controls, keyboard and navigation patterns, use [Layout and navigation](references/layout-navigation.md). For visual decisions, copy, font loading and icons, use [Content and visual design](references/content-visual.md). For modality, feedback, motion and latency, use [Interaction and verification](references/interaction-verification.md).

## Implement or review

- **Building.** Reuse native semantics and existing components. Deliver the main route and its loading, empty, failure and success paths as needed. Keep actions the user requested reachable after consolidation.
- **Reviewing.** Reproduce the issue. Report the screen and action, the user impact, the smallest corrective change, and a retest. Fix blockers such as inaccessible submission or lost input before cosmetic inconsistencies. A style preference becomes a defect when it violates the brief or impairs use.
- **Verifying.** Walk the primary task and an uncommon task on desktop with keyboard and on a touch viewport. Exercise long content, text enlargement, reduced motion and a delayed or failed operation. If code or a browser is unavailable, give concrete acceptance tests and mark them unrun. The optional [diagnostic script](scripts/inspect-ui.js) helps locate candidates on rendered web pages. Human judgment and real task interaction are still necessary.

For a small change, apply only the checks it can affect. Report actual observations and outstanding limits in the handoff. Keep test labels, metrics and technical notes outside the product UI.
