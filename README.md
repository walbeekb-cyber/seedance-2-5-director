# Seedance 2.5 Director — Public Agent Skill

A production-directing skill for Seedance video generation. It routes the user's request into the right production grammar, plans references and continuity, compiles practical Seedance prompts, and repairs failed generations without blindly rewriting everything.

## What it handles

- cinematic commercials and product films
- creator-style / UGC ads
- anime and stylized films
- live-action narrative scenes
- natural social-media realism and clearly-adult glamour content
- fashion and beauty editorials
- music videos and performance clips
- reference-to-video / multimodal workflows
- video editing and extension
- state changes (dry/wet, outfit changes, damage states, props open/closed)
- match cuts and clip-to-clip continuity
- choreography and hand/object interaction
- blocking maps, storyboards, clay/white-model or schematic references when supported
- systematic repair of identity, wardrobe, prop, geography, camera, motion, lighting and realism failures

## Why this is a skill instead of one giant prompt

The open Agent Skills format uses progressive disclosure: a compact `SKILL.md` is loaded when relevant, while specialized reference files are read only when needed. That keeps general prompts lightweight but allows deep production logic for complex work.

## Repository structure

```text
seedance-2-5-director/
├── SKILL.md
├── README.md
├── INSTALL.md
├── CHANGELOG.md
├── LICENSE
├── references/
│   ├── PRODUCTION_ROUTER.md
│   ├── REFERENCE_ARCHITECTURE.md
│   ├── COMMERCIAL.md
│   ├── ANIME_STYLIZED.md
│   ├── SOCIAL_REALISM.md
│   ├── NARRATIVE.md
│   ├── FASHION_BEAUTY.md
│   ├── MUSIC_VIDEO.md
│   ├── REPAIR.md
│   ├── CAPABILITY_NOTES.md
│   └── EXAMPLES.md
└── scripts/
    └── validate_structure.py
```

## The key design idea

**Prompt complexity follows production complexity.**

A one-take social clip should stay short. A reference-heavy ad with two characters, props, wardrobe states, matched transitions, voice, camera reference and precise blocking deserves a structured production plan.

## Quick use

After installing, ask normally:

- `Use Seedance 2.5 Director to turn this product brief and references into a 15-second ad.`
- `Make this anime fight readable and preserve both character model sheets.`
- `Make this adult creator reel feel natural and not AI-generated.`
- `Diagnose why the face and outfit drift in this generation, then repair only the failing parts.`
- `Plan the references I should create before generating this 4-scene film.`

The agent can also activate the skill automatically when its description matches the task, depending on the client.

## Installation

See [`INSTALL.md`](./INSTALL.md) for ChatGPT, Codex, Claude Code, and generic Agent Skills clients.

## Seedance capability caveat

Seedance 2.5 availability and exposed controls can differ by product surface/provider. The skill intentionally uses a **capability gate**: it never assumes that a 2.5 feature or exact input limit is available just because another surface advertises it. Directing logic remains valid even when the UI exposes a smaller subset of controls. See `references/CAPABILITY_NOTES.md`.

## Research basis

The workflow combines:

1. ByteDance Seed's official Seedance multimodal/reference/editing principles.
2. Current Seedance 2.5 product/reporting material, treated conservatively where rollout claims conflict.
3. Production learnings from iterative Seedance workflows: asset candidate testing, reference role isolation, state sheets, connected shot lists, local/global repair, choreography, spatial schematics and match-cut contracts.
4. The Agent Skills open standard and OpenAI Skills guidance.

Primary standards/docs:

- Agent Skills specification: https://agentskills.io/specification
- OpenAI Academy — Using skills: https://openai.com/academy/skills/
- OpenAI Help — Skills in ChatGPT: https://help.openai.com/en/articles/20001066
- ByteDance Seedance 2.0: https://seed.bytedance.com/en/seedance2_0
- ByteDance Seedance 2.0 launch: https://seed.bytedance.com/blog/seedance-2-0-official-launch

2.5 product/status references:

- Dreamina/CapCut Seedance 2.5: https://dreamina.capcut.com/seedance/seedance-2-5
- Business Insider report on the July 31, 2026 Seedance 2.5 launch/update and 30-second generation: https://www.businessinsider.com/seedance-bytedance-education-push-study-app-gauth-ai-animations-2026-7

## License

MIT.
