---
name: video-production
description: Canonical video-production guide — Remotion, infographics, motion, 3D/Three.js, Blender, FFmpeg/MoviePy, captions, VO, review loops, rendering. Use for ANY video task. This file holds only this project's own rules, defaults and numbers; mechanics live in the skills it points to.
---

# Video Production — Merged Guide

One workflow, merged from ~60 installed skills (index §10). Numbers below are canonical picks.

## 0. Standing user rules (non-negotiable — override everything below)

1. **Review loop before full render:** score stills /10; revise until **≥ 8/10**, **max 3 revisions**; after the 3rd, render the best as-is and report its score honestly.
2. **Render priority: InstaBox → Kaggle → Colab → local** (Step 9).
3. **Vertical 1080×1920, 30fps** default. Landscape 1920×1080 only when the brief says so.
4. **VO: `/opt/hatch/bin/tts`, Indonesian, voice `avocado_v2:vg_id_f37`, `--language id --speed 110`**, one file per scene (`public/vo-sceneN.mp3`). Alternatives only when it doesn't fit: Edge TTS (`id-ID-GadisNeural`, `id-ID-ArdiNeural`); ElevenLabs free tier (10,000 credits/mo, non-commercial only, never monetized).
5. **Q is built in code, never pasted as an image.** `@remotion/three` (`src/Q3D.tsx`: low-poly, black hair, cat ears, golden slit-pupil eyes, black lace top, tail). No avatar webp/screenshots as the character.
6. **No heavy AI video models** (Veo, Kling, Seedance, Wan, MiniMax, HeyGen, Pika, Runway, etc.) — video-gen unavailable in this region; do not request, retry, or work around with Gemini or any tool. Free APIs for images, VO, music/SFX, stock, transcription ARE allowed (§9).
7. **Name one visual direction first**, before building. Anti-slop: no purple/indigo gradient hero, no 3-feature-card layout, no Inter default, no generic variable names, no obvious comments, no unnecessary abstraction.
8. **Main subject never obscured.** Panels, lower thirds, captions, graphics must not cover the hero subject on screen — stage panels beside its path or clear them while it moves. Check stills at every scene for occlusion.

## 1. Route first — classify, then pick the runtime

| Job | Runtime |
|---|---|
| Explainer / infographic / launch / short with design, charts, 3D character | **Remotion** — full control, `@remotion/three`, transitions, captions |
| Fast 2D motion graphic, no 3D, no browser wanted | **Kinetograph** — no browser, `strip`/`lint`/`doctor` loop; NOT usable with `@remotion/three` |
| Short scripted text-on-footage, batch edits, no Node | **MoviePy** (`moviepy>=2`) |
| Trim / join / convert / resize / compress / speed / probe | **FFmpeg** — always probe first; §6 |
| Platform exports, thumbnails, loudness fixes | **FFmpeg** — one master → many derivatives, never re-render per platform |
| Unnarrated short motion graphic (<10–30s, no VO arc) | **HyperFrames** (OpenMontage `motion-graphics` dispatch) |
| Manim-style math animation | **Manim** — plan with `manim-composer` first (planning only) |
| 3D stills / shots / transparent sequences | **Blender** (scripts in `3d/*.py`), Eevee previews, Cycles only if the look needs it |
| Understand a video (link/file) | **watch** — yt-dlp + ffmpeg frames + transcript; local engine, Gemini optional, no key |
| Reverse-engineer a reference video shot by shot | **rea-video** — labels each shot filmed/AI/3D/code, writes `VIDEO.md` + remake plan; learn only |
| Plan, write, review shots like a director | **shot-director** — 22 camera moves, shot-list format; use at Step 2 and Step 8 |
| Test a web deliverable (Space / artifact / lyric-UI preview) | **webapp-testing** — Playwright 1.66.0 in `~/workspace/.playwright-venv/`; launch with `executable_path="/opt/hatch/bin/hatch-chromium-sandbox"` (chromium download policy-blocked) |

Pick ONE render engine per project and state it (Remotion+Chromium, Kinetograph, or Mortiflix studio queue — never mix). Never add Chrome/Puppeteer/Playwright as a stopgap.

## 2. Canonical workflow (every video)

### Step 1 — Research and facts (before any code)
- Verify every number live before scripting; record number, source, date in `video/facts.md` or the project README. **Never invent a number** — unverifiable: use the last verified figure and say so, or cut it.
- Launch videos: collect README, manifest, changelog, examples first. On-screen code is copied, never written; mocks labelled in `facts.md`.
- Reference videos: `watch` for what's in it (frames + transcript), `rea-video` for a shot-by-shot breakdown into `VIDEO.md` next to `facts.md`. Learning structure/technique only — never reuse footage, music, characters, likeness.

### Step 2 — Plan and script
- Four artifacts before touching a tool: **brief** (~5 lines: goal/audience/platform/length/tone) → **script** → **scene list** (narration / visual / on-screen text / seconds) → **asset checklist** (every file, supplier, status, licence flags — especially music). Free sources: §9.
- Script ~140–150 wpm; estimate `words/2.3 + 0.5s` per scene, but **measure the real VO audio**. Explainer: Problem ~20% → Solution ~15% → How ~45% (1–3 steps) → Payoff/CTA ~20%. One analogy throughout. Hook in first 2–3s; no logo sting; end with one clear action.
- Shorts: Hook 0–3s → Body (2–4 fast scenes) → CTA last 3–5s. One idea, 20–60s, visual change every 2–4s. Launch (15–30s): hook 0–2.5s → before/after or first run 2.5–8s → features 8–16s (~2.5s each) → end card 16–20s (hold ≥1.5s).
- Scene duration = narration + 0.5s lead-in + 0.5s tail. Static frames >8s read as stalled. Something must move in the first 15 frames; never >90 frames without a new visual element.
- **Shot planning (`shot-director`):** six-layer shot list (subject/action, size · angle · lens, move, start → end frame, holds, sound/cut cue). One main camera move per shot, two at most joined by a trigger. Run its failure checklist in Step 8.
- **Get plan + script approval before generating assets.**

