# Capability notes and provider verification
Last documentation review: 2026-12-07. Model capabilities are not a promise about every deployment.

## Verified model-level foundation
ByteDance Seed officially announced Seedance 2.5 on 2026-07-31. The announcement describes up to 30 seconds in a generation, multiple extension rounds, up to 30 image / 10 video / 10 audio reference inputs, and targeted timestamp-based audio/video editing. The product page describes an option to extend twice, white-model control, green-screen editing and improved camera/performance referencing. Treat those as model-level claims; individual surfaces can expose fewer options or different constraints. Do not assume the reference maxima can be combined or that every mode accepts them.

Primary sources:
- https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5
- https://seed.bytedance.com/en/seedance2_5

## Provider capability profile
Before committing to settings, identify provider, model/version, mode and available reference types. Read the actual current tool schema, UI or official provider documentation. Capture duration choices, aspect ratios, resolution, prompt length, file constraints, reference count, audio generation, editing/extension, first/last-frame support and quoted cost only where relevant. Mark each as confirmed, unknown or unavailable. Never invent a field, default, price, file URL, seed, negative prompt input, or API endpoint.

If the surface is unknown, provide a provider-neutral prompt, label settings as recommendations, and note which capabilities require verification. If the requested duration exceeds a verified limit, propose connected units; do not silently shorten. If multimodal references are unavailable, translate to a usable start-frame or text-only approach and disclose compromises. Timestamp descriptions are creative instructions, not guaranteed frame-accurate controls.

## Provider integration
The Agensi catalog lists ByteDance: Seedance 2.5 as an optional rendering tool. Use its live listed schema and current quote, not hardcoded fields or prices. See EXECUTION.md. Other providers (including Higgsfield) vary: do not infer availability from the model name. A provider can expose text/image-to-video but not native video editing or extension.

Sources:
- https://www.agensi.io/tools/video
- https://www.agensi.io/docs/tools-in-skills
- https://www.agensi.io/docs/skills-that-use-tools

Do not browse or call tools solely to verify model capabilities if the task only needs a portable prompt. Verify when a setting or execution actually depends on them.

## Official prompting and API research (reviewed 2026-12-07)
ModelArk documents separate semantic-reference and anchored-input workflows, explicit edit/extend task selection, model-specific output and input requirements. Standard 2.5 and 2.5 Flash are distinct; Flash has lower reference counts and output-resolution choices. See MODELARK_ADAPTER.md for the provider-specific snapshot; never assume these fields exist on Agensi, Higgsfield or another wrapper.

Primary references:
- https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide
- https://docs.byteplus.com/en/docs/ModelArk/seedance-2-5
- https://docs.byteplus.com/en/docs/modelark/create-video-generation-task-api
- https://dreamina.capcut.com/nl-nl/seedance/seedance-2-5-prompt
- https://docs.byteplus.com/en/docs/ModelArk/ark-document-skills

BytePlus also offers an independent prompt optimizer named sd25-pe. This skill does not bundle, install, execute or depend on it. Its existence is noted for comparison; EVRYNTH provides original directing, production and QA workflows. All examples in the new modules are original illustrative examples, not claimed render results.
