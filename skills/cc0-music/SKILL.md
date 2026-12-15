---
name: cc0-music
description: Source real CC0 (public-domain) music and SFX for a video — search the verified free libraries, verify the licence on the source page, download, fit to the video length, and record the proof. Use when a project needs a real recorded track instead of generated or code-composed music, or when the brief says free / commercial use / no attribution.
---

# CC0 Music & SFX — Real Tracks, No Licence Headache

You are sourcing real music/SFX for a video project. The whole point of this skill: **a track is only CC0 if its own source page says so.** Aggregator sites, re-uploads and "free download" blogs lie about licences. Verify on the source page, every time, and keep the proof.

## 0. Licence levels (know which one you're looking at)

| Licence | Commercial use | Attribution | Safe for monetized videos? |
|---|---|---|---|
| **CC0** (public domain) | Yes | Not required | **Yes — the target** |
| CC BY | Yes | **Required** (credit the author, link the licence) | Yes, with credit |
| CC BY-SA | Yes | Required + share-alike | Yes, with credit (share-alike rarely matters for a video soundtrack, but record it) |
| CC BY-NC / CC BY-NC-SA | **No** | Required | **No — never for monetized work** |
| "Royalty-free" / "free download" (no licence named) | Unknown | Unknown | **No — treat as unlicensed** |

**Rule: if the licence can't be verified on the track's own source page, the track doesn't exist.** Pick another one.

## 1. Sources, in order