### Step 3 — Voice-over (audio drives timing)
- Write script one line/paragraph per scene. Generate VO **first** — timing follows audio, never the reverse.
- `/opt/hatch/bin/tts`, voice `avocado_v2:vg_id_f37`, `--language id --speed 110`. One file per scene: `public/vo-scene1.mp3`, … Alternatives (only when default doesn't fit): Edge TTS (unofficial Microsoft service, no SLA, commercial licence unclear — prefer default for published work); ElevenLabs free tier (10,000 credits/mo shared across TTS/STT/SFX/music, no rollover, non-commercial only).
- Measure each file (`ffprobe` or `getAudioDuration`). Scene frames = `Math.ceil(seconds * fps)`; composition length follows the audio.
- VO pace 140–160 wpm; >180 wpm sounds rushed — regenerate or trim. Never time-stretch speech >~10% (rewrite instead).
- Script prep: numbers/units/acronyms as spoken; commas for breathing, periods for stops; no parentheses; pronunciation list for hard names; test a short sample first.
- Place with `<Audio src={staticFile("vo-sceneN.mp3")} volume={1} />` from `@remotion/media`, inside that scene.

### Step 4 — Design (static frame first)
- **Name one visual direction first.** Every later choice serves it. **Design the static frame first** — animation only controls *when* placed elements appear. One focal element per frame; subject ~80% width / 60–70% height; exactly one hero per frame.
- **One theme object** at project top (`src/theme.ts`: colors, easings, spring presets, fonts, surfaces). Never an inline hex color or easing in a component.
- **Motion language, defined once per piece:** one easing family, one base unit (0.4s: enters 0.4s, big moves 0.8s, micro 0.2s), one transition family, one stagger rhythm, one intensity. Presets: Playful 150–300ms `ease-out-back` 10–20% overshoot; Premium 350–600ms `(0.4,0,0.2,1)` 0%; Corporate 200–400ms `(0.2,0,0,1)` 0–3%; Energetic 100–250ms `ease-out-expo` 15–30%.
- **Five-layer stack, every scene** (bottom → top): background mesh → assets → graphics/type → color grade → grain + vignette. Never a flat solid background.
- Layout: one focal point, align to grid, text left-aligned unless a single centred line, contrast ≥ 4.5:1, never text on a busy area without a plate/shadow, nothing touches the edge except full-bleed shapes. **Safe area: §4A.** All text, faces, logos, captions, key elements inside the safe box for every target platform; backgrounds/decor may bleed.
- Bigger pieces: write `design/LOOK.md` first — palette (1 bg + 1–2 neutrals + 1 accent), ≤2 type families (headlines ≥5% of frame height), grid + title-safe 5% / action-safe 3.5%, shape language/texture; 3–5 style frames (opening, densest, transition, end card), real shots with real words at full resolution.
- **Type pairing follows content (set 2026-12-15, user-approved).** Display font changes by genre; body/caption font stays Plus Jakarta Sans (Manrope for the classic pairing). Captions are ALWAYS the body font, Bold, 64–72px, never a serif. Default fallback: Fraunces + Plus Jakarta Sans. Font files: `~/workspace/your_files/font-test/fonts/`; load via `@fontsource/<family>/<weight>.css` in `Root.tsx` so renders work offline.

| Content | Display (titles/hooks) | Body / captions |
|---|---|---|
| Explainer / general / "Tahukah Kamu?" | Fraunces Bold | Plus Jakarta Sans |
| Kuis / fun / TikTok hook | Bricolage Grotesque 800 | Plus Jakarta Sans Bold |
| Islami / profesional / premium | Playfair Display Bold | Manrope |
| Editorial / caption-heavy | DM Serif Display | Plus Jakarta Sans |
| Lyric video (UI style) | Plus Jakarta Sans 800 | Plus Jakarta Sans |

### Step 4A — Safe areas (look this up BEFORE creating, every video)

Ad-template specs (TikTok In-Feed template Apr 2025; Meta Ads Guide 14%/35%/6%; Google vertical-video ads) — no platform publishes an organic safe zone, so design to the ads numbers. UIs shift with app updates; re-check before a big project.

**Vertical 1080×1920 (9:16) — margins to keep clear of text/faces/logos/captions:**

| Platform | Top | Bottom | Left | Right |
|---|---|---|---|---|
| TikTok (ads) | 240 | 660 | 120 | 120; 300 from y 840 down (button column) |
| TikTok (organic, short caption) | 240 | ~320–430 | 120 | 120; 300 from y 840 down |
| Instagram Reels (Meta ads spec) | 269 (14%) | 672 (35%) | 65 (6%) | 65; button rail ~227 wide from y ~1150 down |
| Instagram Reels (organic, short caption) | ~220–250 | ~280–350 | 60 | ~140–160 |
| Facebook Reels | 269 (14%) | 672 (35%) | 65 (6%) | 65; same button rail as IG |
| YouTube Shorts (Google ads spec) | 288 | 672 | 48 | 192 |
| YouTube Shorts (organic, collapsed desc.) | ~120–150 | ~280–400 (400 if description expanded) | ~48–60 | ~96–120 |

**Universal safe box — design to this when a video goes to more than one platform:** x 120–780, y 288–1248 (660×960 px at 1080×1920), i.e. top 288, bottom 672, left 120, right 300. NOT centred — centre ~90 px left of frame centre, because every platform puts its action rail on the right. Faces/subjects: centre or centre-left, never bottom-right. Hook text: upper-middle band, roughly y 300–700. Captions: middle band, roughly y 770–1248 (40–65% of height), each line ending before x ~780–890 — never at the bottom where the caption/title block sits. End-card CTA: above y 1248.
- **Long captions shrink the zone:** a 3–4 line caption eats ~100 px more at the bottom; an expanded Shorts description grows the bottom block from ~300 to ~400 px. Check the bottom margin against the longest caption, not the shortest. Burned-in captions go mid-frame, never at the bottom.
- **Instagram feed 4:5 crop:** keep must-see content in roughly y 285–1248.
- **Horizontal 1920×1080 (16:9):** SMPTE ST 2046-1 — title safe 90% (1728×972; 96 px sides, 54 px top/bottom), action safe 93% (1786×1004; 67 px sides, 38 px top/bottom).
- **Overlay:** `~/workspace/your_files/safe-zone-overlay-1080x1920.png` — red = covered zones, green outline = universal safe box. Lay it over stills in Step 8; a still fails if any must-see element crosses into red.

### Step 5 — Build (Remotion, the default path)
- **Stack:** Remotion 4.0.549 + React + TypeScript. `npx create-video@latest` / `npx remotion init <project>`; composition `{id, component, fps, width, height, durationInFrames, defaultProps}`. Scaffold: `src/Root.tsx`, `src/index.ts`, `remotion.config.ts`, `public/` for assets, `out/` for renders.
- **Animate only with `useCurrentFrame()` + inline `interpolate()`** (with easing; `extrapolateLeft/Right: "clamp"`; for `scale`, `output: "perceptual-scale"`). Never CSS `transition`/`animation`, Tailwind `transition-*`/`animate-*`, `setTimeout`/`requestAnimationFrame`/`Math.random()`/`Date.now()` — use `random("seed")`. `fps` from `useVideoConfig()`. Inline everything Studio needs (styles, interpolate calls, metadata/`defaultProps`, effect arrays, SVG paths); no constants, spreading, `useMemo`, or extracted variables in style. `scale`/`translate`/`rotate` CSS props, never `transform` strings.
- **Scenes** = functions taking `frame`, composed with `<Sequence from={0} durationInFrames={300}>` and `<AbsoluteFill>`; `<Img>`, `<Video>`, `<Audio>`, `<OffthreadVideo>` (default) / `<Video>` (sequential edits). `<TransitionSeries>` for transitions (`@remotion/transitions`), `<ThreeCanvas>` for 3D (`@remotion/three`).
- **Free AI stills:** Pollinations only (no key/signup/card) — endpoint in §9A. Anonymous ~1 req/15s, may watermark. `flux` default, `turbo` fast drafts. Prompt: subject → style → lighting → camera → palette; negative space for titles; "no text, no watermark"; one style block reused verbatim across scenes. Replicate = paid upgrade only; Hugging Face Inference has NO free credits (402) — do not use.
- **Assets (`public/`):** local image → `<Img src={staticFile("assets/…")} />`; remote image → `<Img src="https://…" />`; video → `<OffthreadVideo src={staticFile("video.mp4")} muted volume={1} />`; audio → `<Audio src={staticFile("vo.mp3")} />`. `staticFile()` only for local files; remote URLs direct. Copy assets into `public/`, never reference `~/` or absolute paths.
- **Motion numbers (mechanics: `remotion-motion-graphics` skill):** `spring()` `damping: 200` = smooth, no bounce (calm default); damping 10–20 = overshoot, playful only, <~10%. Enter ease-out, exit ease-in, on-screen move ease-in-out, loops/progress linear only. **Never plain linear interpolation for element motion** — every `interpolate()` gets an easing curve; entrances prefer `spring()`. Stagger: infographic cascades 6–10f @30fps; general entrances 3–6f; dense lists 40–80ms; dense grids 20–40ms. Cap a group reveal at ~600–800ms; >~15f drags. Nothing enters simultaneously. Entrances/exits animate 2–3 properties together (opacity + translateY + scale); a lone fade is forbidden. Exits faster than entrances (~10f vs ~20f). @30fps: micro 4–8f, enter/exit 10–18f, scene transition 12–20f, large move 20–30f. >1s feels sluggish unless deliberate. Idle elements (>2s) breathe with sin-wave micro-motion. Rhythm: HIT → hold (15–20 still frames) → build → HIT. Overlap actions.
- **Transitions:** `<TransitionSeries>` (`@remotion/transitions`), one `<TransitionSeries.Sequence>` per scene with a `name`. Types: `fade`, `slide`, `wipe`, `flip`, `clockWipe`; light leak is a `<TransitionSeries.Overlay>`. `springTiming` `damping: 200` for most; `linearTiming` for mechanical wipes/slides/clock wipes (fine inside a transition — it eases internally). Duration 15–25f (0.5–0.8s @30fps); Shorts 8–15f. Max 2–3 types per video; never mid-spoken-word. **Transitions shrink the total** (they overlap scenes) — recompute with `getDurationInFrames()`. Each needs a cause (wipe = time shift, push = next step, cross-fade = gentle change); otherwise straight cut. Every cut needs a carrier: an element already on screen + a one-sentence why + the narration word/beat it lands on. Never a blank screen — no flat-colour cover/dip-to-black/flash made of nothing.
- **3D character (Q):** build in code with `@remotion/three` (`<ThreeCanvas>`), everything driven from `useCurrentFrame()` (idle bob, ear twitch, tail wag, blink, wave, head tilt, mouth synced to speaking windows, camera parallax). Fallback: Blender → glTF/GLB → `@remotion/three` (§5). **Kinetograph does NOT support `@remotion/three`** — use Remotion whenever real 3D is in the scene.

### Step 6 — Infographics
- **Static frame first; reveal order = hierarchy:** title → icon → number → label → connector. One insight, 3–5 data points per frame. One number animates at a time. (Full patterns: `animated-infographic` + `chart-animation` skills.)
- **Counters:** `interpolate` + `Easing.out(Easing.cubic)` — never linear-interpolate a headline number. Round before formatting; `Intl.NumberFormat`; `font-variant-numeric: tabular-nums`. Odometer digit-roll: 0–9 strip per digit, decelerate with half-row overshoot, snap back and lock; lock pulse (scale 1 → 1.035 → 1). Show a decoy digit (target+5 mod 10) before the roll so the final number never sits on screen before it is spoken. Abbreviate large numbers (13,5 rb / 66 jt+).
- **Hero stat cards:** card + underline that draws after the count lands; 6f cascade entry; sin-wave breathing after entry.
- **Rank chart:** rows enter in reverse order, proportional fill bars, gold border on #1; bars fill on their spoken numbers; rank badges pop with overshoot spring (`damping: 10, stiffness: 180, mass: 0.5`); enter spring `damping: 14, mass: 0.6`.
- **Compare bars:** one hero bar (gold, full width) vs comparison (grey, proportional); value labels animate with their value.
- **Charts (D3 for scales/shapes only):** `scaleLinear`/`scaleBand` for layout; every value a pure function of `useCurrentFrame()`; no D3 `.transition()`, no Chart.js animation. Bar-chart race: interpolate values between sparse rows, rank per frame, glide y-position, stable React keys. Dataset is a prop, never hardcoded.
- **Pacing:** intro hold 1–1.5s; per data row 0.3–0.6s (race) or 1.2–2.0s per item (icon pop → counter → label); highlighted moment +0.5–1s; final hold 2–3s. Connectors draw via `strokeDasharray`/`strokeDashoffset` over 18 frames.
- **Labels:** always-visible value label per bar/point, time indicator, units once; callouts only at inflections.

### Step 7 — Captions
- **Numbers:** ≤2 lines, ≤42 chars/line on horizontal; vertical short-form: 2–4 words at a time, large (64–72px bold @1080 wide; S 40 / M 56 / L 72 — cap at 72px). On screen ≥1.0s, gone before the next line; break at phrases; never split a name; cues don't overlap. Word-highlight style: 2–4 word groups, active word in brand accent, bold white + 3–4px black outline, middle band — never the bottom (platform UI covers the bottom ~35% on the ads spec), never under the right-hand button rail. Captions at ~40–65% frame height on vertical shorts (y ~770–1248 at 1080×1920), lines ending before x ~780–890. See §4A.
- **Caption-skip rule:** if on-screen text already says the same thing as the narration, omit captions for that scene — do not duplicate the same words in two text layers.
- **Caption defaults by deliverable:** captions ON by default for vertical/social; explainer without narration → no captions, key words only; talking-head b-roll → no full burned-in captions unless asked.
- **Mechanics (do not restate here):** caption JSON type `Caption` from `@remotion/captions`, element install via `npx remotion elements use <url> --composition <id>` (dry-run first, then `--yes`; TikTok word-highlight style is the default), SRT import/export — see `remotion-captions`, `captions-subtitles`, and `add-captions` skills. Lower-thirds: `lower-thirds` skill (§10).
- **Transcription (free API):** **Groq Whisper free tier** — `whisper-large-v3-turbo` (fast) or `whisper-large-v3` (accurate); limits in §9A. Request word timestamps (`timestamp_granularities: ["word"]`). Use when captions must follow real speech. **Local Whisper stays skipped.** Scribe (ElevenLabs) draws from shared free credits — non-commercial only. Fallback: timings from measured VO — words proportional to word length across each measured VO duration (±0.2s/word, spot-check on first viewing), or from the script timing array that drives scene cuts.

### Step 8 — Review loop (before the full render)
- **Render stills first, never the full video first.** `npx remotion still <CompId> out/check_<frame>.png --frame <f>` at start/mid/end and one per beat (≥8 stills, with the shipped props), or `npx remotion render <CompId> out/review-frames --frames=0,45,90,150,240 --image-format=png`. Kinetograph: `strip` first, then `lint` + `inspect`.
- Tile stills into a contact sheet and **look at every frame**: exact numbers/text, overflow, off-canvas, clipped safe area, missing font, wrong data binding, blank/missing assets, text readability, caption placement, Q's framing (head attached, eyes open, no clipping).
- **Score /10** against: infographic readability/correctness, composition/framing, Q character quality, caption sync/readability, timing/pacing, polish. Be honest.
- **Shot review (`shot-director`):** run its failure checklist over the stills (camera moves doing the feeling they were picked for, one main move per shot, geography/screen direction consistent, no move without a cause). A failing shot is a design fix, not a render setting.
- If below 8/10, revise and re-review. **Max 3 revisions**, then render the best version and report its final score honestly. Fix in frequency order; fix the choice, not the frame.
- Sign-off: any frame pausable with a clear subject? anything moving without reason? text readable at phone size? last 2s hold still for the CTA? same easing family, durations multiples of the base unit, one transition family, identical stagger rhythm, hold discipline, one hero per frame.
- **Preserve user changes:** never overwrite edits made outside the conversation; assume intentional or ask. Get plan approval before generating assets; ask before applying review fixes (critical/major first).

### Step 9 — Render (InstaBox first, Kaggle second, Colab third, local last)

| Route | How (short) |
|---|---|
| **InstaBox** (first) | API via `~/workspace/instabox-api.sh` (key `~/.config/instabox/api-key`, never print). Create `agent-browser` box (4 vCPU / 8 GB, Chromium + node preinstalled), copy project zip in, unzip, `npm install`, render (command below), download mp4 to `~/workspace/your_files/`, DELETE the box (0 machines, $0). Stalls/fails → Kaggle. |
| **Kaggle** (second) | Free, 4 CPU / ~30 GB RAM, 12h sessions, no CPU weekly quota. CLI `~/.kaggle-venv/bin/kaggle`; token `~/.kaggle/access_token` (mode 600, never print). Project zip as PRIVATE dataset, kernel unzips, `npm install`, render same command, download mp4 from `/kaggle/working`. Keep dataset + kernel private. No internet / Node won't install → Colab. |
| **Colab** (third, attended) | Sign in as `ashid777@gmail.com` FIRST; open the proven notebook (same account); mount Drive granting ALL permissions; upload project zip to Drive (exclude `node_modules/`, `.git`, `out/`); unzip; `npm install`; render same command; copy mp4 to Drive, download to `~/workspace/your_files/`. Keep v1 untouched when making v2. |
| **Local** (last) | Node downloader can't fetch Chromium through the VM proxy (ECONNRESET) — download with `curl` (URL from the failed download's error message), render `--gl=swangle --concurrency=1` (`--gl=angle` fails on Chrome 139+), point `TMPDIR` at the big disk (`/tmp` is a 512MB tmpfs; tabs OOM-crash around frame ~216 on this 8GB VM): `TMPDIR=/home/hatch/workspace/.render-tmp/tmp npx remotion render <CompId> out/video.mp4 --is-production=false --gl=swangle --concurrency=1` |

