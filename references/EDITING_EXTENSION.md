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

## Intent, lock and direction checks
The input-role configuration and the prompt must describe the same job. A semantic video reference for motion/style is not automatically a source to be edited. When the request is a new clip, use language such as "create a new scene; use the reference for movement only." When editing, identify the actual target video, change and range; when extending, explicitly identify the source and direction. Do not combine incompatible create/edit/extend commands into a single tool call.

Forward extension begins where the source ends; backward extension ends where the source begins. For a backwards extension, derive the opening image of the source, then choreograph a believable lead-in that reaches the opening pose, framing, motion and sound state. For a bridge between two clips, identify outgoing frame A and incoming frame B, duration, direction, visual transition and audio bridge. If no native bridge exists, plan a standalone connective shot and editorial join. Do not re-render or replace approved source clips without instruction.

If an input locks dimensions or duration, do not pretend changing the prompt overrides the locked value. Offer reframing or an unlocked reference workflow with its fidelity tradeoffs. For timeline-sensitive work inspect actual frame counts or editing metadata where available; approximate API duration alone is not a frame-accurate measurement.
