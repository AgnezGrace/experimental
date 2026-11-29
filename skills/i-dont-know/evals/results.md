# Evaluation results

The release was exercised in headless Chromium 158 with Playwright. The browser suite contains 22 tests. The source is included in the tests directory. The equipment desk is an offline evaluation fixture built by an agent using this skill. Its first write deliberately fails after a 500 ms delay, its next write succeeds, and a reload resets the session.

| Group | Tests | Observations |
| --- | ---: | --- |
| DOM diagnostic | 9 | Detected document overflow, missing mobile viewport metadata, small emoji command, unnamed button, disappearing field label, unnamed dialog and a covered focus target. The local table scroller and named SVG control passed their corresponding checks. |
| Layout example | 6 | Exercised 320×640, 360×800 at 200% text, 412×839, 740×360 at 200% text, 768×900 and 1440×900. The final Save button received activation and the bottom bar fit the viewport. |
| Equipment desk workflow | 7 | An emulated Pixel 7 double-tap produced the expected pending and failure feedback. Input survived retry and one saved entry appeared in History. Keyboard cancellation restored focus. Confirming discard moved focus to the resulting view. Additional checks covered draft retention across resizing and Back, validation under reduced motion, heading reflow at double text size, blocked font recovery, and three text/background contrast pairs. |

A narrow viewport with enlarged text exposed a heading overflowing a padded panel during the trial. The fixture was corrected, a regression test was added, and the layout guide now calls out this specific case.

Two further agents applied the instructions to unfamiliar briefs. In a poster-venue review, the agent retained the requested electric green and visitor emoji reactions, removed repeated tags, and added persistent search labeling and recoverable upload status. In an inventory review, the agent grouped secondary features, distinguished commands from destinations, and proposed independently testing overlap, tap delivery, response latency and retry behavior. Those were design reviews, not executed product changes.

The install check used the community skills CLI against a temporary collection and selected the skill by its machine name. The test suite works with the extracted package. Native Android keyboards and gesture areas, TalkBack behavior, field INP, and other browser engines require separate measurements. The three sample contrast pairs do not establish accessibility conformance for the whole page.