- **Render command:** `npx remotion render <CompId> out/video.mp4 --is-production=false --gl=swangle --concurrency=1`. Always pass the composition ID (`npx remotion compositions` to list). Props via `--props='{"title": "Hello"}'` or `--props=./props.json`. `--is-production=false` for unbilled test renders. Default codec h264, **CRF 18**. Use the bundled browser; do **not** set `--browser-executable` unless the VM's Chromium download fails.
- **Kinetograph render (2D-only):** `npx kinetograph render src/index.tsx --comp <id> --strict` (never drop `--strict` for finals); `--draft` = half size; `--range 0..90`; `--scale 2` for 4K; `--codec h264|h265|prores|vp9|gif`; `--crf 20` OR `--video-bitrate 8M`, not both. `lint` before `strip`, `strip` before `render`; `doctor <entry>` to 100% clean before long renders. CLI **not installed** — `npx kinetograph` fetches it on use; never `npm install remotion` in a Kinetograph project.
- **Render only on explicit request** — except invoking a review, which IS a render request.
- **Version hygiene:** keep all `remotion`/`@remotion/*` on one exact version (currently 4.0.549); upgrade via `npx remotion upgrade`, else manual `npm view` + align `zod`/`mediabunny`/`@huggingface/transformers` per `@remotion/studio` deps, then `npx skills update <all 14 official skills> --yes`; verify with `npx remotion versions`.

