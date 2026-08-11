# Repair Matrix

Diagnose first. Change the smallest plausible cause.

| Failure | Likely cause | First repair |
|---|---|---|
| Identity drifts | competing faces / weak identity anchor / too many refs | isolate one identity reference; strip competing face information |
| Face looks plastic | edited asset lost texture / beauty grammar too strong | restore high-detail identity source; reduce beauty smoothing/look instructions |
| Wardrobe changes | outfit described only in text / conflicting refs | add exact wardrobe reference or dedicated state sheet; declare precedence |
| Product/prop changes | no clean object reference / too many interactions | add clean object reference; isolate critical interaction into its own shot |
| Hands fail on object | action too dense / unclear contact geometry | simplify beat; specify hand, grip, contact point, and action order |
| Character walks wrong way | weak geography | lock left-to-right/right-to-left; add landmark or blocking schematic |
| Object scale changes | text-only spatial relation | add spatial/blocking reference with relative scale |
| Dance/action feels generic | adjective-only motion | compile into 3–6 concrete mechanics/key poses |
| Camera is static | camera mood but no path | specify start position, path, endpoint, distance, and rig behavior |
| Camera is chaotic | conflicting movements / too much camera language | choose one dominant move and one secondary adjustment |
| Action is rushed | too many independent beats | split into A/B/C units or remove low-priority beats |
| Wet/damaged transformation deforms face | one reference forced across states | create separate state reference and explicit switch timing |
| Lighting wrong in all scenes | global look problem | edit global style rule |
| Lighting wrong in one scene | scene-specific need | local override only |
| Match cut fails | no transition contract | match same hand, pose phase, screen position, direction, framing/velocity |
| Social clip feels AI | over-direction / perfect light / glossy skin | remove instructions; use practical camera/light and micro-imperfection |
| Anime action unreadable | effects/motion overwhelm silhouettes | define key poses first; reduce effects during contact frames |
| Reference style leaks | IGNORE rules missing | explicitly ignore style/color/background/lens from identity/prop refs |

## One-variable repair protocol

1. Name the failure.
2. Freeze what already works.
3. Pick the single strongest causal hypothesis.
4. Change one prompt block or one reference.
5. Regenerate/test.
6. Compare side-by-side.
7. Keep or revert based on the target failure only.
8. Move to the next variable if necessary.

## When to stop prompting

If repeated generations fail on geometry despite increasingly detailed prose, stop. Improve the source asset, create a spatial reference, simplify the shot, or split the action. More words are not always more control.
