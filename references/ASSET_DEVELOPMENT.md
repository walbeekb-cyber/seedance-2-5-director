# Asset development
Build only the assets that solve an actual control problem. Start with existing assets; never assume generated assets exist or are authorized for upload.

## Asset register
For each asset use: stable ID, role, required/optional, source and rights, expected visual content, use/ignore dimensions, acceptance check, provider slot, status (needed / supplied / approved / generated / rejected). Keep identities stable across shots even when provider slot numbers change.

## Creation recipes
- Identity anchor: neutral expression, clean frontal/three-quarter face, natural lighting, no competing faces. If build matters, separate full-body neutral pose. Add side/back only if needed.
- Wardrobe and hero prop: clean neutral background, useful scale/orientation, unobscured geometry. Use close-up/logo assets for critical product details, plan real logo compositing if necessary.
- Location: three-quarter establishing plate with landmarks, floor plane, entry/exit, depth and interaction zones. Use separate lighting/state plates only for deliberate changes.
- Clay/white-model/blocking: simplified volumes, neutral materials, readable silhouettes, correct relative scale, path markers and camera direction where relevant. No final-look details. Assign spatial/blocking role; ignore clay texture in final clip unless requested. If native clay control is absent, use it only as a supported visual reference or a human storyboard.
- State sheets: name each state and trigger, preserve unchanged identity and geometry. Do not blend incompatible states simultaneously.
- Motion reference: isolate timing, contact points and camera path; use authorized footage. Voice/music references: confirm rights, exact spoken text and intended transfer.

## Copy-ready image brief
Asset ID | role | aspect ratio/framing | subject geometry | pose/state | location/lighting | invariant locks | exclusions | acceptance criteria. Produce separate prompts per asset; use image tool capabilities only when confirmed.

## Candidate testing
For a high-value identity or difficult action, suggest a minimal motion proof with one candidate per trial and identical remaining controls. Estimate cost and obtain authorization before rendering; stop when acceptable or budget is reached. Compare frames and motion, not only still images. Keep rejected assets out of production references.

## Handoff
Return an ordered attachment map for each generation unit, including absent assets as NEEDS CREATION. Map generic @image/@video/@audio tokens to the provider's actual attachment syntax; never send phantom references.
