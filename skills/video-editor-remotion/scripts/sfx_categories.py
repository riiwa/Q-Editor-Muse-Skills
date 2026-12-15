"""Dados das categorias do pack de SFX (fonte única; só stdlib).

Usado por regenerate_sfx_index.py, package_for_capcut.py, sfxpack/* e copiado idêntico
para a skill video-editor-remotion (o validate.py compara os dois arquivos).
"""
from __future__ import annotations

# (pasta, código legado, descrição, use_cases, volume_db típico, teto de duração em ms)
_ROWS = [
    ("01_woosh", "WOOSH", "Whooshes, swooshes e whips. Use em cortes secos, swipes, pans e entradas/saídas de overlay.",
     ["cut", "swipe_in", "swipe_out", "overlay_enter", "scene_change"], -8, 1500),
    ("02_click", "CLICK", "Cliques de UI, botões e taps. Use em CTAs, checklist e toques.",
     ["ui", "cta", "checklist", "button"], -14, 400),
    ("03_digital", "DIGITAL", "Impactos digitais e de interface. Use em overlays digitais e tech reveal.",
     ["ui_transition", "digital_overlay", "tech", "swipe"], -12, 1200),
    ("04_transicao", "TRANSIÇÃO", "Transições genéricas. Use entre cenas e em viradas de bloco.",
     ["transition", "scene_change", "act_transition"], -14, 1500),
    ("05_camera", "CAMERA", "Cliques de obturador e flash. Use em revelação visual e foto de produto.",
     ["reveal", "photo", "product_shot", "zoom_reveal"], -10, 600),
    ("06_plim", "PLIM", "Plims, sparkles e chimes. Use em destaque de números, checks e revelações positivas.",
     ["highlight", "checklist", "number_stat", "notification"], -10, 1200),
    ("07_riser", "RISER", "Risers e build-ups. Use antes do hook e de grandes revelações.",
     ["hook_buildup", "intro", "before_reveal", "tension"], -12, 3000),
    ("08_variaveis", "VARIAVEIS", "SFX especiais diversos. Use caso a caso (épico, erro, ideia, censura).",
     ["special", "epic_impact", "error_moment", "idea_moment"], -8, 2000),
    ("09_ambiente", "AMBIENTE", "Ambientes e atmosferas. Use em b-roll, intros e cenas de locação.",
     ["ambient", "broll", "intro", "outdoor"], -18, 10000),
    ("10_cinematica", "CINEMATICA", "Hits cinematográficos. Use em clímax, revelação dramática e CTA final.",
     ["impact", "dramatic_reveal", "cta", "climax"], -6, 3500),
    ("11_rolagem", "ROLAGEM", "Rolagem e engrenagem. Use em listas, contagens e progressão.",
     ["list_scroll", "count_up", "progress", "mechanism"], -14, 2000),
    ("12_glitch", "GLITCH", "Glitches e interferência. Use em pattern interrupt e virada de narrativa.",
     ["glitch_transition", "problem_moment", "pattern_interrupt"], -8, 1200),
    ("13_teclado", "TECLADO", "Digitação de teclado. Use em typing, dados e cena de trabalho.",
     ["typing", "data_entry", "work_scene", "kinetic_text"], -16, 3000),
    ("14_dinheiro", "DINHEIRO", "Caixa registradora e moedas. Use em valores, preço e resultado financeiro.",
     ["money_reveal", "financial", "savings", "revenue"], -10, 2000),
    ("15_estalo", "ESTALO", "Estalos e snaps curtos. Use em ritmo de corte e ênfase de palavra.",
     ["cut_accent", "word_emphasis", "rhythm"], -8, 400),
    ("16_contagem", "CONTAGEM", "Tick-tock e countdown. Use antes de revelar estatística e em urgência.",
     ["countdown", "number_reveal", "stat", "timer"], -12, 2500),
    ("17_pops", "POPS", "Pops curtos e bolhas. Use em aparição de elementos e balões de texto.",
     ["overlay_appear", "bubble", "popup"], -10, 600),
    ("18_boom", "BOOM", "Booms e bass drops. Use em drop dramático e explosão.",
     ["drop", "explosion", "dramatic_impact"], -6, 3000),
    ("19_notification", "NOTIFICATION", "Notificações e chimes de sucesso/erro. Use em feedback de UI.",
     ["notification", "ui_feedback", "success", "error"], -10, 1200),
    ("20_drum", "DRUM", "Batidas de bateria e percussão. Use em acento rítmico forte.",
     ["drum_hit", "rhythm_accent", "percussion"], -8, 1000),
    ("21_glass-break", "GLASS_BREAK", "Vidro quebrando. Use em impacto destrutivo e plot twist.",
     ["shatter", "break", "destruction"], -8, 2000),
    ("22_applause", "APPLAUSE", "Aplausos e palmas. Use em celebração, conquista e ironia.",
     ["celebration", "applause", "victory"], -12, 3000),
    ("23_horror", "HORROR", "Stingers de terror e jump scares. Use em suspense e virada sombria.",
     ["horror", "suspense", "jump_scare"], -8, 3000),
    ("24_meme-fail", "FAIL", "Sad trombone e fails de meme. Use em humor irônico e perda.",
     ["fail", "negative_moment", "meme"], -10, 2500),
    ("25_magic", "MAGIC", "Magia, sparkle e twinkle. Use em revelação mágica e transformação leve.",
     ["magic", "sparkle", "twinkle"], -10, 2000),
    ("26_heartbeat", "HEARTBEAT", "Batimento cardíaco e pulso. Use em tensão rítmica e antecipação.",
     ["tension", "anticipation", "fear"], -14, 4000),
    ("27_impact-hit", "IMPACT", "Impactos curtos e socos pesados. Use em ênfase forte e entrada de elemento com peso.",
     ["emphasis", "hit", "heavy_entrance"], -6, 2500),
    ("28_foley", "FOLEY", "Foley: passos, papel, objetos e tecido. Use em realismo de cena e objeto aparecendo.",
     ["realism", "object", "hand_on_screen"], -10, 1500),
    ("29_power-downup", "POWER", "Power down/up, tape stop e rewind. Use em pausa dramática, freeze e retorno de energia.",
     ["freeze", "pause", "rewind", "power_up"], -8, 2000),
    ("30_transform", "TRANSFORM", "Transformações e morphs. Use em antes/depois e mudança de estado.",
     ["before_after", "morph", "state_change"], -8, 2000),
    ("31_human", "HUMAN", "Vozes não verbais: respiração, suspiro, risada, hm. Use em reação e humanização.",
     ["reaction", "humor", "breath"], -8, 2000),
    ("32_cartoon", "CARTOON", "Sons de desenho: boing, slide whistle, pop cômico. Use em humor e movimento exagerado.",
     ["humor", "light_error", "exaggerated_motion"], -8, 2000),
    ("33_stinger", "STINGER", "Stingers musicais curtos. Use em fechamento de bloco, virada de tom e título.",
     ["block_close", "tone_shift", "title"], -8, 4000),
    ("34_tension-loop", "TENSION", "Loops de tensão rítmica. Use sob a fala em suspense, problema e urgência.",
     ["suspense", "problem", "risk_countdown"], -18, 8000),
]

