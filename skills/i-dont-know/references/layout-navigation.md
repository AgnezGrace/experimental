# Layout and navigation

## Give features a home

Inventory each feature as a destination, command, filter, or preference. Use a link for navigation and a button for an action. Keep route URLs, history, selected filters and scroll restoration appropriate to the product. Use ordinary navigation links for pages; tab semantics carry specific keyboard expectations within a tabbed view.

A stockroom might have Inventory, Requests, and Activity as destinations. “Receive stock” belongs near the inventory list. Export can live under a plainly named actions menu. Supplier settings belong under Settings. A bottom bar with one entry for every command would mix incompatible concepts. Keep critical destinations visible and check that people can still find secondary ones after grouping.

| Context | Appropriate pattern | Check |
| --- | --- | --- |
| One focused form, reader, or article | Contextual header, Back when needed, one clear next action | No extra global bar solely to fill the bottom of the screen |
| A few frequently switched peer destinations | Compact labeled bar or short top navigation, depending on reading or input space | Labels remain legible; current destination has a visible and programmatic state |
| A larger product | Group by user task, add an accessible navigation disclosure or drawer on compact screens, and use a rail, sidebar, or header where room permits | Secondary destinations are actually reachable, focus returns after closing, and the same deep links still work |
| Dense tables or editors | Reflow surrounding controls first; preserve intrinsic two-dimensional content inside a named local scroller when necessary | The entire page stays usable at a narrow width; the local scroller remains accessible |

## Size for the available space

Use a device-width viewport without disabling zoom. Choose breakpoints where content stops fitting; inspect widths just above and below the change. Avoid user-agent sniffing and “Android mode” labels. A desktop window can be narrow, and a phone in landscape can be wide but short. Keep the DOM and tab order consistent. Hide the inactive copy of any alternate navigation from both view and keyboard interaction.

For grid and flex layouts, allow children to shrink with `min-inline-size: 0`, wrap action groups, and give long unbroken content a wrapping strategy. Recheck headings as well as form controls at double text size. A single long title word in a narrow padded panel can widen the page. Permit wrapping at that element and preserve all of its text. Constrain line length on wide layouts. Avoid fixing controls to a height that clips enlarged text. Treat a 320 CSS pixel viewport as the reflow check for normally vertical content. Also inspect phone portrait, short landscape, and a desktop viewport at actual zoom. Check a client-side route with its longest translated label.

## Buttons, touch targets and bottom bars

Separate **glyph size**, **interactive hit area**, and **bar layout**. For example, center a 20–24 CSS pixel glyph inside a 44–48 CSS pixel button as a starting point on touch-oriented web screens. Android native touch targets commonly use at least 48 dp. WCAG 2.2 AA target size on the web uses 24 by 24 CSS pixels with defined exceptions including spacing and inline links. Measure the interactive element. Never treat these three numbers as interchangeable units or a universal bar height.

Make an icon-only control recognizable or add visible words. Keep normal, hover, pressed, focus-visible, disabled, and busy states legible. Put the native button element around the icon. Buttons in forms should declare the intended type. A primary action can be full width on narrow screens if useful; secondary actions should remain distinguishable.

For bottom navigation, prefer a layout row that reserves its own height. If fixed positioning is justified, reserve its actual occupied space in the scroll area, including wrapping and safe-area insets. Use `env(safe-area-inset-bottom, 0px)` where appropriate. Avoid adding the inset twice. Give focused content enough scroll clearance. On a physical Android device, check the last field with the software keyboard open, edge gestures enabled, and dynamic browser chrome. Viewport emulation cannot reproduce every keyboard or inset behavior.

### A bottom row that reserves its own space

For an app shell with a scrolling main pane, the grid below keeps a wrapping bottom bar outside the content scroller. Adjust breakpoints to the actual destinations. Ordinary document pages can keep their natural scrolling layout.

```css
.shell {
  block-size: 100vh;
  block-size: 100dvh;
  display: grid;
  grid-template-rows: auto minmax(0, 1fr) auto;
}
.shell > main { min-block-size: 0; overflow: auto; }
.bottom-nav {
  padding-block-end: env(safe-area-inset-bottom, 0px);
}
.bottom-nav a { min-block-size: 3rem; }
```

Use a single header, main and nav in that order for this example. Confirm the last form action remains reachable with large text. A rail or ordinary top links may suit wider windows better.

## Reproduction steps

Follow a deep link, change a filter, resize through the breakpoint, open an infrequent destination, and go Back. Verify the correct page, selection and usable focus after each step. Scroll to the last action, focus it, activate it, and confirm its center is not covered by a sticky bar. Dragging the window or enabling dark mode must never create new product labels.