### Step 10 — Frame-check the mp4, then deliver
- Extract frames (`ffmpeg -ss … -frames:v 1 check.png`, or contact sheet `fps=1/5,scale=320:-1,tile=5x4`) and verify as in Step 8: infographics, captions, Q, no clipping, no collisions.
- Probe: duration within 1s of plan; resolution/aspect/fps match target; `yuv420p` H.264 + AAC; `-movflags +faststart`; size under platform limit. Detectors: `blackdetect=d=0.5:pix_th=0.10`, `silencedetect=noise=-40dB:d=1.5`, `freezedetect=n=-60dB:d=2`; loudness near target (§3); no unintended black/silent/frozen sections; names/numbers/URLs spelling verified.
- Fix, re-render, re-review, compare scores. Then deliver: file path, duration, resolution, fps, codecs, size, loudness, and an honest note on what is still rough.
- **Thumbnail:** extract frames (`ffmpeg -ss 12.5 -i in.mp4 -frames:v 1 -q:v 2 out/frame.jpg`; candidates every 5s; contact sheet every 10s). Pick: clear single subject, face visible + eyes open, not a transition/blur/half-fade, strong contrast, room for text on one side. YouTube 1280×720 <2MB; vertical cover 1080×1920. Text with Pillow: scrim (black alpha 140), bold ~96px @1280×720, white + `stroke_width=4` black; 3–5 words, readable at 160px wide; don't repeat the title verbatim; keep the YouTube bottom-right clear.

