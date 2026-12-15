# Catálogo SFX: guia de uso

Pack curado de 34 categorias em `$SFX_ROOT/` (WAV 24 bit 48 kHz, um som por arquivo).
Raiz do pack: `--sfx-root`, variável `SFX_ROOT` ou `~/.config/video-editor/sfx.json`.
Índice legado consumido pelo pipeline: `assets/sfx_index.json` (caminhos relativos à raiz).

## Como escolher (IA)
1. Carregue `$SFX_ROOT/INDEX.md` (roteador, poucos KB): categoria por intenção.
2. Abra só `$SFX_ROOT/index/<pasta>.md` da categoria e pegue um id de **Defaults** conforme a intensidade (1 sutil, 2 médio, 3 forte).
3. Alinhe pelo `hit_ms`: `at_ms = momento_do_evento - hit_ms` (o golpe do SFX cai no evento).
4. Combinações e regras de densidade: `$SFX_ROOT/RECIPES.md`.

## Como o pipeline resolve
`edit_plan.json` declara `sfx[]` com `category` (código em maiúsculas), `at_ms`, `intent`, `volume_db`.
Pedido só por categoria: o arquivo é sorteado de forma determinística (`random.seed(reel_name + category)`).
CapCut: `package_for_capcut.py` copia o arquivo escolhido para `03_sfx/`; Remotion: `build_remotion.py` copia para `public/sfx/`.

## Categorias
| Código | Pasta | Usar quando | volume_db inicial | Teto (ms) |
|---|---|---|---|---|
| `WOOSH` | 01_woosh | em cortes secos, swipes, pans e entradas/saídas de overlay | -8 | 1500 |
| `CLICK` | 02_click | em CTAs, checklist e toques | -14 | 400 |
| `DIGITAL` | 03_digital | em overlays digitais e tech reveal | -12 | 1200 |
| `TRANSIÇÃO` | 04_transicao | entre cenas e em viradas de bloco | -14 | 1500 |
| `CAMERA` | 05_camera | em revelação visual e foto de produto | -10 | 600 |
| `PLIM` | 06_plim | em destaque de números, checks e revelações positivas | -10 | 1200 |
| `RISER` | 07_riser | antes do hook e de grandes revelações | -12 | 3000 |
| `VARIAVEIS` | 08_variaveis | caso a caso (épico, erro, ideia, censura) | -8 | 2000 |
| `AMBIENTE` | 09_ambiente | em b-roll, intros e cenas de locação | -18 | 10000 |
| `CINEMATICA` | 10_cinematica | em clímax, revelação dramática e CTA final | -6 | 3500 |
| `ROLAGEM` | 11_rolagem | em listas, contagens e progressão | -14 | 2000 |
| `GLITCH` | 12_glitch | em pattern interrupt e virada de narrativa | -8 | 1200 |
| `TECLADO` | 13_teclado | em typing, dados e cena de trabalho | -16 | 3000 |
| `DINHEIRO` | 14_dinheiro | em valores, preço e resultado financeiro | -10 | 2000 |
| `ESTALO` | 15_estalo | em ritmo de corte e ênfase de palavra | -8 | 400 |
| `CONTAGEM` | 16_contagem | antes de revelar estatística e em urgência | -12 | 2500 |
| `POPS` | 17_pops | em aparição de elementos e balões de texto | -10 | 600 |
| `BOOM` | 18_boom | em drop dramático e explosão | -6 | 3000 |
| `NOTIFICATION` | 19_notification | em feedback de UI | -10 | 1200 |
| `DRUM` | 20_drum | em acento rítmico forte | -8 | 1000 |
| `GLASS_BREAK` | 21_glass-break | em impacto destrutivo e plot twist | -8 | 2000 |
| `APPLAUSE` | 22_applause | em celebração, conquista e ironia | -12 | 3000 |
| `HORROR` | 23_horror | em suspense e virada sombria | -8 | 3000 |
| `FAIL` | 24_meme-fail | em humor irônico e perda | -10 | 2500 |
| `MAGIC` | 25_magic | em revelação mágica e transformação leve | -10 | 2000 |
| `HEARTBEAT` | 26_heartbeat | em tensão rítmica e antecipação | -14 | 4000 |
| `IMPACT` | 27_impact-hit | em ênfase forte e entrada de elemento com peso | -6 | 2500 |
| `FOLEY` | 28_foley | em realismo de cena e objeto aparecendo | -10 | 1500 |
| `POWER` | 29_power-downup | em pausa dramática, freeze e retorno de energia | -8 | 2000 |
| `TRANSFORM` | 30_transform | em antes/depois e mudança de estado | -8 | 2000 |
| `HUMAN` | 31_human | em reação e humanização | -8 | 2000 |
| `CARTOON` | 32_cartoon | em humor e movimento exagerado | -8 | 2000 |
| `STINGER` | 33_stinger | em fechamento de bloco, virada de tom e título | -8 | 4000 |
| `TENSION` | 34_tension-loop | sob a fala em suspense, problema e urgência | -18 | 8000 |

`volume_db` é o valor inicial por categoria (relativo à voz em 0 dB), mantido dos valores anteriores onde existiam; os arquivos
agora são nivelados por classe (RMS ativo alvo: impacto -14, woosh/riser -18, UI/foley/human -20, ambiente/loop -30 dBFS, pico ≤ -1 dBFS),
então ajuste fino deve ser feito ouvindo um render real.

## Manutenção
```bash
python3 ~/.claude/skills/video-editor/scripts/sfx_pack.py index --root "$SFX_ROOT" --legacy-out ~/.claude/skills/video-editor/assets/sfx_index.json
python3 ~/.claude/skills/video-editor/scripts/sfx_generate.py add "<prompt em inglês: seco, único, sem música>" --category NN_pasta
python3 ~/.claude/skills/video-editor/scripts/sfx_pack.py validate --root "$SFX_ROOT" --legacy-index ~/.claude/skills/video-editor/assets/sfx_index.json
```
SFX gerado por IA sempre entra no catálogo (`source.kind = elevenlabs`, com prompt e parâmetros) e no ledger `_meta/generation_ledger.jsonl`.
