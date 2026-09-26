# scripts/ (optional)

Executable helpers that Claude **runs** instead of rewriting the same code every
time (the code itself is not loaded into the conversation, only its output).
Good candidates:

- probing media (`ffprobe` → JSON summary of fps, resolution, color space, loudness)
- deterministic transforms (apply a `.cube` LUT, loudness-normalise, burn subtitles)
- validators (check a `shots.csv` against the style bible, detect missing files)

Rules:

- Self-contained, or dependencies documented at the top of the file
  (prefer Python standard library, `ffmpeg`/`ffprobe`, or a single `pip` package).
- Clear `--help`, clear error messages, non-zero exit code on failure.
- Never overwrite source media; write to a new file or an `out/` folder.
- No network calls or paid APIs without the user's explicit OK in the skill steps.
- Reference scripts from `SKILL.md` with a path relative to the skill folder
  (in Claude Code you can also use `${CLAUDE_SKILL_DIR}/scripts/…`).

Delete this README in a real skill (or replace it with actual scripts).