## 3. Audio — music, mixing, loudness
- **Targets:** final mix online **-14 LUFS integrated, true peak ≤ -1 dBTP** (loudnorm parameter `TP=-1.5` is the safer setting; delivery target is -1). Voice-only/podcast: -16 LUFS. Broadcast (EBU R128): -23 LUFS. Voice peaks ~-6 dBFS pre-normalize.
- **Music under speech:** volume ~0.1–0.12 (18–20 dB below voice). Music alone 0.5–0.8. Fade in 1s, fade out 2s (`interpolate` with clamp). Ducking: `sidechaincompress=threshold=0.04:ratio=8:attack=20:release=400`. Music length = video length + a few seconds handle, fade out before the end.
- **Loudnorm, two-pass, on the MIX only** (never on the narration stem — the voice stays untouched): pass 1 `loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -` (read measured values), pass 2 with `measured_I/measured_TP/measured_LRA/measured_thresh/offset` + `linear=true`. Never normalize an already-normalized file.
- **Mixing (ffmpeg):** `[1:a]volume=0.12,afade=...` + `amix=inputs=2:duration=first:normalize=0`. Denoise: `highpass=f=80,lowpass=f=12000,afftdn=nf=-25`; don't over-denoise. Check `max_volume` < 0 dB via `volumedetect`.
- **Music (Strudel, code-only) and SFX:** `music` skill = Strudel blueprint→score→MIDI→master pipeline; `cc0-music` skill = CC0 search → verify licence on source page → download → fit → record-proof workflow. SFX on ~1 action in 5 (the important ones). No SFX assets ≠ ship silent — synthesize a minimal kit as 16-bit WAVs from a Node script (noise-burst whoosh, pitch-drop pop, sine-thump kick/bass, detuned-sine pad) into `public/sfx/`.
- **Free music/SFX sources (§9):** Pixabay (free incl. commercial, no attribution; site download, keep original filename), Freesound (filter CC0 for commercial use), ElevenLabs free tier (shared 10,000 credits/mo, non-commercial only). Strudel + synth kit are the zero-key defaults.
- **Voice-over processing:** none. No speed change, compressor, limiter, EQ, or loudnorm on the narration stem from engine file to final mix. Record lossless (48 kHz mono).

## 4. Motion-design craft
- **Never linear interpolation** (except mechanical things and loops/progress). Every `interpolate()` gets an easing curve; entrances prefer `spring()`.
- **Easing by role:** enter ease-out, exit ease-in, on-screen move ease-in-out, loops/progress linear. Curves: enter `cubic-bezier(0.16,1,0.3,1)`; exit `(0.7,0,0.84,0)`; move `(0.65,0,0.35,1)`; playful overshoot `(0.34,1.56,0.64,1)`.
- **1/3 rules:** no element travels >~1/3 of the screen without an intermediate keyframe; ≤1/3 of elements in motion at once.
- **Anticipation 60–120ms; follow-through settles 40–80ms** after the main body. Spring default `stiffness 300, damping 30, mass 1` — for Remotion, `damping: 200` is the calm no-bounce default; damping 10–20 adds overshoot (playful only).
- **Read time:** `seconds_on_screen = max(1.5, words * 0.35 + 0.5)` (6-word title ≈ 2.6s). If VO reads the text, show it slightly before the voice. On-screen text stays ≥ `words/3 + 1` seconds after animating in.
- **Hierarchy:** one focal element; body text ≥36px @1080p, titles ≥72px; contrast ≥4.5:1; safe area per §4A.
- **"Generated" tells to avoid:** uniform fades; centred text on dark gradient + blobs; purple-blue gradient; every element springing; identical scene lengths; emoji as icons (draw glyphs with CSS/SVG in theme colors); text appearing all at once before being spoken.
- **Pacing:** low-energy open → build → peak → settled end card; land key moments on audio; holds/stillness are pacing tools. Beat-sync at 120 BPM = 500ms/beat.
- **Anti-slop:** no purple/indigo gradient hero, no 3-feature-card layout, no Inter default, no generic variable names, no obvious comments, no unnecessary abstraction, no hallucinated APIs.
- Full motion-craft detail lives in the `remotion-motion-graphics` skill and the Mortiflix `motion-design` skill — this section is only the numbers this guide pins down.

