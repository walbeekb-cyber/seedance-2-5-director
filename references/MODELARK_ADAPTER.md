# BytePlus ModelArk adapter (optional, provider-specific)

Documentation snapshot reviewed 2026-12-07. These are ModelArk API facts, not universal Seedance UI fields. Check the live API/schema and account entitlement before any call. No API credentials, network code or automatic requests are bundled.

Sources:
- https://docs.byteplus.com/en/docs/ModelArk/seedance-2-5
- https://docs.byteplus.com/en/docs/modelark/create-video-generation-task-api
- https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide
- https://docs.byteplus.com/en/docs/modelark/seedance-2-5?redirect=1

## Capability snapshot

| Model | Max image/video/audio counts | Documented output resolutions |
|---|---|---|
| Dreamina-Seedance-2.5 | 30 / 10 / 10 | 480p, 720p, 1080p, 4k |
| Dreamina-Seedance-2.5-flash | 10 / 5 / 5 | 480p, 720p |

Counts are per modality, not a promise that all maxima are usable together. Check total durations, dimensions, media formats, file size and any combined restrictions in the current API. The standard model supports 4–30-second generation or automatic duration (-1) according to its current API; edit duration is inherited. 1080p/4k may require HEVC/10-bit handling. The API recommends English prompts no longer than 1,000 words (or 500 Chinese characters); do not treat that recommendation as an ideal prompt length. For unsupported prompt languages use a supported prompt language while preserving exact spoken lines where feasible; verify actual speech support.

## Intent-to-parameter matrix

| Intent | Input role(s) | Special settings |
|---|---|---|
| New text-to-video | text | Normal supported duration and ratio |
| New semantic reference video | reference_image/video/audio | Normal supported settings, subject to current schema |
| Strict first frame / first+last frames | first_frame; optionally last_frame | ratio=adaptive; canvas follows first frame |
| Source clip edit | reference_video | omni_reference_task_type=edit; ratio=adaptive; duration=-1; source 4–30s |
| Source clip extension | reference_video | omni_reference_task_type=extend; ratio=adaptive; specify extension direction in prompt |

For explicit new-reference generation, avoid accidental edit or continuation language; for an edit or extension, identify the target source and use the matching intent. If mode is unresolved, do not guess a new model parameter; confirm the mode or provide a portable draft. Use an actual endpoint/model ID, not an invented model string. Native role names above are parameter values; prompt labels are not interchangeable with them. Use only supported combinations.

## Troubleshooting

InvalidParameter.TaskTypeMismatch: reconcile the intended job with the declared task type and prompt language. InvalidParameter.TaskTypeConstraint: review input role, source length, ratio/duration and locked settings. Check the job state and charge before any retry. Do not work around portrait or authorization rules: ModelArk documents restrictions on direct real-face references; use its permitted authorized asset workflow if available, or choose another compliant workflow with permission.

If the live tool supports draft mode, check its restrictions and price; ModelArk documents 480p draft previews for the standard model. A draft is not a final render, and upgrading it must be separately authorized unless already in scope. For native extension, inspect whether the returned media is the extension segment or combined output, and measure its actual length before assembling. Never infer the result shape from a prompt.

## Example request plan (not executable payload)

For a 12s source clip with a fictional mug recolor at 4–7s: choose edit, assign the actual clip to reference_video, use adaptive ratio and inherited duration; prompt for red-to-cream change during the chosen interval, preserving other content. Confirm the current schema, access and cost before rendering. If the user also wants a new aspect ratio, explain the lock and offer a separate approved reframing operation. No hidden or invented fields.
