# Prompt craft: compact, controllable Seedance direction

This module turns public vendor guidance into an original EVRYNTH workflow. Sources: [ModelArk prompting guide](https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide), [Dreamina prompt guide](https://dreamina.capcut.com/nl-nl/seedance/seedance-2-5-prompt). Reviewed 2026-12-07. Examples are original planning examples, not tested generations.

## A three-layer compiler

1. **Production brief:** intended audience, story, deliverable, hard constraints and assumptions. This is for the director, not necessarily the model.
2. **Model-facing prompt:** primary visual event, reference bindings if present, only the necessary visual/audio instructions. In a complex shot, include continuity and timed beats; in a simple shot, use a short paragraph. Prefer actions a viewer can see or hear over abstract adjectives.
3. **Settings/attachments:** actual provider options, ordered assets, model version and locked constraints. Never confuse prose labels with real API parameters.

Select one instruction priority: HARD (must hold), CREATIVE (desired), FLEXIBLE (model may improvise). Resolve conflicts before compiling. Hard constraints belong near the relevant action; flexible detail does not need repeated reminders. Keep planning labels out of the final prompt unless they make it clearer.

## Composition patterns

- Single take: subject, location, action arc, camera framing/move, lighting, end state, sound if relevant. If the first frame already establishes these, emphasize movement and changes rather than rebuilding the image in text.
- Editorial sequence: one line of global continuity; numbered shots or contiguous intervals. Each shot specifies subject action, view, purpose and cut. Use timing when exact allocation matters; don't impose timestamps on every natural microgesture.
- Reference-led generation: asset number and actor/object, active property, what must remain distinct. When the reference is accurate, avoid redundant frame descriptions.
- Edit: identify the source, time interval, before-to-after transformation and unaffected scope. Keep generation and editing intents distinct.
- Extension: direction, source boundary, connective event, final state and continuity.
- Motion/stylistic transfer: select the relevant motion/camera/appearance dimension, and explicitly assign new subject or environment where different.

## Temporal grammar

Choose one clock per generation unit. Use seconds as a readable baseline, continuous intervals or a named shot list. A cut at a time point is different from a gradual action across an interval. Keep transitions purposeful. If dialogue needs more time, reduce actions or lengthen the unit where supported. Don't promise sub-second repeated actions or exact sync from text alone.

## Positive-first translation

Replace "no weird hands, bad walking, bad anatomy, no camera glitch" with actual visible direction: "Her right hand grips the handle, thumb resting along its top; she places each foot naturally, and the camera maintains a steady distance." Exclusions can remain for discrete requirements such as no music, captions, cuts or unwanted objects. Avoid invented weighting syntax or a universal negative-prompt field.

## Prompt compression

Remove duplicated subject descriptions, conflicts, stock quality tags, unobservable goals and repeated exclusions. Preserve user-required details, exact speech, state changes, reference roles and shot handoffs. Vendor recommendations and provider limits are a ceiling, not a target. If a prompt approaches the current provider limit, simplify or divide the production. Never silently truncate a requirement.

## Original examples

**Compact single take (6s):** In a quiet ceramic studio, a potter rotates a small blue bowl on a table, runs one finger along the rim, then stops the bowl facing the camera. A waist-height medium close-up slides gently to the right, with soft morning light revealing the glaze. Hear the faint scrape of ceramic and room tone; no music. Settings: 6s, 16:9 if supported.

**Structured product beat (12s):** Reference image 1 defines the exact brass desk lamp; reference video 1 defines the slow camera arc only. 0–4s: the hand reaches into frame and turns the lamp switch; 4–8s: the lamp illuminates the notebook while the camera arcs right; 8–12s: settle on the lamp's profile and the warm pool of light. Preserve lamp silhouette, switch location and tabletop geometry; subtle switch click and room tone. The provider's actual uploaded asset order controls reference tags.

**Intent rewrite:** “Use Video 1's pan to create a different workshop scene” is a new reference-guided generation, not an edit of Video 1. “In Video 1, change the blue mug to red between 2 and 5 seconds” is an edit. Choose the supported mode accordingly.