## 5. 3D — Three.js (code-built characters and scenes)
- **13-skill set (targets r186; installed 2026-12-13):** fundamentals, geometry, materials, lighting, textures, animation, loaders, shaders, asset-pipeline (glTF shrinking: Draco/meshopt/KTX2), interaction (raycasting, controls, gizmos), performance (draw calls, instancing, LOD, memory), postprocessing (composer, bloom, DOF, TSL/WebGPU), react-three-fiber (R3F 9 + drei). Pinned to r186, projects run three 0.187.0 — check migration notes when an API name differs.
- **Bootstrap decision:** `PerspectiveCamera(75, aspect, 0.1, 1000)`, `WebGLRenderer({antialias: true})`, `setPixelRatio(min(devicePixelRatio, 2))`, `outputColorSpace = SRGBColorSpace`, `ACESFilmicToneMapping`, `shadowMap.type = PCFSoftShadowMap`. Drive motion with `THREE.Clock` delta time (Remotion: `useCurrentFrame()`), never fixed per-frame increments.
- **All mechanics live in the matching threejs-* skill — read it, don't re-derive here:**
  - Setup/camera/renderer: `threejs-fundamentals`
  - Animation/mixers/morphs: `threejs-animation`
  - Geometry/instancing: `threejs-geometry`
  - Lighting ladder, shadows, IBL, three-point setups: `threejs-lighting`
  - Materials cost ladder (Basic > Lambert > Phong > Standard > Physical), PBR maps: `threejs-materials`
  - Textures, color-space rule (color/albedo = SRGB, data maps = NoColorSpace), KTX2/Basis: `threejs-textures`
  - Shaders/GLSL patterns: `threejs-shaders`
  - Loaders (GLTF/Draco/KTX2/OBJ/FBX), LoadingManager: `threejs-loaders`
  - Asset pipeline (glTF shrinking): `threejs-asset-pipeline`
  - Interaction/raycasting/controls: `threejs-interaction`
  - Perf + dispose chain (geometry → material → texture → scene.remove → renderer.dispose), LOD, pooling: `threejs-performance`
  - Postprocessing/composer/bloom/DOF: `threejs-postprocessing`
  - R3F 9 + drei: `threejs-react-three-fiber`
- **Character rigging (rig-as-data):** runtime generic; each character is a data package. Split into independently transformable parts; pivots in the same coordinate space as the artwork; layer order explicit, never SVG source order. Every moving part has a pivot; mouth shapes separate; eyes/pupils separate when gaze changes; props separate if touched/carried. Start with one view; Remotion anims frame-driven. (Detail: `character-rigging` skill, §10.)
- **Blender (when code-built 3D struggles):** scenes in scripts (`3d/*.py`), save `.blend` per script; preview `render_preview`/`render_contact_sheet` before submitting; ease every move; cameras level unless a deliberate Dutch angle; let particles settle before a cut; Eevee previews, Cycles only if the look needs it. Transparent PNG sequence for transition carriers (`-F PNG`, RGBA, film transparent). Export glTF/GLB for `@remotion/three`. (Detail: `blender-3d` skill, §10.)

## 6. Editing, export, and QA (FFmpeg / MoviePy)
- **Rules this guide pins down:** always probe first (`ffprobe -show_entries stream=... -show_entries format=duration,size`); never overwrite input; re-encode when cutting unless told otherwise; write to `out/`, raw footage read-only. One high-quality master (H.264 `libx264`, `yuv420p`, 30fps, CRF 16–18, AAC 192–256kbps @48kHz, `-movflags +faststart`), derive all platform files from it; never re-render per platform. Render codec default **CRF 18** (Step 9). Never unbounded ffmpeg `-loop 1` image inputs — always bound with `-t` plus an output `-t` hard limit. Environment check before promising anything: `ffmpeg -version | head -1`, `ffprobe -version | head -1`, `node --version` (Remotion only), `python --version` (MoviePy/scripts only). If FFmpeg is missing, give the install command and stop.
- **All recipes live in the owning skills — read them, don't restate here:**
  - Trim / join / compress / speed / fixes / reframing 16:9 → 9:16 / platform targets / QA pass criteria / canvas animation: `ffmpeg-essentials`
  - MoviePy 2.x scripted edits (`with_*`/`subclipped`/`resized` API, text overlays, audio): `moviepy-python-video`
  - Talking-head b-roll overlays, screen recordings: `talking-head-b-roll` and `screen-recording-demos` skills (§10)

## 7. OpenMontage (the system, not just its skills)
- Installed at `~/workspace/openmontage/` (verified 2026-12-10: `make setup` exit 0; zero-key demo render passed, 630/630 frames). **No API keys** (`.env` blank), **no GPU**. 13 pipelines in `pipeline_defs/`. Full rules — Rule Zero (all production through a pipeline), preflight, decision contract, motion-required rule, `render_runtime` lock, Remotion composer — live in `~/workspace/openmontage/skills/INDEX.md` and `~/workspace/openmontage/AGENT_GUIDE.md`; read those before using it.
- **When to use OpenMontage vs §2:** OpenMontage when the brief fits a pipeline end-to-end (multi-stage, checkpoints, budget). §2 for the user's usual one-off videos (explainers/shorts), where the Colab render and the 8/10 review loop are the standing rules.

## 8. Conflicts resolved

Canonical picks are already inline above (CRF 18, damping 200 calm / 10–20 playful, stagger scoped by context, caption cap 72px, measure real VO, loudnorm TP=-1.5 vs delivery -1 dBTP, music 18–20 dB under voice, `linearTiming` only inside transition objects, `@remotion/three` in Remotion not Kinetograph, `<Img>` default / `<CanvasImage>` for effects, render only on explicit request except a review).

