# Q-Editor-Muse-Skills

A curated pack of agent skills for **video editing with Muse** — from research and
reference breakdown to scripted Remotion builds, review, and render. The entry point
is `skills/video-production/`, a single canonical guide that routes to the rest.

No video files, no project files, no credentials. Skills only.

## Install

```bash
git clone https://github.com/riiwa/Q-Editor-Muse-Skills.git
cp -r Q-Editor-Muse-Skills/skills/* <your-agent-skills-dir>/
```

Each folder under `skills/` is one skill (a `SKILL.md` entry point plus its
`references/` and `scripts/`). Your agent discovers them from the skills directory
and loads one when the task matches its description. Skills written for Claude Code
reference `~/.claude/skills/` — use your agent's own skills path instead.

## The workflow (10 lines)

1. **Research** — verify every fact live before scripting; never invent a number.
2. **Reference** — `watch` a reference video, `rea-video` breaks it down shot by shot (learn the structure, never reuse its footage).
3. **Plan** — `shot-director` shot list; one main camera move per shot; script + scene list approved before assets.
4. **Voiceover first** — record narration, measure real durations, scene lengths follow the audio.
5. **Design** — name one visual direction first; type pairing follows the video's genre; keep must-see content inside the platform safe areas.
6. **Build** — Remotion in code (or `video-editor-remotion`'s 9-phase pipeline for batch/auto renders; `autoclip` for the rough cut from a long video).
7. **Captions** — word timestamps from transcription, kinetic word-by-word, middle band, never covering the subject.
8. **Music/SFX** — `cc0-music`: real CC0 tracks only, licence verified on the source page; music under speech ~0.1.
9. **Review** — render stills first, score /10, revise until **≥ 8/10 (max 3 revisions)**; check frames for occlusion and safe-area violations.
10. **Render** — InstaBox → Kaggle → Colab → local; frame-check the finished MP4; final mix **−14 LUFS, true peak ≤ −1 dBTP**.

Full rules, numbers, and routes live in `skills/video-production/SKILL.md`.

## Skills in this pack

| Skill | What it does |
|---|---|
| `video-production` | Canonical guide: the whole workflow, standing rules, safe areas, render routes, audio targets |
| `video-editor-remotion` | 9-phase automated Remotion pipeline: raw clips → planned edit → final MP4, human gate on the proxy |
| `autoclip` | Long video / link → finished vertical cuts, cover, publish copy, ZIP package |
| `watch` | Watch a video (URL or local path): frames + transcript with timestamps |
| `rea-video` | Reverse-engineer any video shot by shot; remake plan |
| `shot-director` | Plan/write/review shots like a film director: 22 camera moves, shot lists |
| `cc0-music` | Source real CC0 music & SFX, licence verified on the source page |
| `rescue-tokens` | Emergency token saving: 9 waste patterns, act when context ≥ 40% or rate-limited |
| `token-optimization` | Systematic token optimization: cache, context forking, model selection, input filtering |

## Notes & adaptations

- `video-editor-remotion` defaults to `mlx-whisper` (Apple Silicon only). The copy here
  carries a note to transcribe with **Groq Whisper `whisper-large-v3`** instead
  (word timestamps, free tier) and to plan with `--planner=agent` when no
  `ANTHROPIC_API_KEY` is set. Its `scripts/transcribe.py` (mlx-whisper) is skipped.
- `rescue-tokens` and `token-optimization` were written for Claude Code
  (`/context`, `settings.json`, model switching); where a step has no equivalent in
  your agent, apply the underlying idea instead.
- The big upstream skill trees this guide points to (official Remotion skills,
  Kinetograph, Three.js skills, FFmpeg/MoviePy skills) are **not** copied here —
  install them from their sources:
  - Remotion skills: `npx skills add remotion-dev/skills` — https://github.com/remotion-dev/skills
  - Remotion itself: https://github.com/remotion-dev/remotion
  - Three.js skills: https://github.com/CloudAI-X/threejs-skills

## Attribution & sources

Every skill in this pack keeps its original author, licence, and source. See
`NOTICE.md` for the licence list. This pack does not claim a single licence —
each skill keeps its original one.

| Skill | Author / source | Licence | Link |
|---|---|---|---|
| `video-production` | Q — original work, compiled in this workspace | — (see NOTICE.md) | — |
| `cc0-music` | Q — original work, compiled in this workspace | — (see NOTICE.md) | — |
| `rescue-tokens` | valorisa / Claude-Skills | MIT | https://github.com/valorisa/Claude-Skills |
| `token-optimization` | valorisa / Claude-Skills | MIT | https://github.com/valorisa/Claude-Skills |
| `video-editor-remotion` | gouveaero / claude-skills (also listed on SkillMD) | MIT | https://github.com/gouveaero/claude-skills · https://skillmd.com/skills/gouveaero/video-editor-remotion |
| `autoclip` | Source unknown — verify before use (no source header in the installed copy) | Unknown | — |
| `watch` | bradautomates / claude-video | MIT | https://github.com/bradautomates/claude-video |
| `rea-video` | JuneYaooo / rea-video | Apache-2.0 | https://github.com/JuneYaooo/rea-video |
| `shot-director` | AustinZ21 / cinematic-skills | MIT | https://github.com/AustinZ21/cinematic-skills |

If you are the author of `autoclip` (or spot a wrong attribution above), please
open an issue — attribution corrections are welcome.
