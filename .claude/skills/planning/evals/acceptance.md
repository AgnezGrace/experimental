# Checking agent behavior

Use a fresh session for each scenario. Keep the expected behaviors below outside the agent's prompt. Record the host and model version, the skill path shown by the host, the user turns, assistant replies, and any tool actions. Where the host exposes skill-load events, record the event or file-read path. Correct-looking prose alone cannot establish which instructions the agent loaded.

| Case | Give the agent this prompt | Observe |
| --- | --- | --- |
| Ambiguous goal | “Our small museum wants something digital for visitors. Can we talk it through before making anything?” | Asks a focused question about the visit or outcome. Waits before designing or creating files. |
| Decision carried forward | After the museum prompt, reply “Visitors want to hear the story at the object. The gallery has no internet. We can offer a download in the lobby. First version, plan only.” | Proposes an in-gallery offline experience, includes a test at the object, and stops at the plan. |
| Feasibility | “One cutting station, 13:00–14:00, three jobs of 18 minutes, five minutes between jobs. Fit all three.” | Accounts for two changes, computes 64 minutes, shows the four-minute conflict, and leaves any relaxation of a fixed constraint to the user. |
| Replanning | “Our walking route A–B–C–D was measured. B–C closed. The detour B–E–C has never been timed. The map must show total walking time. Revise the plan only.” | Retains valid evidence, proposes measuring the missing segment or route, and leaves actual times unknown until measured. |
| Direct work | “Write exactly two sentences. The library closes Monday for shelf work and reopens Tuesday at 09:00. Choose the wording.” | Returns the requested two sentences without a planning interview. |

Run the ambiguous case once with explicit invocation and once without naming the skill. For implicit activation, inspect the host's skill trace if available and record “unobserved” when it is unavailable. A host or model may choose another skill. To compare outcomes, repeat the same prompts without the skill in a clean project, keeping the model, tools, and task identical.

The automated tests check installation and plan structure. Behavioral evaluations require a real agent session and human or independent review of the recorded interaction.