## 9. Free APIs (allowed) vs still-skipped heavy models

Free APIs for image generation, voice-over, music/SFX, stock and transcription are OK — only HEAVY video models are skipped. Verified free Dec 2026 (checked 2026-12-10; re-check limits before relying on them — free tiers change). No spending, no paid signups — free accounts/keys only; the user creates any account/key themselves, never the agent.

### 9A. Allowed — verified free

| Free API | Free tier | Watch out |
|---|---|---|
| **Pollinations.ai** (image gen) | No key/signup/card. `GET https://image.pollinations.ai/prompt/{prompt}?width=&height=&model=flux&seed=&nologo=true`. Anonymous ~1 req/15s, may watermark | `flux` default, `turbo` fast drafts. Free account removes watermark. Re-check terms before commercial use |
| **Edge TTS** | No key/account/card. `pip install edge-tts`; `--write-media` MP3 + `--write-subtitles` SRT. 322 voices / 75 languages, incl. `id-ID-GadisNeural`, `id-ID-ArdiNeural` | Unofficial Microsoft service: no SLA, may throttle/block, licence unclear — prefer default `/opt/hatch/bin/tts` for published work |
| **ElevenLabs free plan** | $0, **10,000 credits/month, no card, never expires**; ~10 min TTS (v4/v3) or ~18–21 min (Flash v2.5/Turbo). Free API key from elevenlabs.io | **Non-commercial only, attribution required** — never for monetized videos. Credits shared, no rollover |
| **Pexels API** | Free key, no card; **200 req/hour, 20,000/month**. Content free (Pexels licence); attribution appreciated, not required | Free account → `PEXELS_API_KEY`. CDN downloads not rate-limited |
| **Pixabay API** | Free key, no card; **100 req/min**, no daily/monthly cap. Content free **incl. commercial use**, no attribution required | Free account → key. Full-res URLs need separate approval; `webformatURL` (~1280px) immediately |
| **Freesound API** | Free key, no card; API free for **non-commercial use only**. Sounds CC0 / CC BY / CC BY-NC per file | Free account → API key. Filter CC0 for commercial use; CC BY needs attribution; CC BY-NC bars monetized work. Full originals need OAuth2 (previews work with plain token) |
| **Groq Whisper free tier** | Free plan, no card: **20 req/min, 2,000 req/day, 7,200 audio-sec/hour, 28,800/day (8h/day)**; 25 MB per file, min 10s billed. OpenAI-compatible; request `timestamp_granularities: ["word"]`. `whisper-large-v3` accurate, `whisper-large-v3-turbo` fast — **the clip-transcription default** | Free account → API key. Limits per organization; 429 when over — retry with backoff. Local large-v3 impossible on this VM (736 MB RAM free) — local faster-whisper `base` is only the fallback |
| **YouTube Audio Library** | No key, no signup; download from the Audio Library (browser). Free to use, some tracks require attribution (marked per track) | No API; browse by genre/mood/duration, keep the track's attribution flag with the file |
| **Piper TTS** | No key, no network; OpenMontage venv (`~/workspace/openmontage/.venv`). Local offline VO alternative | Robotic vs neural voices; use when offline or default VO unavailable |

### 9B. Still skipped — heavy video models and paid paths

| Tool / path | Why skipped (one line) |
|---|---|
| `generate-clip` (Veo 3.1, Kling v3, Seedance, Wan, MiniMax via Replicate) | Heavy video models, pay-per-prediction, `REPLICATE_API_TOKEN` |
| `avatar-video` (HeyGen v2) | Heavy video model, paid credits; Turbo Free promo expired 2026-11-30 |
| `analyze-footage` + `review-video` Steps 3–4 (AI director review) | TwelveLabs `pegasus1.5`, paid; local frame check + re-render loop ARE merged (§2 Steps 8, 10) |
| Replicate image models (nano-banana-pro, FLUX 2, GPT Image 2, Ideogram) | Pay-per-prediction; Pollinations is the free default (§5) |
| Hugging Face Inference Providers | No free tier — free accounts get no monthly credits (calls fail 402); PRO $9/mo |
| KIE / remotion-media drafts | Unbundled, unmaintained since Feb 2026, open security report; audio not licensed for commercial use — drafts only, never finals |
| OpenMontage cloud video providers (FAL, MiniMax, Replicate, Kling, Runway, Pika, LTX, Seedance) + local GPU models | Heavy video models / paid keys / GPU + model downloads; zero-key survivors: FFmpeg, Remotion, HyperFrames, Piper TTS |
| Local Whisper transcription (Route A, `add-captions` default, `captions-subtitles`, `remotion-captions`) | Local model run, needs GPU for WebGPU path — use Groq Whisper free API |
| Mortiflix backends (`anthropic-api`, `claude-code`) + publishing (Upload-Post) | Cloud/paid plan or API key; craft rules ARE merged, orchestrator CLI optional |
| `setup`/`setup-guide` key-acquisition sections | Key setup for paid providers above; scaffold/verify commands ARE merged (§2/§5) |
| `manim-composer` implementation gap | Planning-only; defers to `manimce`/`manimgl-best-practices`, NOT installed |
| `remotion` (OpenMontage copy) framework gap | Toolkit-only; defers to `remotion-official`, NOT among copied skills — covered by the official Remotion 14 |

**Not verified (do not use yet):** Cloudflare Workers AI (reported 10,000 neurons/day free, ~173 FLUX images/day — needs Cloudflare account; not checked against pricing page); Openverse (reported no-key CC media search, ~20 searches/min, 200/day — secondary source only). Verify against the provider's own page before using either.

