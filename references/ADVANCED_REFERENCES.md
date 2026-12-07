# Advanced references: semantic control, keyframes and blocking

Source: [official ModelArk prompting guide](https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide) and [ByteDance technical introduction](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5), reviewed 2026-12-07. These are directing recommendations, not guaranteed fidelity.

## Classify assets before attaching

- **Semantic:** appearance, wardrobe, environment, material, motion, audio, creative style. Map each upload to its actor/object and active dimension.
- **Boundary anchor:** opening or closing image. Provider-native first/last-frame roles may fix the canvas; prompt-only semantic framing is a softer alternative.
- **Storyboard:** a single multi-panel sketch communicates scene order and composition. Use simple panels and supply camera, performance, time and style in the prompt.
- **Keyframe set:** separate images with a specified order or intended time. Use when visual checkpoints matter. Do not claim a precise keyframe API unless exposed.
- **Clay/motion:** simple shapes or rendered previs that carry camera, scale, blocking and movement. Bind the target style and character separately; do not inherit gray geometry as appearance unless intended.
- **Source clip:** actual material to edit or extend; protect all unmodified dimensions.

## Slot map

Maintain stable production IDs and separate provider upload labels. Example: C1 face + C1 full-body -> Images 1–2; C2 face -> Image 3; C1 voice -> Audio 1; camera previs -> Video 1. In prose explicitly connect the actor and voice, rather than relying on filenames or labels drawn on images. A single asset may control several compatible properties, but record its primary role and any active secondary roles. Bind only supplied assets. Use the actual provider syntax.

## Multiple keyframes

Example for a 10-second fictional paper-airplane flight: K1 shows folded plane in hand; K2 shows plane above desk; K3 shows it near the window. Place them in intended chronological order and describe the release, glide and landing path. Do not assume a composite storyboard will reproduce all panels exactly. If strict first/last framing is required, use native endpoint roles only when supported and check aspect ratio before generation.

## Clay and spatial transfer

Prepare a simple neutral previs with silhouettes, scale and a camera path. Remove visual clutter that does not convey blocking. Label only the intended transfer (e.g. actor positions and orbit timing). Use separate references for material, wardrobe and environment. If the clay asset includes cuts, decide explicitly whether to preserve those cuts or use one continuous take. Inspect the reference before asserting exact movement or timing. If a requested path is impossible, simplify or redesign the previs.

## Conflict prevention

Keep one identity group per actor. If reference clothes conflict with target wardrobe, lock identity and garment independently. Avoid incompatible start and end poses that cannot be connected within the duration. Before a render, check attachment count, upload order, media length, dimensions, rights, target aspect ratio, and intended locked versus free properties. Use fewer references when possible; higher model limits do not imply better output.
