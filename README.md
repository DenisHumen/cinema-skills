<div align="center">

<img src="docs/assets/banner.png" alt="Cinema Skills — Claude skills for cinematic AI video" width="100%" />

# Cinema Skills

**A growing library of Claude Agent Skills for cinematic AI-assisted video production — from a script to directed scenes to a graded, voiced mini-series, all in one consistent style.**

Screenwriting · Directing · Cinematography · Editing · Color grading · Sound & voice-over · AI generation · Titles & VFX · Series production

[![License: MIT](https://img.shields.io/badge/license-MIT-ff7a24?style=for-the-badge)](LICENSE)
[![Claude Agent Skills](https://img.shields.io/badge/Claude-Agent%20Skills-d97757?style=for-the-badge&logo=anthropic&logoColor=white)](https://code.claude.com/docs/en/skills)
[![Agent Skills standard](https://img.shields.io/badge/standard-agentskills.io-14a79a?style=for-the-badge)](https://agentskills.io)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin%20marketplace-e8524a?style=for-the-badge)](#-install)
[![Disciplines](https://img.shields.io/badge/disciplines-10-ffb060?style=for-the-badge)](skills/)
[![Validate](https://img.shields.io/github/actions/workflow/status/DenisHumen/cinema-skills/validate.yml?branch=main&style=for-the-badge&label=validate)](https://github.com/DenisHumen/cinema-skills/actions/workflows/validate.yml)

**English** · [Русский](README.ru.md)

[**🚀 Install**](#-install) &nbsp;·&nbsp; [Pipeline](#-the-pipeline) &nbsp;·&nbsp; [Repo map](#-repo-map) &nbsp;·&nbsp; [Roadmap](#-roadmap) &nbsp;·&nbsp; [Related skills](#-related-open-source-skills) &nbsp;·&nbsp; [Bibliography](references/bibliography.md)

</div>

---

Video models can already render a beautiful five-second clip. A film is something else: a story that holds, scenes that are *directed*, shots that cut together, one look from the first frame to the last, a voice that stays the same voice, and episode 7 that still feels like episode 1. **Cinema Skills teaches Claude the crafts behind that** — one skill per job, the way a film crew splits the work — and ties them together with a style bible and a pipeline skill that runs them in order.

> [!NOTE]
> **Status: structure first.** The repository layout, templates, plugin marketplace, validation and bibliography are in place; skills are being added discipline by discipline. Star or watch the repo to follow along — every discipline folder lists its planned skills as a checklist.

## 🎬 The pipeline

```mermaid
flowchart LR
  A[Brief] --> B[Script] --> C[Style bible] --> D[Shot list] --> E["Sources<br/>camera · AI · stock"] --> F[Edit] --> G[Grade] --> H[Sound & voice] --> I[Export]
  C -. one look for every step .-> G
```

| Stage | What happens | Main document |
|---|---|---|
| **Brief** | idea, audience, format, tone, references, budget | `brief.md` |
| **Script** | premise → structure → scenes → dialogue, in plain-text Fountain | `script/ep01.fountain` |
| **Style bible** | palette, grade/LUT notes, lenses, framing rules, sound palette, voice, character locks | `style-bible.md` |
| **Shot list** | scene breakdown, coverage, shot sizes, moves, durations — stable IDs | `shots/ep01_shots.csv` |
| **Sources** | camera footage, AI keyframes → image-to-video clips, stock — all matching the style bible | `sources/`, `prompts/`, `refs/` |
| **Edit** | assembly, rhythm, subtitles, timeline export for Resolve / Premiere | `edit/` |
| **Grade** | color management, shot matching, show LUT, film texture, QC | `grade/` |
| **Sound & voice** | voice-over (TTS), dialogue edit, sound design, music, mix & loudness | `audio/` |
| **Export** | masters and platform versions (16:9 / 9:16), captions, thumbnails | `exports/` |

For series, a **series bible** (arcs, episode format, continuity log) wraps the whole chain.

## 📂 Repo map

```text
cinema-skills/
├── .claude-plugin/
│   ├── marketplace.json      # makes this repo a Claude Code plugin marketplace
│   └── plugin.json           # the "cinema" plugin: registers every discipline folder
├── skills/                   # one folder per discipline → one folder per skill → SKILL.md
│   ├── 00-pipeline/          # orchestrator: brief → … → export
│   ├── screenwriting/
│   ├── directing/
│   ├── cinematography/
│   ├── editing/
│   ├── color-grading/
│   ├── sound-and-voice/
│   ├── ai-generation/
│   ├── titles-and-vfx/
│   └── series-production/
├── templates/
│   ├── skill-template/       # SKILL.md skeleton + references/ + scripts/
│   ├── style-bible.md
│   ├── screenplay.fountain
│   ├── shot-list.csv / shot-list.md
│   └── series-bible.md
├── references/
│   └── bibliography.md       # 148 books by discipline (titles only, no excerpts)
├── scripts/
│   ├── install.sh / install.ps1   # copy skills into ~/.claude/skills or a project
│   └── validate_skills.py         # frontmatter + naming checks (also runs in CI)
├── docs/assets/              # banners (+ HTML source)
├── CONTRIBUTING.md
└── LICENSE
```

## 🎞️ Disciplines

| # | Folder | Covers | Skill prefix |
|---|---|---|---|
| 00 | [`00-pipeline`](skills/00-pipeline/) | brief, project setup, style bible, stage gates, export | `pipeline-` |
| 01 | [`screenwriting`](skills/screenwriting/) | premise, structure, characters, scenes, dialogue, Fountain | `script-` |
| 02 | [`directing`](skills/directing/) | scene breakdown, shot lists, blocking, storyboards, performance | `direct-` |
| 03 | [`cinematography`](skills/cinematography/) | framing, lenses, movement, lighting, look design | `camera-` |
| 04 | [`editing`](skills/editing/) | assembly, rhythm, ffmpeg recipes, subtitles, OTIO/EDL/FCPXML | `edit-` |
| 05 | [`color-grading`](skills/color-grading/) | color management, correction, LUTs, shot matching, film emulation, QC | `grade-` |
| 06 | [`sound-and-voice`](skills/sound-and-voice/) | voice design, TTS voice-over, dubbing, sound design, music, mix | `voice-` / `sound-` |
| 07 | [`ai-generation`](skills/ai-generation/) | video remake and clone, style lock, consistent characters, keyframes, image-to-video, drift checks | `gen-` |
| 08 | [`titles-and-vfx`](skills/titles-and-vfx/) | titles, lower thirds, credits, compositing, cleanup, transitions | `titles-` / `vfx-` |
| 09 | [`series-production`](skills/series-production/) | series bible, season arcs, episodes, continuity, tracking | `series-` |

## 🚀 Install

To test the shipped screenwriting, directing, and cinematography skills without installing Claude Code locally, [run Cinema Skills in your browser](https://socialistic.ai/en/skill/cinema-skills-72460c?utm_source=github&utm_medium=readme&utm_campaign=20261213-film-tv-writer-skills&utm_content=hyperlink) (start from a story idea or paste a Fountain scene).

### Option 1 — plugin marketplace (recommended)

Inside Claude Code:

```text
/plugin marketplace add DenisHumen/cinema-skills
/plugin install cinema@cinema-skills
```

Skills show up as `/cinema:<skill-name>` (for example `/cinema:grade-look-builder`), and Claude also picks them automatically when a request matches a skill's description. The plugin has no pinned version, so it tracks this repository's commits: get new skills with `/plugin marketplace update cinema-skills`, or turn on auto-update for the marketplace under **Marketplaces** in `/plugin`.

### Option 2 — personal skills (every project on this machine)

```bash
git clone https://github.com/DenisHumen/cinema-skills.git
cd cinema-skills
./scripts/install.sh                 # macOS / Linux / Git Bash  → ~/.claude/skills/
.\scripts\install.ps1                # Windows PowerShell        → %USERPROFILE%\.claude\skills\
./scripts/install.sh color-grading   # only some disciplines
```

### Option 3 — one project only

```bash
./scripts/install.sh --project /path/to/my-film          # → /path/to/my-film/.claude/skills/
.\scripts\install.ps1 -Project C:\films\my-film
cp -r skills/color-grading/grade-look-builder /path/to/my-film/.claude/skills/   # a single skill by hand
```

Run `/skills` in Claude Code to check what is loaded. Every skill follows the open [Agent Skills](https://agentskills.io) format, so a single skill folder also works in other agents that read `SKILL.md`.

## 📝 Writing a skill

1. Pick the discipline folder and a name with its prefix, e.g. `skills/color-grading/grade-look-builder/`.
2. Copy [`templates/skill-template/`](templates/skill-template/) there; set `name:` (= folder name) and a trigger-rich `description:`.
3. Fill *When to use → Inputs → Steps → Outputs → Quality checklist*; keep `SKILL.md` under ~500 lines, move depth to `references/`, reusable code to `scripts/`.
4. Write in your own words — **no excerpts from books or other skills** (see below).
5. Tick the skill in the discipline's `README.md`, run `python scripts/validate_skills.py`, open a PR.

Full rules: [CONTRIBUTING.md](CONTRIBUTING.md).

## 🧭 Roadmap

- [x] Repository structure, plugin marketplace, templates, validation CI, bibliography
- [ ] `00-pipeline` — orchestrator, brief, project init, style bible, review gates, export
- [ ] `screenwriting` — premise → structure → scenes → dialogue → script doctor
- [ ] `directing` — scene breakdown, shot list, blocking, storyboard, performance
- [ ] `cinematography` — framing, lenses & movement, lighting, look design
- [ ] `editing` — assembly, rhythm, ffmpeg recipes, subtitles, timeline exchange
- [ ] `color-grading` — color management, correction, look/LUT builder, shot matching, film emulation, QC
- [ ] `sound-and-voice` — voice casting, TTS voice-over, dialogue edit, sound design, music, mix
- [ ] `ai-generation` — style lock, character sheets, keyframes, image-to-video, continuity checks
- [ ] `titles-and-vfx` — titles, programmatic motion graphics, compositing, cleanup
- [ ] `series-production` — series bible, season arc, episode breakdown, continuity, tracker
- [ ] An example short film and a 3-episode mini-series made end-to-end with these skills
- [ ] Evals for the key skills (`claude plugin eval`)

## 🔗 Related open-source skills

Researched in September 2026 before starting this repo. None of them covers the whole *script → directed, graded, voiced series in one style* pipeline in English/Russian, which is why this library exists — but they are worth knowing and can be installed side by side. Licenses are as declared by each repository; nothing from them is copied here.

| Project | License | What it is | Verdict |
|---|---|---|---|
| [smixs/visual-skills](https://github.com/smixs/visual-skills) | CC BY 4.0 | Two skills (video, image): cinematic dramaturgy rules + exact prompt syntax for Seedance, Kling, Veo, Nano Banana, GPT Image | Closest in spirit to our `directing` + `ai-generation`; best reference for model-specific prompting |
| [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) | MIT | 11-skill AI micro-drama pipeline: script → visual bible → storyboard → image/video prompts → edit → review, with continuity locks | Most complete end-to-end pipeline; Chinese-first — a model for `series-production` |
| [eternityspring/shuohao-skills](https://github.com/eternityspring/shuohao-skills) | Apache-2.0 | AI short-drama pre-production: character bibles, adaptation outlines, art bibles, screenplays, storyboards | Strong pre-production; Chinese only |
| [jtydhr88/screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) | MIT | 26 screenwriting / TV-writing / dramaturgy skills, installable as a plugin; bodies in Chinese, answers in any language | Deepest screenwriting set available today; complements our `screenwriting` |
| [browser-use/video-use](https://github.com/browser-use/video-use) | MIT | Folder of raw footage → `final.mp4`: filler-word cuts, auto grade, subtitles, overlays, self-review (ffmpeg; ElevenLabs for transcription) | Best choice for editing real footage; complements our `editing` |
| [isaacrowntree/color-grade-ai](https://github.com/isaacrowntree/color-grade-ai) | MIT | Frame analysis → correction `.cube` LUT for DaVinci Resolve / Premiere, log-vs-Rec.709 aware | Useful building block next to our `color-grading` |
| [elevenlabs/skills](https://github.com/elevenlabs/skills) | MIT | Official skills: text-to-speech, sound effects, music, dubbing, voice changer, speech-to-text | Ready voice-over / SFX layer (paid API) |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | no license file | Official Remotion best-practice skills for programmatic video | Good for `titles-and-vfx`; check Remotion's own license for commercial use |
| [aicontentskills/ai-video-storyboard-skill](https://github.com/aicontentskills/ai-video-storyboard-skill) | no license | Brief → 6–18-shot storyboard with a shared visual theme and post checklist | Same idea as our style bible + shot list; read-only reference |
| [FreeTWAI-AI/ai-short-drama](https://github.com/FreeTWAI-AI/ai-short-drama) | MIT | Season/episode arcs, continuity, model-aware shot timelines, resumable workflow | Promising for `series-production`, very new |

Format reference: [anthropics/skills](https://github.com/anthropics/skills) (official examples and `skill-creator`) and the [Agent Skills specification](https://agentskills.io/specification).

## 📚 Bibliography & copyright

[`references/bibliography.md`](references/bibliography.md) lists **148 well-known books** on screenwriting, directing, cinematography, editing, color, sound, VFX and production — title, author(s), year.

> [!IMPORTANT]
> **No verbatim excerpts or quotes from these books appear anywhere in this repository.** Skills contain *original* summaries of principles and techniques — ideas and methods are free to use, the authors' text is not. Books are credited by title and author in each skill's `Sources` section. The same rule applies to other people's skills and scripts.

## 📄 License

[MIT](LICENSE) © DenisHumen — covers the skills, templates and scripts in this repository. All skill texts are original writing; referenced books, films, tools and trademarks belong to their respective owners.
