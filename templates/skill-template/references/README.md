# references/ (optional)

Extra documentation that Claude reads **only when the task needs it**. Files here
cost nothing until they are opened, so this is the place for anything long:

- command recipes (for example, a page of ffmpeg filter chains for grading)
- lookup tables (shot sizes, lens equivalents, loudness targets per platform)
- longer explanations of a technique, written in your own words
- worked examples of good input and output

Rules:

- Link every file from `SKILL.md` with a relative link, e.g.
  `[ffmpeg recipes](references/ffmpeg-recipes.md)`, and say when to open it.
- Keep references one level deep: `SKILL.md` → `references/x.md`, not a chain of links.
- One topic per file; smaller files mean less context used.
- Original text only — no excerpts from books, manuals or other people's skills.

Delete this README in a real skill (or replace it with actual reference files).
