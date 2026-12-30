<div align="center">

<img src="docs/assets/banner-ru.png" alt="Cinema Skills — навыки Claude для кино на ИИ" width="100%" />

# Cinema Skills

**Растущая библиотека навыков (Agent Skills) для Claude, чтобы снимать кино с помощью ИИ: от сценария — к срежиссированным сценам — к мини-сериалу с цветокоррекцией и озвучкой, и всё в едином стиле.**

Сценарий · Режиссура · Операторская работа · Монтаж · Цветокоррекция · Звук и озвучка · ИИ-генерация · Титры и VFX · Производство сериалов

[![License: MIT](https://img.shields.io/badge/license-MIT-ff7a24?style=for-the-badge)](LICENSE)
[![Claude Agent Skills](https://img.shields.io/badge/Claude-Agent%20Skills-d97757?style=for-the-badge&logo=anthropic&logoColor=white)](https://code.claude.com/docs/en/skills)
[![Agent Skills standard](https://img.shields.io/badge/standard-agentskills.io-14a79a?style=for-the-badge)](https://agentskills.io)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin%20marketplace-e8524a?style=for-the-badge)](#-установка)
[![Disciplines](https://img.shields.io/badge/disciplines-10-ffb060?style=for-the-badge)](skills/)
[![Validate](https://img.shields.io/github/actions/workflow/status/DenisHumen/cinema-skills/validate.yml?branch=main&style=for-the-badge&label=validate)](https://github.com/DenisHumen/cinema-skills/actions/workflows/validate.yml)

[English](README.md) · **Русский**

[**🚀 Установка**](#-установка) &nbsp;·&nbsp; [Конвейер](#-конвейер) &nbsp;·&nbsp; [Структура](#-структура-репозитория) &nbsp;·&nbsp; [Дорожная карта](#-дорожная-карта) &nbsp;·&nbsp; [Похожие проекты](#-похожие-открытые-навыки) &nbsp;·&nbsp; [Библиография](references/bibliography.md)

</div>

---

Видеомодели уже умеют рисовать красивый пятисекундный клип. Но фильм — это другое: история, которая держит; сцены, которые *поставлены*; кадры, которые склеиваются; один «лук» от первого кадра до последнего; голос, который остаётся тем же голосом; седьмая серия, которая ощущается как продолжение первой. **Cinema Skills учит Claude ремёслам, из которых это складывается** — по навыку на каждую задачу, как работа делится в съёмочной группе, — а связывают их стиль-библия и навык-конвейер, который запускает всё по порядку.

> [!NOTE]
> **Статус: сначала структура.** Готовы структура репозитория, шаблоны, маркетплейс плагина для Claude Code, проверка в CI и библиография; сами навыки добавляются постепенно, по направлениям. Поставьте звезду или включите Watch, чтобы следить, — в каждой папке направления есть чек-лист запланированных навыков.

## 🎬 Конвейер

```mermaid
flowchart LR
  A[Бриф] --> B[Сценарий] --> C[Стиль-библия] --> D[Список кадров] --> E["Исходники<br/>камера · ИИ · стоки"] --> F[Монтаж] --> G[Цветокор] --> H[Звук и озвучка] --> I[Экспорт]
  C -. единый стиль на каждом шаге .-> G
```

| Этап | Что происходит | Главный документ |
|---|---|---|
| **Бриф** | идея, аудитория, формат, тон, референсы, бюджет | `brief.md` |
| **Сценарий** | идея → структура → сцены → диалоги, в текстовом формате Fountain | `script/ep01.fountain` |
| **Стиль-библия** | палитра, заметки по грейду и LUT, оптика, правила кадрирования, звуковая палитра, голос, «замки» персонажей | `style-bible.md` |
| **Список кадров** | разбор сцен, покрытие, крупности, движения камеры, длительности — со стабильными ID | `shots/ep01_shots.csv` |
| **Исходники** | съёмка, ИИ-ключевые кадры → клипы image-to-video, стоки — всё по стиль-библии | `sources/`, `prompts/`, `refs/` |
| **Монтаж** | сборка, ритм, субтитры, экспорт таймлайна для Resolve / Premiere | `edit/` |
| **Цветокоррекция** | управление цветом, согласование кадров, LUT проекта, плёночная фактура, контроль | `grade/` |
| **Звук и озвучка** | закадровый голос (TTS), монтаж речи, саунд-дизайн, музыка, сведение и громкость | `audio/` |
| **Экспорт** | мастер и версии под площадки (16:9 / 9:16), субтитры, обложки | `exports/` |

Для сериалов весь конвейер оборачивает **библия сериала** (арки, формат серии, журнал континуити).

## 📂 Структура репозитория

```text
cinema-skills/
├── .claude-plugin/
│   ├── marketplace.json      # делает репозиторий маркетплейсом плагинов Claude Code
│   └── plugin.json           # плагин «cinema»: регистрирует все папки направлений
├── skills/                   # папка на направление → папка на навык → SKILL.md
│   ├── 00-pipeline/          # оркестратор: бриф → … → экспорт
│   ├── screenwriting/        # сценарий
│   ├── directing/            # режиссура
│   ├── cinematography/       # операторская работа
│   ├── editing/              # монтаж
│   ├── color-grading/        # цветокоррекция
│   ├── sound-and-voice/      # звук и озвучка
│   ├── ai-generation/        # ИИ-генерация изображений и видео
│   ├── titles-and-vfx/       # титры и спецэффекты
│   └── series-production/    # производство сериалов
├── templates/
│   ├── skill-template/       # каркас SKILL.md + references/ + scripts/
│   ├── style-bible.md        # стиль-библия
│   ├── screenplay.fountain   # сценарий в формате Fountain
│   ├── shot-list.csv / shot-list.md
│   └── series-bible.md       # библия сериала
├── references/
│   └── bibliography.md       # 148 книг по направлениям (только названия, без цитат)
├── scripts/
│   ├── install.sh / install.ps1   # копирование навыков в ~/.claude/skills или в проект
│   └── validate_skills.py         # проверка frontmatter и имён (запускается и в CI)
├── docs/assets/              # баннеры (+ исходник HTML)
├── CONTRIBUTING.md
└── LICENSE
```

## 🎞️ Направления

| # | Папка | Что покрывает | Префикс навыков |
|---|---|---|---|
| 00 | [`00-pipeline`](skills/00-pipeline/) | бриф, создание проекта, стиль-библия, контрольные точки, экспорт | `pipeline-` |
| 01 | [`screenwriting`](skills/screenwriting/) | идея, структура, персонажи, сцены, диалоги, Fountain | `script-` |
| 02 | [`directing`](skills/directing/) | разбор сцен, список кадров, мизансцена, раскадровка, актёрская игра | `direct-` |
| 03 | [`cinematography`](skills/cinematography/) | кадрирование, оптика, движение камеры, свет, визуальный стиль | `camera-` |
| 04 | [`editing`](skills/editing/) | сборка, ритм, рецепты ffmpeg, субтитры, OTIO/EDL/FCPXML | `edit-` |
| 05 | [`color-grading`](skills/color-grading/) | управление цветом, коррекция, LUT, согласование кадров, эмуляция плёнки, контроль | `grade-` |
| 06 | [`sound-and-voice`](skills/sound-and-voice/) | подбор голоса, TTS-озвучка, дубляж, саунд-дизайн, музыка, сведение | `voice-` / `sound-` |
| 07 | [`ai-generation`](skills/ai-generation/) | копия и ремейк видео, фиксация стиля, постоянные персонажи, ключевые кадры, image-to-video, контроль «дрейфа» | `gen-` |
| 08 | [`titles-and-vfx`](skills/titles-and-vfx/) | титры, плашки, финальные титры, композитинг, чистка, переходы | `titles-` / `vfx-` |
| 09 | [`series-production`](skills/series-production/) | библия сериала, арки сезона, серии, континуити, трекинг производства | `series-` |

## 🚀 Установка

Чтобы протестировать готовые навыки по сценарию, режиссуре и операторской работе без локальной установки Claude Code, можно [запустить Cinema Skills в браузере](https://socialistic.ai/ru/skill/cinema-skills-72460c?utm_source=github&utm_medium=readme&utm_campaign=20261213-film-tv-writer-skills&utm_content=hyperlink) — достаточно описать идею или вставить сцену в формате Fountain.

### Вариант 1 — маркетплейс плагинов (рекомендуется)

Внутри Claude Code:

```text
/plugin marketplace add DenisHumen/cinema-skills
/plugin install cinema@cinema-skills
```

Навыки появятся как `/cinema:<имя-навыка>` (например, `/cinema:grade-look-builder`), а ещё Claude сам подхватывает их, когда запрос совпадает с описанием навыка. У плагина нет закреплённой версии, поэтому он следует за коммитами репозитория: новые навыки подтягиваются командой `/plugin marketplace update cinema-skills` или автоматически, если включить auto-update для маркетплейса в `/plugin` → **Marketplaces**.

### Вариант 2 — личные навыки (все проекты на компьютере)

```bash
git clone https://github.com/DenisHumen/cinema-skills.git
cd cinema-skills
./scripts/install.sh                 # macOS / Linux / Git Bash  → ~/.claude/skills/
.\scripts\install.ps1                # Windows PowerShell        → %USERPROFILE%\.claude\skills\
./scripts/install.sh color-grading   # только выбранные направления
```

### Вариант 3 — только для одного проекта

```bash
./scripts/install.sh --project /path/to/my-film          # → /path/to/my-film/.claude/skills/
.\scripts\install.ps1 -Project C:\films\my-film
cp -r skills/color-grading/grade-look-builder /path/to/my-film/.claude/skills/   # один навык вручную
```

Проверить, что загружено: команда `/skills` в Claude Code. Все навыки следуют открытому формату [Agent Skills](https://agentskills.io), поэтому отдельную папку навыка можно использовать и в других агентах, которые читают `SKILL.md`.

## 📝 Как написать навык

1. Выберите папку направления и имя с его префиксом, например `skills/color-grading/grade-look-builder/`.
2. Скопируйте туда [`templates/skill-template/`](templates/skill-template/); заполните `name:` (= имя папки) и `description:` со словами-триггерами.
3. Заполните разделы *Когда использовать → Входные данные → Шаги → Результат → Чек-лист качества*; держите `SKILL.md` короче ~500 строк, подробности выносите в `references/`, переиспользуемый код — в `scripts/`.
4. Пишите своими словами — **никаких отрывков из книг и чужих навыков** (см. ниже).
5. Отметьте навык в `README.md` направления, запустите `python scripts/validate_skills.py`, откройте PR.

Все правила: [CONTRIBUTING.md](CONTRIBUTING.md) (на английском).

## 🧭 Дорожная карта

- [x] Структура репозитория, маркетплейс плагина, шаблоны, проверка в CI, библиография
- [ ] `00-pipeline` — оркестратор, бриф, создание проекта, стиль-библия, контрольные точки, экспорт
- [ ] `screenwriting` — идея → структура → сцены → диалоги → «доктор сценария»
- [ ] `directing` — разбор сцен, список кадров, мизансцена, раскадровка, работа с исполнителями
- [ ] `cinematography` — кадрирование, оптика и движение, свет, визуальный стиль
- [ ] `editing` — сборка, ритм, рецепты ffmpeg, субтитры, обмен таймлайнами
- [ ] `color-grading` — управление цветом, коррекция, создание лука/LUT, согласование кадров, эмуляция плёнки, контроль
- [ ] `sound-and-voice` — подбор голоса, TTS-озвучка, монтаж речи, саунд-дизайн, музыка, сведение
- [ ] `ai-generation` — фиксация стиля, листы персонажей, ключевые кадры, image-to-video, проверка континуити
- [ ] `titles-and-vfx` — титры, программная моушн-графика, композитинг, чистка
- [ ] `series-production` — библия сериала, арка сезона, поэпизодник, континуити, трекер
- [ ] Пример: короткий метр и мини-сериал из 3 серий, сделанные этими навыками от начала до конца
- [ ] Эвалы для ключевых навыков (`claude plugin eval`)

## 🔗 Похожие открытые навыки

Изучены в сентябре 2026 года перед созданием репозитория. Ни один из них не покрывает весь путь *сценарий → поставленный, отгрейженный, озвученный сериал в едином стиле* на русском и английском — поэтому и появилась эта библиотека. Но их полезно знать, и их можно ставить рядом. Лицензии указаны так, как их объявляет каждый репозиторий; ничего из них сюда не скопировано.

| Проект | Лицензия | Что это | Вердикт |
|---|---|---|---|
| [smixs/visual-skills](https://github.com/smixs/visual-skills) | CC BY 4.0 | Два навыка (видео, изображения): правила кинодраматургии + точный синтаксис промптов для Seedance, Kling, Veo, Nano Banana, GPT Image | Ближе всего по духу к нашим `directing` + `ai-generation`; лучший референс по промптам под конкретные модели |
| [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) | MIT | 11 навыков для ИИ-микродрам: сценарий → визуальная библия → раскадровка → промпты → монтаж → ревью, с «замками континуити» | Самый полный сквозной конвейер; в основном на китайском — образец для `series-production` |
| [eternityspring/shuohao-skills](https://github.com/eternityspring/shuohao-skills) | Apache-2.0 | Препродакшн ИИ-дорам: библии персонажей, планы адаптации, арт-библии, сценарии, раскадровки | Сильный препродакшн; только китайский |
| [jtydhr88/screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) | MIT | 26 навыков по сценарному мастерству, ТВ-сценариям и драматургии, ставится как плагин; тексты на китайском, отвечает на любом языке | Самый глубокий набор по сценарию; дополняет наш `screenwriting` |
| [browser-use/video-use](https://github.com/browser-use/video-use) | MIT | Папка с исходниками → `final.mp4`: вырезает слова-паразиты, авто-грейд, субтитры, оверлеи, самопроверка (ffmpeg; ElevenLabs для транскрипции) | Лучший выбор для монтажа реальной съёмки; дополняет наш `editing` |
| [isaacrowntree/color-grade-ai](https://github.com/isaacrowntree/color-grade-ai) | MIT | Анализ кадра → корректирующий `.cube` LUT для DaVinci Resolve / Premiere, различает log и Rec.709 | Полезный кирпичик рядом с нашим `color-grading` |
| [elevenlabs/skills](https://github.com/elevenlabs/skills) | MIT | Официальные навыки: TTS, звуковые эффекты, музыка, дубляж, смена голоса, распознавание речи | Готовый слой озвучки и SFX (платный API) |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | нет файла лицензии | Официальные навыки Remotion для программного видео | Подходит для `titles-and-vfx`; для коммерции смотрите лицензию самого Remotion |
| [aicontentskills/ai-video-storyboard-skill](https://github.com/aicontentskills/ai-video-storyboard-skill) | нет лицензии | Бриф → раскадровка на 6–18 кадров с общей визуальной темой и чек-листом постпродакшна | Та же идея, что наши стиль-библия + список кадров; только для чтения |
| [FreeTWAI-AI/ai-short-drama](https://github.com/FreeTWAI-AI/ai-short-drama) | MIT | Арки сезона и серий, континуити, таймлайны кадров с учётом моделей, возобновляемый процесс | Перспективно для `series-production`, но очень молодой проект |

Референс по формату: [anthropics/skills](https://github.com/anthropics/skills) (официальные примеры и `skill-creator`) и [спецификация Agent Skills](https://agentskills.io/specification).

## 📚 Библиография и авторские права

В [`references/bibliography.md`](references/bibliography.md) — **148 известных книг** по сценарию, режиссуре, операторскому делу, монтажу, цвету, звуку, VFX и продюсированию: название, автор(ы), год.

> [!IMPORTANT]
> **В репозитории нет дословных отрывков и цитат из этих книг.** Навыки содержат *собственные* пересказы принципов и приёмов — идеи и методы свободны для использования, авторский текст — нет. Книги указываются названием и автором в разделе `Sources` каждого навыка. То же правило действует для чужих навыков и скриптов.

## 📄 Лицензия

[MIT](LICENSE) © DenisHumen — распространяется на навыки, шаблоны и скрипты этого репозитория. Все тексты навыков написаны самостоятельно; упомянутые книги, фильмы, инструменты и товарные знаки принадлежат их владельцам.
