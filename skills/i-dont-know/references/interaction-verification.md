# Interaction and verification

## Choose a surface for the event

| Situation | Interaction |
| --- | --- |
| A value is invalid | Keep the value. Explain the correction beside the field and associate the message with it. Move focus intentionally on failed submission when appropriate. |
| A save has finished | Show a quiet contextual status. Use a persistent live region for information that needs to be announced without moving focus. |
| A reversible removal just happened | Consider undo near the result when recovery is reliable and available for long enough. |
| An irreversible action needs a decision | Use the design system's accessible modal or style a native HTML dialog opened with `showModal()`. Name the item and consequence. Provide a specific action and a clear exit. |
| The browser or operating system owns the prompt | Retain platform control for permissions, file selection, or a browser-managed leave-page warning. |

Ordinary product workflows should avoid JavaScript alert, confirm, and prompt pop-ups. In a themed modal, provide an accessible title, predictable initial focus, contained Tab and Shift+Tab behavior, an appropriate Escape/cancel action, and focus restoration to the opener or logical successor. Consider initial focus on the least destructive action for irreversible changes. Verify background controls are inert. A visual overlay and an ARIA role alone cannot provide these behaviors. For touch, keep the dialog contents scrollable and actions reachable in a short viewport.

## Input and asynchronous work

Use genuine links or buttons so keyboard, touch and pointer activation share behavior. Paint the pressed or pending state before expensive work. Set a synchronous in-flight guard before awaiting the request; use backend idempotency for consequential retryable mutations when supported. Leave unrelated controls usable. Re-enable the intended action after a recoverable failure, keep the user's input, and avoid showing success until the operation actually succeeds. Abort or ignore stale responses where the user can change selection while loading.

When a button feels stuck, inspect the hit target and overlays, then distinguish input delay, event-handler time, presentation delay, and time waiting on the service. A fast acknowledgment and slow server response can coexist. Profile representative taps, typing, and opening navigation on a slower device or under CPU throttling. Split expensive work, avoid synchronous layout loops, or move work off the main thread when the trace warrants it. Prefer an honest pending state over an arbitrary delay. For the web, a good field INP is at most 200 ms at the 75th percentile, considered separately for mobile and desktop. A single automated click, a request duration, or a lab trace is not a field percentile.

## Motion that preserves control

Assign motion a job: reveal an expanded region, identify a changed item, or keep a person oriented between closely related states. Start with a short transition (for example 120–200 ms for a small disclosure) and tune it to the product. Make input effective immediately. Avoid universal `transition: all`, long springs on routine taps, animated filters over text, autoplaying background motion and mandatory entrance sequences. Prefer transform or opacity when they suit the job. Respect `prefers-reduced-motion` by disabling decorative travel and smooth scrolling; keep the final state, focus and non-motion feedback. Rapid repeated input should settle on the state the user requested last.

## Acceptance walkthrough

1. Navigate to the main task from its normal entry. Check the primary action and one secondary destination by pointer, touch and keyboard.
2. Test 320 CSS pixels, a typical Android portrait viewport, short landscape, an intermediate width and a desktop viewport. Exercise resize with an unsaved value. Also inspect 200% text enlargement and 400% browser zoom where available. Record which method was used.
3. Use the longest realistic labels, a populated list, an empty result, and an error. Check visual hierarchy, button bounds, focus visibility, scroll-to-last control, safe areas, and dialog focus restoration.
4. Delay a response, activate twice, fail the first attempt, then retry. Observe visible and announced feedback, preserved input, duplicate writes and the final state. Test reduced motion under the same flow.
5. When a browser is available, run the optional DOM diagnostic at each viewport. Inspect the accessibility tree for actual names, and measure contrast in context. An empty diagnostics list does not prove usability. Report physical device checks, screen-reader checks, and field performance separately when performed.