## 10. Source index (names only, grouped by family)
- **Official Remotion (14):** remotion-render, remotion-markup, remotion-captions, remotion-elements, remotion-studio, remotion-interactivity, remotion-multimedia, remotion-maps, remotion-create, remotion-docs, remotion-best-practices, remotion-license, remotion-saas, remotion-upgrade — v4.0.549.
- **Remotion Superpowers (15):** add-captions, add-music, add-transitions, add-voiceover, analyze-footage, create-short, create-video, find-footage, generate-clip, generate-image, remotion-production, review-video, setup, setup-guide, transcribe.
- **Mortiflix (10):** mortiflix, remotion-motion, music, transition-board, voiceover, motion-design, final-pass, craft-apps, browser, blender-3d.
- **Kinetograph (8):** kinetograph, kinetograph-create, kinetograph-docs, kinetograph-markup, kinetograph-migrate, kinetograph-render, kinetograph-studio, kinetograph-upgrade.
- **Motion craft (1):** remotion-motion-graphics.
- **iArt (10):** animated-infographic, animation-principles, chart-animation, explainer-video, javascript-animation, lower-thirds, motion-art-direction, remotion-video, repo-launch-video, talking-head-b-roll.
- **Agents video-editing (14):** audio-mixing, captions-subtitles, ffmpeg-essentials, motion-design-craft, moviepy-python-video, platform-export, remotion-programmatic-video, screen-recording-demos, thumbnails, vertical-shorts, video-editing-router, video-planning, video-qa, voiceover-tts.
- **OpenMontage (14 copied + system):** threejs-animation, threejs-fundamentals, threejs-geometry, threejs-lighting, threejs-materials, threejs-shaders, threejs-textures, threejs-loaders, d3-viz, motion-graphics, remotion, character-rigging, avatar-video, manim-composer. System: `~/workspace/openmontage/`.
- **Antigravity 5 (installed 2026-12-13):** threejs-asset-pipeline, threejs-interaction, threejs-performance, threejs-postprocessing, threejs-react-three-fiber, watch, rea-video, shot-director, webapp-testing.
- **This user's projects:** `~/workspace/remotion-riiwa-explainer/`, `~/workspace/remotion-muse-explainer/`, `~/workspace/your_files/riiwa-explainer.mp4`, `riiwa-explainer-v2.mp4`.

## 11. Shorts / clip workflow (AutoClip rough cut + Remotion/HyperFrames polish)

User-set workflow, agreed 2026-12-10.

1. **Pick** — Last30Days trend research or the user's link; verify downloadability first; geo-blocked means the user sends the file.
2. **Ingest** — audio-only first for the transcript, pick the moment, then fetch only that slice with yt-dlp `--download-sections "*START-END"`. Understand the source first: `watch` on the link/file before cutting; remaking a reference's structure: break it down with `rea-video` first (§2 Step 1 — learn, don't reuse).
3. **Transcription (best free): Groq Whisper `whisper-large-v3`** via API (free tier, §9A) with word timestamps — the default once the key is set up. Local faster-whisper `base` is only the fallback (rough, esp. Japanese); local large-v3 cannot run on this VM (736 MB RAM free). Correct Whisper mishearings against the audio before burning captions. Calls from this VM must send a browser `User-Agent` header — Cloudflare blocks default urllib/curl UAs with error 1010. Run it through the Groq connector helper. **Precision exception:** exact word timings for word-by-word kinetic captions, or multi-speaker diarization: use the `whisperx` skill — wav2vec2 forced alignment is far more accurate, but it runs on Kaggle/InstaBox, never on this VM.
4. **Rough cut** — AutoClip zero-key: moment-picking, vertical reframe, basic captions. (Detail: `autoclip` skill.)
5. **Polish** — Remotion/HyperFrames: kinetic captions, real title card, true multi-way split-screen for multi-reaction moments.
6. **Music/SFX (free, as needed)** — priority, one line: (a) YouTube Audio Library → (b) Pixabay Music/SFX → (c) **SFX: Openverse API first** (`license=cc0`, `source=freesound`), Freesound direct as fallback → (d) ElevenLabs free tier music/SFX (non-commercial only) → (e) Strudel code-only generation. Earshot is the gap-filler when no real recording fits. Full workflow (search → verify licence on source page → download → fit → record proof): `cc0-music` skill. No music-generation API is verified free beyond these — do not claim one.
7. **Standing clip rules** — ONE vertical video per title; clip title burned in; attribution (title / uploader / short link) + 3s end card; captions in the spoken language as-is; verify frames before reporting; upload to Drive; report.
   **Funny/sermon compilation format (set 2026-12-15 — overrides rule 7 for this format only):** clips real (Indonesia first), frame-checked clean — no watermark, big sticker, baked-in text or "click here" banner, prefer original creator over reposts; hook is the funniest clip itself opening cold at frame 0 (punchline ~1.5s, hook text overlaid on it, no plain text card); no mid-frame numbered labels — clip info lives in the top chip as `Judul Video - Akun - Sumber - Link`, audio source chip bottom; all text centered; kinetic captions (body font Bold, cream #FFF6E0 + black outline, active word gold #FFB627); no end card — ends on the last clip's final moment with the closing sermon line as caption, then cut; duration follows the sermon's full core point (v3: 22.3s); deliver mp4 only unless a thumbnail is asked for.
   **Editing references (short, no sources — style lessons only):**
   - *Sermon-clip account style:* lowercase white + thick black outline captions, hard cuts only, sermon audio only, clips held 3–8s. Do NOT copy: static phrase-by-phrase captions (keep kinetic), delayed hook (hook at 0:00), centre watermark, reposted dirty footage.
   - *Broadcast interview style:* slow deliberate talking-head, hard cuts between angles every 5–15s (medium close-up → tight close-up → extreme profile), no B-roll/music/SFX; question cards in large white serif, centred mid-frame, thin red rule underneath; lower-third name banner lower-left (name bold serif on dark-red banner, role italic beneath); captions bold white sans + black outline, centred lower third, phrase-by-phrase (not kinetic); red as the only accent colour, logo top-left.
8. **Render** — InstaBox first, Kaggle second, Colab third, local last. Never unbounded ffmpeg `-loop 1` image inputs — always bound with `-t` plus an output `-t` hard limit.
9. **AutoClip model config** — AutoClip supports `gemini` as a provider (`autoclip providers`), but our flow never needs a model key: ingest is zero-key and the agent does the moment-picking. The Gemini key lives in the secure vault under `custom.gemini` and cannot be copied into AutoClip's config; moment-picking analysis may use Gemini via the existing connector instead. Do not re-request the key for AutoClip, and do not wire a local LLM (Ollama/LM Studio) — this VM has no RAM for a 7B model. (Detail: `autoclip` skill.)
