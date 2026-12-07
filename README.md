# Seedance 2.5 Director | EVRYNTH
**Version 3.0.0 · MIT · Portable Agent Skill**

An AI video directing framework for turning a brief into a production-ready prompt, reference plan, storyboard, shot list or targeted repair. It can optionally render with an authorized Seedance-compatible tool; it does not include a video model or require a paid account for planning.

## What makes it different
- Directs commercials, UGC, anime, live-action narrative, fashion, music videos and educational demos.
- Uses reference roles and USE/IGNORE contracts, asset precedence, candidate testing, and state-specific references rather than generic prompt bloat.
- Compiles camera paths, observable motion, blocking and cut-to-cut continuity.
- Plans editing, extensions, connected scenes and long-form sequences with a continuity ledger.
- Diagnoses failures locally; changes one variable at a time.
- Separates confirmed provider capabilities from model-level capabilities. Optional rendering is cost- and permission-gated.

## Get started
See [INSTALL.md](INSTALL.md) for Codex, Claude Code, ChatGPT (eligible workspaces), Agensi and generic Agent Skills clients. Keep the skill folder and bundled reference files together.

Try:
- "Use Seedance 2.5 Director to plan a 15-second headphone commercial using these references."
- "Make a natural 9:16 phone-style product clip. Prompt only."
- "Create a connected 45-second narrative with shot prompts and continuity states."
- "Diagnose this clip's face drift and repair only the affected scope."
- "Render this approved shot with Seedance 2.5 if available; quote the cost first."

## Package
SKILL.md is the entry point; references/ contains optional genre, asset, editing, execution and QA modules; templates/ contains the reusable production plan. README, INSTALL, CHANGELOG and LICENSE accompany the distribution. Developer scripts, tests, CI and publication instructions are not required at runtime.

## Compatibility and limitations
The workflow is provider-independent, but settings, reference tags, modes and tools vary. The skill does not guarantee identity, physical correctness, exact timing, legible text, or perfect audio sync. Use real footage or post-production for exact claims, logos, captions, and critical technical details. No API credentials, scripts or dependencies are needed for prompt-only mode. External generation requires an authorized provider and may cost money.

The prompting layer is informed by the official [ModelArk prompting guide](https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide) and [Dreamina guide](https://dreamina.capcut.com/nl-nl/seedance/seedance-2-5-prompt); original EVRYNTH recipes are in [prompt craft](references/PROMPT_CRAFT.md). ModelArk-specific constraints are isolated in [its optional adapter](references/MODELARK_ADAPTER.md). No external prompt-optimizer installation is required.

See [capability notes](references/CAPABILITY_NOTES.md) for official sources and the distinction between model and provider. This is an independent community skill, not an official product of ByteDance, Agensi, OpenAI or Anthropic.

## Development
Install development dependencies and run the checks described in INSTALL.md. The test corpus is a manual agent-evaluation specification, not proof of actual model performance. See the repository's tests/ directory for evaluation cases and release criteria.

## License
MIT; copyright (c) 2026 walbeekb-cyber. EVRYNTH is the publisher label; the existing copyright notice is retained.