### 1. Openverse API — search first for SFX (verified live 2026-12-11)
- `https://api.openverse.org/v1/audio/` — WordPress's search engine for openly licensed media. One query searches ~5.2M audio files from Freesound (~592k, where most real effects live), Wikimedia Commons (~4M) and Jamendo (~645k, mostly music). No key, no login.
- **Query that works:** `GET https://api.openverse.org/v1/audio/?q=<words>&license=cc0&page_size=10` — send a browser `User-Agent` and `Accept: application/json`. Live test 2026-12-11: `q=whoosh&license=cc0` returned **240 CC0 results** (e.g. "Deep Whoosh #1", 3155 ms). Each result carries `title`, `creator`, `license`, `duration` (ms), `url` (direct file link) and `foreign_landing_url` (the sound's own page) plus a ready-made attribution string.
- **Filters that work:** `license=cc0` (target) or `license_type=commercial` (allows CC BY / BY-SA with credit, never NC); `source=freesound` to narrow to real effects; `length=shortest|short|medium|long`; `extension=wav|mp3|ogg|flac`; `page_size` up to 20 anonymous.
- **Do NOT use `category=sound_effect`** — live test 2026-12-11 returned 0 results with it; the filter is broken or untagged. Filter by `q` + `license` instead and judge by duration.
- **Limits (live headers, 2026-12-11):** anonymous 100 req/min burst, 1000/day sustained (articles quote 20/200 — the live headers are higher; trust the headers). Registered apps get slightly higher limits; register at `/v1/auth_tokens/register/` only if the anonymous limit is hit.
- **Cloudflare can challenge curl occasionally** (a "Just a moment..." page instead of JSON). Retry with a browser UA; if it persists, use the browser or `browser.open` for that search.
- **Licence rule still applies:** Openverse does not guarantee the licence. Before using a sound, open its `foreign_landing_url` and confirm CC0 on the source site. Download the file from the result's `url` with curl.
- This replaces the Freesound website search as the first SFX step — same Freesound files, plus Wikimedia/Jamendo, one query, no key.

### 2. Freesound — best for SFX, good for music beds
- `freesound.org` — search, then filter by licence. Every file page shows its licence.
- **CC0 filter:** search `license:"Creative Commons 0"` (website filter or API `filter=license:"Creative Commons 0"`).
- API (scripted route): free API key from freesound.org; `GET https://freesound.org/apiv2/search/text/?query=<q>&filter=license:"Creative Commons 0"&fields=id,name,license,previews,download,username&token=<KEY>`. Download via the returned `download` URL with the same token. Note: the Freesound API itself is free for non-commercial use only — for a commercial project, download through the website instead.
- Website route (primary for commercial work): search in the browser, open the file page, confirm the licence badge reads **CC0**, download. `curl` the site directly is bot-blocked — use the browser download.

### 3. Pixabay Music — best for polished music beds
- `pixabay.com/music/` — all content is free for commercial use, **no attribution required**.
- **No API for music/SFX** — browse and download in the browser (curl is bot-blocked). Search by mood/genre/tempo; each track page shows duration, BPM and genre tags.
- Keep the original filename when saving — it's the credit trail.

### 4. YouTube Audio Library — large, familiar catalogue
- `youtube.com/audiolibrary/music` — free for YouTube videos; most tracks need no attribution, **some do** — the track row says so. Check it.
- Download in the browser. If a track will be published off YouTube, prefer Freesound/Pixabay instead (their licences aren't platform-bound).

### 5. Free Music Archive (FMA) — deep catalogue, licence filters
- `freemusicarchive.org` — filter by CC0. Every track page lists its licence; verify it there before downloading.

### Do not use
- Re-upload / aggregator sites (mp3 download blogs, "CC0 music" compilations on random domains) — licence claims there are unverified.
- Any track whose source page is gone or whose licence field is blank.

### 6. Earshot — gap-filler when the library has nothing (installed 2026-12-11)
- `https://github.com/Leonxlnx/earshot` (MIT) — "ears for coding agents": it listens to audio/video and describes, matches and critiques sounds, and it **makes sounds in code**: a catalogue of 922 designs, a bank of 252 sounds (whooshes, clicks, pops, risers, hits) rendered locally, CPU-only, no audio model, no network for the bank. Every sound it makes is yours to use.
- Use it only when Openverse/Freesound has no fitting real recording. The sounds are **synthesized from code, not real recordings** — good for UI/cut/rise effects, wrong for natural ambience or foley that must sound real. Listen once yourself: earshot makes no taste calls.
- **Installed here as `earshot-sfx-lite`** (skill: `earshot-sfx-lite`): repo `~/workspace/earshot-sfx-lite/`, venv `~/.earshot-sfx-lite-venv/`, full bank pre-rendered at `~/workspace/earshot-sfx-lite/sfx-bank/` (252 WAVs, 24-bit / 48 kHz, 67 MB). Verified 2026-12-11: single render + full export, all checks clean, ~1 min for all 252. See that skill for the commands.
- **Install from GitHub, never PyPI** — the PyPI name `earshot` belongs to an unrelated voice-detection library: `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"`. Needs Python 3.10+, ffmpeg on PATH for mp3/ogg output.
- **The listening half is heavy and NOT installed:** the first listening run downloads ~1.1 GB of models (CLAP + AST tagger) and each call reloads them in 20–40s — do not run that half on this VM. The sound-making half (`make`, `sfx`, `kit`) needs no models at all.

### 7. RealSFX — placement, not a source (installed 2026-12-11)
- `https://github.com/Clipwing/skills` → `skills/real-sfx` (free; scripts MIT) — a Claude Code skill that watches a finished video, finds the moments that need a sound (cuts, card drops, text reveals), picks fitting **real recordings from your own library**, places them on the exact frame, keeps voice and music, and returns a new MP4 + a separate SFX WAV + a cue report.
- **It is not a sound library.** It ships no effects except 78 CC0 UI sounds (`--uisfx`); for whooshes, hits and ambience it needs a library you point it at — the Openverse downloads from §1 above are exactly that library.
- **Installed here as the `real-sfx` skill** at `~/workspace/custom-skills/real-sfx/` (verbatim copy + Muse header; source clone at `~/workspace/clipwing-skills/`). Main library `~/workspace/sfx-library/` registered in `config.json` — currently empty, fill it with Openverse/CC0 downloads then re-run `python3 scripts/build_index.py`. uisfx installed (12 packs, 1,872 files). `setup.py check` verified 2026-12-11: ffmpeg 8.1.2, node 24, npm 10.9.4, python 3.12.3 all ok. Run scripts from the skill folder with `python3`.
- Needs Python 3.9+ and FFmpeg, plus Node.js for the `--uisfx` download. The frame-accurate placement it does is the same job as the Remotion/HyperFrames polish step in the video-production guide; it earns its place only when a video has many sync points to place by hand.
- **Keep the earshot bank out of its library** — RealSFX's rule is "sound is never synthesized". The earshot sounds live separately at `~/workspace/earshot-sfx-lite/sfx-bank/`.

## 2. Workflow

### Step 1 — Brief (ask if missing)
- **Mood** — upbeat, calm, dramatic, playful, cinematic?
- **Genre** — electronic, acoustic, lo-fi, orchestral, ambient?
- **Tempo** — BPM range, or fast/medium/slow.
- **Length** — video length + a few seconds handle (music = video length + ~3–5s, fade out before the end).
- **Vocals** — instrumental only (recommended under narration) or with vocals?

### Step 2 — Search
- Search 2 sources, not 1 — Pixabay first for music beds, **Openverse first for SFX** (one query, `license=cc0`, `source=freesound` for real effects). Filter CC0 at the search, not after.
- Shortlist 2–3 candidates. Listen to each (play in the browser) — a licence-perfect track with the wrong mood is still wrong.

### Step 3 — Verify (on the source page, per track)
- Licence badge/field reads **CC0**. Screenshot or copy the URL — the proof goes in the record (step 6).
- If it's CC BY instead: usable only with attribution — record author + licence link, and put the credit in the video description (or an end card). If it's CC BY-NC: **reject**, pick another.
- Check the track's duration and BPM against the brief; a 30s track can't score a 60s video without looping.

### Step 4 — Download and place
- Download via the browser (Pixabay, YouTube Audio Library, Freesound website) or the Freesound API. Save as `public/music-<name>.mp3` (music) or `public/sfx/<name>.wav` (SFX). Keep the original filename in the record.
- Probe it: `ffprobe -v error -show_entries format=duration -show_entries stream=sample_rate,channels -of default=noprint_wrappers=1 <file>`. Reject files that are actually a different format, truncated, or < 96 kbps MP3.

### Step 5 — Fit to length (ffmpeg)
- **Too long:** trim with fade-out — `ffmpeg -i in.mp3 -t <seconds> -af afade=t=out:st=0:d=<fade> out.mp3` (fade 2s).
- **Too short:** loop cleanly — `ffmpeg -stream_loop <n> -i in.mp3 -t <seconds> -af afade=t=out:st=<seconds-2>:d=2 out.mp3`. For a seamless loop pick a track whose start/end are musically similar, or crossfade the loop point with `acrossfade=d=0.5`. Never time-stretch music > ~5% (it sounds wrong — pick a longer track instead).
- **SFX:** trim to the action, fade in/out 50–100ms to kill clicks.

### Step 6 — Mix and record
- Wire into the composition with `<Audio>` from `@remotion/media` (see `add-music` step 3 for the pattern): **music under speech ~0.1–0.12 volume, fade in 1s, fade out 2s**; music alone 0.5–0.8. Duck under narration if the mix needs it (see `video-production` §3).
- Final mix target: **−14 LUFS integrated, true peak ≤ −1 dBTP** (see `video-production` §3 for the loudnorm recipe).
- **Record every track** in the project asset checklist (or `public/music-LICENSES.md` if there's no checklist yet): track name, source URL, licence (CC0), author if shown, date checked. No record = no proof = don't ship it.

## 3. When not to use this skill
- The brief wants a custom score or a specific generated mood → use `add-music` (ElevenLabs generation) or `music` (Strudel code-composed).
- The track must be exclusive / original → CC0 tracks are public domain; anyone can use the same one. Generate instead.
- A track is CC BY and the video has nowhere to put the credit → pick a CC0 track instead.
