# Audiovisual direction and dialogue

Sources: [ModelArk prompting guide](https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide), [video generation API reference](https://docs.byteplus.com/en/docs/modelark/create-video-generation-task-api). Reviewed 2026-12-07.

## Sound layers

Decide whether the clip needs speech, ambience, specific effects, score, or silence. Separate the layers; never imply that generated audio is an editable multitrack export. Identify source audio that must be preserved, replaced or ignored. Simple explicit negatives for unwanted music, subtitles or audio can be useful; use provider audio settings if supported. Exact captions, dialogue replacement, licensed music and final mix can be finished in post when needed.

## Dialogue direction

Give each character a stable identity and speaker label. Preserve exact user-supplied lines and requested spoken language, including punctuation and intended pauses. Specify the voice reference only if authorized and available. Add listener reaction, speaking gaze and mouth visibility only where relevant. Check whether the line fits the planned interval at a natural speaking pace. If not, prioritize speech or split the sequence instead of forcing rapid delivery.

Example, 10s two-person fictional scene:
0–3s: A sets a key on the counter and says in Dutch, "Dit is de laatste." B listens, looking at the key.
3–7s: B looks up and replies, "Dan moeten we nu gaan."
7–10s: A nods and picks up the key. Quiet room tone and key contact sound. No score, no subtitles. Keep speaker identity and timing clear. These are suggested beats, not a claim of exact lip sync.

## Music and effects

When audio can be inspected, map actual time points, downbeats or cue changes; otherwise ask for cue information or label the timing as illustrative. Define which visible movement or edit follows each important cue. Avoid over-synchronizing minor motion. For a shared track over multiple generated clips, retain one editorial master and add the approved recording after assembly when native generation cannot preserve it.

## Audio edit and extension

For dialogue localization, identify source clip and exact replacement text/language; preserve non-target effects, ambience and visuals, and request appropriate lip movement if supported. For sound removal, identify the layer to remove and the layers that remain. For an extension, record boundary ambience and audio intensity; inspect the join and plan a short editorial blend or level match where needed. Source media, spoken language, rights, and the actual tool's audio capabilities remain controlling.