CATEGORIES = [
    {"folder": f, "code": c, "description": d, "use_cases": u, "volume_db": v, "cap_ms": cap}
    for f, c, d, u, v, cap in _ROWS
]
FOLDER_BY_CODE = {c["code"]: c["folder"] for c in CATEGORIES}
CODE_BY_FOLDER = {c["folder"]: c["code"] for c in CATEGORIES}


def build_legacy_index(assets: list[dict]) -> dict:
    """Formato legado de assets/sfx_index.json: categories.<CODE>.files = caminhos RELATIVOS à raiz."""
    files: dict[str, list[str]] = {c["code"]: [] for c in CATEGORIES}
    dur: dict[str, float] = {c["code"]: 0.0 for c in CATEGORIES}
    for a in assets:
        code = CODE_BY_FOLDER.get(a["category"])
        if code:
            files[code].append(a["path"])
            dur[code] += float(a.get("duration_sec", 0.0))
    cats = {}
    for c in CATEGORIES:
        items = sorted(files[c["code"]])
        if not items:
            continue
        cats[c["code"]] = {
            "description": c["description"],
            "use_cases": c["use_cases"],
            "files": items,
            "count": len(items),
            "duration_ms_avg": int(dur[c["code"]] / len(items) * 1000),
        }
    return {"total_files": sum(v["count"] for v in cats.values()), "categories": cats}
