# Examples

These examples illustrate structure. Replace references with the user's actual assets.

## 1. Natural creator-style fashion clip

```text
[GOAL]
A believable 9-second vertical phone clip of an adult woman checking her outfit in a bedroom mirror, ending with a small amused smile rather than a posed commercial finish.
Duration: 9 seconds.

[REFERENCES]
@image1 — identity. USE: face, hair, skin, body proportions. IGNORE: clothing, pose, room, lighting.
@image2 — outfit. USE: exact top, skirt, jewelry and shoes. IGNORE: person identity, background.

[CONTINUITY]
Keep hairstyle, jewelry count, outfit geometry and room layout unchanged. No sudden pose changes.

[STAGES]
0–3s: she looks at the outfit in the mirror, weight resting mostly on the back leg, then adjusts the hem once.
3–6s: she shifts weight forward, glances briefly toward the phone instead of staring into it, then smooths one strand of hair.
6–9s: she looks back at her reflection and gives a brief closed-mouth half-smile as the camera settles.

[LOOK]
Natural social realism. Practical bedroom/window light, realistic skin texture, slight asymmetry, no glossy beauty-commercial polish.

[CAMERA & PERFORMANCE]
Friend-filmed handheld phone at chest height, small operator sway and one minor reframing correction. Keep movements low-density and connected naturally.

[AVOID]
Perfect symmetry, over-smoothed skin, nonstop direct eye contact, cinematic dolly movement.
```

## 2. Anime action beat

```text
[GOAL]
A 7-second anime action beat: Character A evades a sword strike, pivots inside the attacker's guard, lands one energy-charged palm impact, then holds the recoil pose.
Duration: 7 seconds.

[REFERENCES]
@image1 — Character A model sheet. USE: face, hair silhouette, costume, proportions. IGNORE: sheet layout and background.
@image2 — Character B model sheet. USE: design and costume. IGNORE: pose/background.

[CONTINUITY]
Preserve costume layers, weapon hand, hair silhouette and blue energy color.

[STAGES]
0–2s: anticipation — A lowers center of gravity as B's blade begins the horizontal arc.
2–4s: A pivots outside the blade line, left foot planting behind B's lead foot; camera whip follows the turn.
4–6s: palm contacts chest; blue energy compresses at the contact point before expanding outward.
6–7s: hold the impact/recoil silhouette; effects dissipate enough to keep both poses readable.

[LOOK]
High-detail anime, strong silhouettes, crisp linework, controlled bloom, no photoreal conversion.

[CAMERA & PERFORMANCE]
Start medium three-quarter; whip 70 degrees with A's pivot; brief perspective push on impact, then settle.
```

## 3. Product hero shot

```text
[GOAL]
A 6-second athletic headphone product shot where the runner stays dynamic but the right ear cup remains visually locked as the hero product.
Duration: 6 seconds.

[REFERENCES]
@image1 — runner identity/build. USE: identity only. IGNORE: clothing/background.
@image2 — athletic wardrobe. USE: outfit only.
@image3 — headphones. USE: exact product shape, color and ear-cup details.
@video1 — motion reference. USE: running cadence and body-rig camera relationship. IGNORE: original person, product, location, grade and audio.

[CONTINUITY]
Headphones remain exact; right ear cup stays seated in the same orientation; wardrobe unchanged.

[CAMERA & PERFORMANCE]
Body-rig / snorricam relationship fixed to the runner so the right ear cup stays near frame center while track/background streak laterally with motion blur. Runner's shoulders and jaw show believable impact from stride; product itself remains stable.
```

## 4. Local edit (supported provider only)
User: "In this 10-second clip, change the red scarf to navy between 3 and 6 seconds, keeping everything else."
Plan: confirm source and time range. Native edit if available. CHANGE: scarf fabric color only during 3–6s; preserve weave, drape, contact, face, background, camera, audio and frames outside range. Ask whether the scarf should revert after 6s if the state transition is unclear. If no native edit exists, suggest compositing or a clearly labeled regeneration with fidelity caveat.

## 5. Extension
User: "Continue the attached hallway shot for 5 seconds."
Inspect last frame and preceding motion if available; do not invent them. Suppose the approved clip ends on a figure walking away under cool practical lights, moving screen-right, with a slow forward camera. Continue from that exact state: the figure slows at the doorway, rests one hand on the handle and stops before opening it; preserve screen direction, light and camera momentum. Use actual last frame if extension is unavailable but start-frame input is supported. Quote and obtain authorization before a paid render.

## 6. Music performance
User: "Make a 12-second performance clip to this original track."
Map actual audio cues if accessible; otherwise request timestamps or label illustrative timing. Example: 0–4s intimate verse, one restrained shoulder move; 4–8s build with measured push-in; 8–12s chorus hit, performer turns toward camera with one defined gesture. Keep wardrobe, stage, mic hand and direction consistent. Do not claim exact beat synchronization without inspected audio.

## 7. Technical demo
User: "Explain how this fictional magnetic case opens."
Use TECHNICAL_DEMO.md; verify the actual mechanism if it is a real product. A locked-off macro shows the closed seam, fingers lift the designated tab, then the open case holds steady. Add exact labels in post; do not invent technical claims.

## 8. Multi-clip continuity
User: "Plan a 45-second 9:16 ad on a provider limited to 15 seconds per clip."
Three 15-second units: introduce problem, demonstrate approved product action, conclude with payoff. Set matching start/end object states; choose one reference for product geometry, one for location and one for performer when needed. Use a single sound/edit timeline and an explicit cut between units. Leave exact logo and CTA to post. No paid calls for a planning request.

## 9. Provider not available
User: "Render the concept with Seedance 2.5 now." No supported tool is exposed.
Return the finished prompt, asset map and recommended settings, explicitly state no video was generated. Do not silently replace Seedance with another model or ask for an API key.

## 10. UGC ad with authorization boundary
User: "Make three paid test variations of this product clip." Draft three controlled variations (change camera, then performance, then opening hook only), price exact batch using the actual tool, request approval for total cost and reference transfer if required, and stop at the approved count. No fabricated testimonial or endorsements.
