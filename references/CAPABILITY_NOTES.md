# Capability Notes and Verification Policy

This skill deliberately separates **workflow logic** from **product-surface claims**.

## Verified foundation

ByteDance's official Seedance 2.0 documentation establishes the core multimodal design that remains relevant to later Seedance workflows: text, image, audio, and video references; reference-to-video behavior; camera/performance referencing; editing; extension; synchronized audiovisual generation; and multi-shot creation.

Official sources:

- https://seed.bytedance.com/en/seedance2_0
- https://seed.bytedance.com/blog/seedance-2-0-official-launch

## Seedance 2.5 status

As of 2026-08-11, public descriptions of Seedance 2.5 are not perfectly consistent across ByteDance/CapCut surfaces and third-party reports. Dreamina/CapCut pages advertise capabilities such as longer generation, multimodal references, R2V/blocking control and local editing, while some pages still use rollout/coming-soon language. Therefore:

- do not hard-code exact reference-count, duration, resolution, beta-length, or UI-label assumptions into prompts;
- inspect the user's current Seedance surface when possible;
- if a requested control is unavailable, preserve the directing logic and translate it to the nearest supported workflow;
- treat white-model/clay/blocking inputs as optional control assets, not as universally available UI features.

Relevant product/reporting sources:

- https://dreamina.capcut.com/seedance/seedance-2-5
- https://www.businessinsider.com/seedance-bytedance-education-push-study-app-gauth-ai-animations-2026-7

## Capability gate

Before instructing a user to click or use a Seedance feature, verify one of:

1. user showed the control in their UI;
2. current official product documentation confirms it for that surface;
3. user explicitly says their provider exposes it.

Otherwise phrase it as an optional workflow: “If your Seedance 2.5 surface exposes R2V/blocking/local edit, use it here; otherwise use the supplied reference/blocking strategy in a normal reference generation.”
