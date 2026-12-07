# Reference Architecture

## Reference role taxonomy

Assign each asset one primary function:

- identity
- body/build
- wardrobe
- product/prop
- location/environment
- spatial/blocking schematic
- style/look
- camera/motion
- performance/choreography
- audio/voice
- music/rhythm
- state variant
- edit/source clip

A single asset can contain multiple types of information, but the prompt should state which dimensions are active and which are ignored.

## Identity sheet

For a hero character, prefer a clean identity anchor plus body/build information. Avoid multiple equally prominent faces in one reference when only one identity should be copied. If a full-body panel repeats the face and causes drift, use a face-neutral body reference or a separate body sheet.

## Character candidates

Do not choose a hero only from still quality. Test 2–3 candidates with the same short motion prompt, same location, same wardrobe, and same camera. Change one candidate at a time and lock the one that maintains identity and performs best in motion.

## Location references

A flat front-on room image often provides weak depth cues for moving cameras. When possible, use an angled or three-quarter view showing foreground/midground/background relationships, entrances/exits, and surfaces that matter to action.

## Product and repeating props

Critical products and props deserve clean references, especially in close-up. For shape-sensitive products, a sheet with useful angles can reduce hallucinated geometry. Repeating props should not be left to regeneration from text if continuity is important.

## State variants

Create separate references for visually meaningful states:

- dry / wet
- clean / dirty
- intact / damaged
- coat on / coat off
- glasses on / off
- pre-run / post-run
- case closed / case open and packed

Name states clearly and define exact switch timing.

## Spatial references

When text fails to pin geography, use a map, diagram, storyboard, clay pass, white model, blocking frame, or annotated location reference. Show:

- character start positions
- direction of travel
- relative object scale
- key landmark anchors
- interaction zones
- camera path when relevant

Text then explains the schematic instead of trying to replace it.

## Video references

A motion reference must say exactly what transfers:

USE: camera arc, performer timing, walking cadence, edit rhythm, blocking, or effect timing.
IGNORE: original identity, wardrobe, location, color grade, sound, or other dimensions not meant to transfer.

## Audio references

Voice references should normally be isolated to voice character and dialogue delivery. Explicitly ignore source music, ambience, unrelated speech, and environmental noise unless those are also intended references.

## Asset precedence

When two assets touch the same dimension, declare precedence:

`@image1 controls identity; @image2 controls wardrobe. If they conflict, preserve @image1 face/body and apply @image2 clothing only.`

## Semantic references versus timeline anchors
A semantic reference controls selected attributes; a strict first/last frame controls a boundary image and may constrain the canvas. A collage storyboard is a high-level narrative guide, not a series of exact anchors. Separate keyframe images give more control when the provider supports them. Read ADVANCED_REFERENCES.md for an ordered slot map and temporal mapping. For references that jointly define one actor, group the assets by actor and dimension, avoiding duplicate characters. Rebuild slot numbers per generation unit, not globally.
