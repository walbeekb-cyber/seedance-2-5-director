# Publish to GitHub

Recommended repository name: `seedance-2-5-director`

## Option 1 — GitHub web (easiest)

1. Go to GitHub → **New repository**.
2. Repository name: `seedance-2-5-director`.
3. Set visibility to **Public**.
4. Do not initialize with a README if you plan to upload the complete folder directly.
5. Create the repository.
6. Choose **Add file → Upload files**.
7. Upload all files and folders from this skill package so `SKILL.md` is at the repository root.
8. Commit to `main` with message: `feat: publish Seedance 2.5 Director v2.0.0`.
9. In **About**, use a description such as: `Universal production-directing Agent Skill for Seedance 2.5: ads, anime, social realism, narrative, references, continuity, choreography and repair.`
10. Optional topics: `agent-skills`, `seedance`, `ai-video`, `prompt-engineering`, `video-generation`, `codex`, `claude-code`.

## Option 2 — GitHub CLI

From the directory that contains the `seedance-2-5-director` folder:

```bash
cd seedance-2-5-director
git init
git add .
git commit -m "feat: publish Seedance 2.5 Director v2.0.0"
git branch -M main
gh repo create seedance-2-5-director --public --source=. --remote=origin --push
```

## Option 3 — Existing repository as a subfolder

If you deliberately want to host the skill inside another public repo:

```text
some-public-repo/
└── seedance-2-5-director/
    ├── SKILL.md
    ├── references/
    └── ...
```

For direct installation from GitHub, a dedicated repository is cleaner because the skill folder is the repository root.

## Release checklist

- [ ] Repository is public.
- [ ] `SKILL.md` is present at the skill root.
- [ ] Frontmatter `name` is `seedance-2-5-director`.
- [ ] `references/` remains next to `SKILL.md`.
- [ ] `python scripts/validate_structure.py` prints `PASS`.
- [ ] README links to `INSTALL.md`.
- [ ] MIT license is present.
- [ ] Tag release `v2.0.0` after first public commit.

Optional release commands:

```bash
git tag v2.0.0
git push origin v2.0.0
gh release create v2.0.0 --title "Seedance 2.5 Director v2.0.0" --notes-file CHANGELOG.md
```
