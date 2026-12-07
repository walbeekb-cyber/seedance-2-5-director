# Install and use

## Codex
Clone the repository into the project or user skill directory. Current documented locations are .agents/skills/ (project) and ~/.agents/skills/ (user). For older clients, follow their configured discovery locations.

macOS/Linux (user scope):
    mkdir -p "$HOME/.agents/skills"
    git clone https://github.com/walbeekb-cyber/seedance-2-5-director.git "$HOME/.agents/skills/seedance-2-5-director"

Windows PowerShell (user scope):
    $dir = Join-Path $HOME ".agents/skills"
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    git clone https://github.com/walbeekb-cyber/seedance-2-5-director.git (Join-Path $dir "seedance-2-5-director")

For project scope use the project's .agents/skills/ directory instead. If already installed via Git, review local changes and update via git pull; do not overwrite custom edits. Start a new agent session and explicitly request the skill. Official example: https://developers.openai.com/api/reference/cli

## Claude Code
Use the same commands with .claude/skills/ instead of .agents/skills/. For project scope use .claude/skills/ inside the project. Verify SKILL.md is directly inside seedance-2-5-director/ and references/ and templates/ are next to it. Start a new session and ask to use the skill.
Docs: https://code.claude.com/docs/en/skills

## ChatGPT
On eligible workspaces with Skills enabled, open Plugins > Skills > Add > Upload from your computer. Upload the portable skill package, review the scan and install it. Availability is controlled by plan/product and workspace policy; do not assume all personal accounts support this workflow. If upload is unavailable, use Codex or another supported client.
Docs: https://help.openai.com/en/articles/20001066-skills-in-chatgpt

## Agensi
In Creator Studio, upload the Agensi ZIP produced by scripts/build_distribution.py (or the matching reviewed CI artifact). It has a single root SKILL.md and bundled Markdown resources, no developer scripts or dependencies. Choose free or paid listing; confirm version, listing description, license and tools. Add the optional listed ByteDance: Seedance 2.5 tool only if rendering is desired; verify its schema and current price. Submit for security scan and review. For a planning-only listing, leave tools off and describe that limitation. Buyers install via their authorized Agensi connection. Test your own live listing after review; no tool purchase is needed to test text-only workflows.
Docs: https://www.agensi.io/docs/packaging and https://www.agensi.io/docs/tools-in-skills

## Generic Agent Skills client
Extract the portable ZIP into the client's documented skills directory. The folder must be named seedance-2-5-director and contain SKILL.md, references/, templates/ and LICENSE. Do not flatten or separate the references. No runtime dependencies. Verify against https://agentskills.io/specification.

## Developer validation and packaging
From a checkout of this repository, with Python 3.10+:
    python -m pip install -r requirements-dev.txt
    python scripts/validate_structure.py
    python -m unittest discover -s tests -v
    python scripts/build_distribution.py

Outputs in dist/: a root-layout Agensi ZIP and a nested-folder portable ZIP, plus SHA-256 checksums. Developer validation does not call any video tools, and it does not replace live agent or marketplace reviews. If installing from a ZIP extracted into a differently named folder, rename the skill folder before local discovery.
