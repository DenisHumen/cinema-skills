# Contributing

Thanks for helping build a film crew out of skills. This file is the rulebook
for adding or changing a skill. Russian speakers: the README has a short
version in [README.ru.md](README.ru.md#-как-написать-навык); issues and PRs in Russian are welcome.

## 1. Where a skill goes

```text
skills/<discipline>/<skill-name>/SKILL.md
```

- **Discipline** — one of the existing folders in [`skills/`](skills/). A new
  discipline needs a discussion first; if accepted, add its folder to the
  `skills` array in [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json)
  and its prefix to `PREFIXES` in [`scripts/validate_skills.py`](scripts/validate_skills.py).
- **One skill = one folder.** Never put a `SKILL.md` directly in a discipline folder.

## 2. Naming

| Discipline | Prefix | Example |
|---|---|---|
| `00-pipeline` | `pipeline-` | `pipeline-orchestrator` |
| `screenwriting` | `script-` | `script-structure` |
| `directing` | `direct-` | `direct-shot-list` |
| `cinematography` | `camera-` | `camera-lighting` |
| `editing` | `edit-` | `edit-ffmpeg-recipes` |
| `color-grading` | `grade-` | `grade-look-builder` |
| `sound-and-voice` | `voice-` / `sound-` | `voice-tts`, `sound-mix` |
| `ai-generation` | `gen-` | `gen-character-sheet` |
| `titles-and-vfx` | `titles-` / `vfx-` | `vfx-cleanup` |
| `series-production` | `series-` | `series-continuity` |

- Lowercase letters, digits and single hyphens; max 64 characters.
- The folder name and the `name:` field in the frontmatter are **identical**.
- Names are unique across the whole repository (skills are installed flat into
  `~/.claude/skills/`, and the plugin exposes them as `/cinema:<name>`). The
  prefix keeps them grouped and avoids clashes with other people's skills.

## 3. SKILL.md rules

Start from [`templates/skill-template/SKILL.md`](templates/skill-template/SKILL.md).

**Frontmatter**

- `---` on the very first line.
- `name` (required) — see naming above.
- `description` (required, ≤ 1024 characters) — what the skill does **and when
  to use it**, with the words a user would actually type ("color grade",
  "LUT", "voice-over", "shot list", "continuity"). This is the only text Claude
  sees before deciding to load the skill, so make it specific.
- Optional, portable: `license`, `compatibility`, `metadata`.
- Claude Code-only fields (`argument-hint`, `allowed-tools`,
  `disable-model-invocation`, `context`, …) are fine, but note that claude.ai
  and the Skills API reject unknown keys — keep skills that should work there
  to the portable fields.

**Body**

- Sections: *When to use · When not to use · Inputs · Steps · Outputs · Quality checklist · Sources*.
- Under ~500 lines. Put long material in `references/` (loaded on demand) and
  reusable code in `scripts/` (executed, not loaded). Link each file from
  `SKILL.md` and say when to open it; keep links one level deep.
- Read and write the shared project documents: `style-bible.md`,
  `script/*.fountain`, `shots/*.csv`, `series-bible.md`
  (templates in [`templates/`](templates/)). Use the IDs defined there
  (`EP01_SC03_SH07`, `CH01`, `VO01_L001` …).
- Stop and ask the user before anything that spends money (paid APIs, long
  renders) or overwrites files. Never edit source media in place.
- Name the next skill in the pipeline at the end ("hand-off").
- English for skill texts (Claude answers in the user's language anyway).

**Scripts**

- Prefer the Python standard library, `ffmpeg`/`ffprobe`, or one well-known
  package; document dependencies at the top of the file.
- `--help`, clear errors, non-zero exit on failure, no network calls unless the
  skill's steps say so and the user agreed.

## 4. Copyright — no excerpts, ever

This repository is built on the principle that **ideas and techniques are free
to use, but other people's text is not.**

- **No verbatim quotes or excerpts** from books, screenplays, manuals, courses,
  articles or other people's skills — not even short ones, not in
  `references/`, not in comments, not in examples.
- **Explain principles in your own words** and apply them to our pipeline.
  Don't paraphrase a book chapter by chapter; synthesise across sources.
- **Credit** books by title, author and year in the skill's `Sources` section.
  Use [`references/bibliography.md`](references/bibliography.md) and add new
  books there (real, verifiable titles only).
- **Other skills and code:** link to them. Copy only if their license allows
  it, keep their license notice and attribution, and say so in the PR.
- **Examples** (scenes, dialogue, prompts, shot lists) must be original.
- **Media:** don't commit film stills, frames or audio you don't own. Use your
  own renders or clearly licensed material.
- **People:** no voice cloning or likeness generation of real people without
  their consent.

PRs that contain copied text will be asked to rewrite it before merge.

## 5. Before you open a PR

1. Tick the skill in its discipline's `README.md` (`- [x] \`name\` — …`).
2. Run the validator (needs `pip install pyyaml`):

   ```bash
   python scripts/validate_skills.py
   ```

3. Try it in Claude Code, for example:

   ```bash
   ./scripts/install.sh --project /tmp/test-film     # or .\scripts\install.ps1 -Project C:\tmp\test-film
   cd /tmp/test-film && claude                       # then /skills, and a real request
   ```

   or load the whole repo as a plugin for one session:
   `claude --plugin-dir /path/to/cinema-skills` (skills appear as `/cinema:<name>`).

4. In the PR description: what the skill does, one example request and what
   came out, the sources it summarises, and confirmation that all text is original.

The plugin intentionally has **no `version`** in `plugin.json`, so users who
installed it from the marketplace track the latest commit (`claude plugin
validate` warns about this — that is expected).

## License

By contributing you agree that your contribution is released under the
[MIT License](LICENSE) and that it is your own original work.
