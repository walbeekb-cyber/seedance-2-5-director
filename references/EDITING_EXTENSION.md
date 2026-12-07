# Editing, extension and connected sequences
Read CAPABILITY_NOTES.md and EXECUTION.md before native editing or external renders.

## Choose a workflow
- Single take: one continuous motivated camera path and coherent action. Explicit no-cut instruction only if required.
- Multi-shot within one generation: use supported duration and meaningful cuts, maintain geography and state. If shots overload the model, split them.
- Independent clips: define clip ID, start/end frame, continuity state, handoff and editorial handles. Render and approve critical anchors before dependent clips.
- Native edit: preserve everything outside the requested change. Confirm source clip and exact time range from the user or visible timestamps.
- Extension: inherit the source clip's final pose, object state, camera motion, light, direction, audio and narrative momentum. Do not recap or reset.

## Edit contract
SOURCE: actual source clip or supported reference. CHANGE: what to alter. RANGE: exact or approximate times explicitly labeled. PRESERVE: identity, wardrobe, environment, framing, action, audio and all unaffected time ranges. TARGET STATE: observable expected difference. QA: compare before, during, and after the edit. Avoid a full regeneration unless native editing is unavailable or the user requests it; explain fidelity tradeoffs.

## Extension contract
Read last usable frame (and preceding motion if available). Record subject screen position, pose, velocity, camera height/direction/velocity, state, exposure/color, audio tail. Start the new clip from that state. Add only the next narrative beat. If provider has no extension, use the actual last approved frame as start reference when supported and treat it as a new clip. Check seams, repeated frames, jump cuts, audio clicks and drift. Do not invent source details that cannot be observed.

## Long-form planning
Create a sequence ledger with target total duration, shot IDs, time ranges, clip lengths, edit overlap/handles, incoming/outgoing states, reference IDs, sound and cut motivations. Timeline total after overlap must equal target or be explicitly approximate. Use global invariants and local overrides. Place dialogue and music cues on a single timeline; avoid generating redundant speech or incompatible music across clips. Exact edits, captions, logos and final mix belong in post when generation cannot reliably deliver them.

## Repair
If local edit causes global drift, restore original source and reduce changed scope. If extension resets, re-anchor at an approved final frame and simplify the next action. Log each trial, compare to prior accepted version, and stop at authorized retry limit.
