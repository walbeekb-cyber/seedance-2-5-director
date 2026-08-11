# Installation and Usage

## ChatGPT

OpenAI's current Skills UI is available on eligible workspaces/accounts and supports uploading skill packages from your computer.

1. Download this repository/folder as a ZIP.
2. Make sure the ZIP contains the `seedance-2-5-director` folder with `SKILL.md` at its root.
3. In ChatGPT, open **Plugins** in the sidebar.
4. Open the **Skills** tab.
5. Choose **Create** → **Upload from computer** (wording can vary slightly by client/workspace).
6. Upload the skill ZIP/folder.
7. Install/enable the skill when prompted.
8. Start a new chat and ask for a Seedance task normally or explicitly say `Use Seedance 2.5 Director`.

Workspace admins may need to enable skill creation/upload/install permissions.

OpenAI reference: https://help.openai.com/en/articles/20001066

## Codex / local Agent Skills clients

A portable Agent Skill is a directory containing `SKILL.md`. For Codex-style local discovery, place or clone the folder into the skills directory used by your client.

Typical layout:

```text
~/.codex/skills/seedance-2-5-director/SKILL.md
```

On Windows this is commonly under your user profile's `.codex\skills` directory when `CODEX_HOME` has not been customized.

Example with Git:

```bash
git clone <PUBLIC_REPO_URL>
mkdir -p ~/.codex/skills
cp -R <repo>/seedance-2-5-director ~/.codex/skills/seedance-2-5-director
```

Restart/reload the client if it discovers skills only at startup.

## Claude Code

Claude Code and other Agent Skills-compatible clients can use the same folder because this package follows the open Agent Skills format. Install the skill through the client's skill installer, or place the directory in that client's configured skills location.

Do not flatten the folder: `SKILL.md` and its `references/` directory must stay together.

## Generic Agent Skills client

Minimum install requirement:

```text
<client skills directory>/seedance-2-5-director/SKILL.md
```

The parent folder name should match the frontmatter name `seedance-2-5-director`.

Validate against the open specification with the official/reference validator if your environment has it:

```bash
skills-ref validate ./seedance-2-5-director
```

Spec: https://agentskills.io/specification

## Usage patterns

### A. Prompt from an idea

```text
Use Seedance 2.5 Director. Make a 12-second vertical creator-style ad for these headphones. I want it to feel like a real phone clip, not a commercial, but the product must stay exact.
```

Expected routing: SOCIAL REALISM primary + COMMERCIAL secondary.

### B. Plan assets first

```text
Before writing the final Seedance prompt, tell me which character, wardrobe, product, location, state and motion references I should build and which ones are unnecessary.
```

Expected output: production plan + reference map.

### C. Anime

```text
Use the two attached model sheets and choreograph a 7-second anime sword exchange. Keep the silhouettes readable and don't photorealize the style.
```

Expected routing: ANIME/STYLIZED.

### D. Repair

```text
This generation has a drifting face, the backpack disappears, and the character crosses the street in the wrong direction. Diagnose it and change the minimum possible.
```

Expected routing: REPAIR; isolate identity, persistent prop and geography variables.

## What to provide for best results

Useful, not mandatory:

- desired duration and aspect ratio
- target platform/use case
- script/story beats
- attached character/product/location references
- which details are allowed to change vs must remain exact
- a failed output if asking for repair
- a motion/camera/audio reference when you want a specific performance grammar

The skill should not demand all of these for simple requests.
