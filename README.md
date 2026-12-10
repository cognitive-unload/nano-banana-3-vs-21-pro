# Nano Banana 3 vs Nano Banana 2.1 vs Nano Banana Pro — Reproduction Kit & Alpha-Noise Cleaner

Companion repository for the **Cognitive Unload** Topic Short testing Google's **Nano Banana 3**, **Nano Banana 2.1**, and **Nano Banana Pro** head-to-head in Google Flow (AI Ultra, 0 Flow credits across all 34 files).

## What's in This Repo

- **`PROMPTS_ROUND5C_EXTREME.md` & `ROUND5C_EXTREME_REPORT.md`** — The 20-constraint extreme repair-shop prompt-adherence benchmark featured in the Short (`n=1` per model: **NB 3 `17/20`** vs **2.1 `15/20`** vs **Pro `15/20`**; Pro C16 blue mug judged by eye from a zoom).
- **`clean_nb3_alpha.py`** — Zero-dependency (Pillow-only) CLI tool that zeroes hidden RGB diffusion noise inside fully transparent (`alpha == 0`) pixels of Nano Banana 3 RGBA PNGs. On our 2048×2048 test sprite (`nb3h2h_r3_nb3_transparent.png`), it reduces file size by **58.98%** vs raw (`6,989,635 B -> 2,867,086 B`, `-58.56%` at equal `zlib` level 9) with zero visible pixel change.
- **`PROMPTS.md`** — Exact prompts used across Rounds 1–4 (identical prompts across all 3 models, 1 run at a time, `x1`, `1:1`).
- **`METRICS.json`** — Machine-readable measurements from Rounds 1–4 plus the Round 5C 20-detail scorecard.

## Quick Start (`clean_nb3_alpha.py`)

Requires Python 3.10+ and `Pillow` (`pip install Pillow`).

```bash
python3 clean_nb3_alpha.py input_nb3.png output_clean.png
```

Example output on our Round 3 Nano Banana 3 transparent sprite:

```text
nb3h2h_r3_nb3_transparent.png (6,989,635 B) -> sample_cleaned.png (2,867,086 B) | -58.98% | dirty alpha<=0: 3,004,740/3,004,740 (100.0%)
```

Optional `--threshold N` zeroes RGB+A where `alpha <= N` (default `0`, lossless on all visible pixels).

## Headline Measured Results (9–10 Dec 2026)

| Builder Job | Nano Banana Pro (1024×1024) | Nano Banana 2.1 (1024×1024 High) | Nano Banana 3 (2048×2048 2K High) |
|---|---|---|---|
| **Round 1: Candid street shots (`n=2`/model)** | Mixed: Run 1 added unwanted timestamp; Run 2 hallucinated an extra hand holding a phone + `"Bakery"` text | **Winner:** Real skin texture + two clearly distinct people | Cleaner/smoother look, repeated nearly the same face across both runs |
| **Round 5C: 20-detail repair-shop prompt (`n=1`/model)** | **`15/20`** — missed `7:15` clock (`7:30`) + gloved both hands (plus 3 shared misses; C16 blue mug judged by eye from a zoom) | **`15/20`** — missed `7:15` clock (`7:00`) + gloved both hands (plus 3 shared misses) | **Winner (`17/20`):** Only model to nail `7:15` clock AND single yellow glove (left gloved, right bare) |
| **Round 2: 5-step chained desk edit drift (`n=1`/model)** | Mean RGB drift `13.86`; **`70.37%`** of background box pixels shifted `>10/255` | Mean RGB drift `11.74`; **`53.91%`** shifted `>10/255` | **Winner:** Mean RGB drift `6.93`; **`17.55%`** shifted `>10/255` (2.0× less mean drift, 4.0× fewer drifted pixels vs Pro) |
| **Round 3: Transparent PNG sprite (`n=1`/model)** | Fake checkerboard baked into `227 KB` JPEG | Flat white `171 KB` JPEG (no alpha) | **Winner:** Real `2048×2048` RGBA PNG (`6.99 MB` raw -> **`2.87 MB`** after zeroing `alpha=0` RGB, `-58.98%`) |
| **Round 4a: Exact brand HEX + text (`n=1`/model)** | Clean text; RGB dist `#4A2545`: `13.64`, `#F6C945`: `24.41` | Clean text; RGB dist `#4A2545`: `12.57`, `#F6C945`: `21.93` | **Winner:** Clean text; RGB dist `#4A2545`: **`4.58`** (2.7–3.0× closer), `#F6C945`: **`5.48`** (4.0–4.45× closer) |
| **Round 4b: Lamp relight (`n=1`/model)** | Moved lamp left→right, shifted shadow | Moved lamp left→right, shifted shadow | Moved lamp left→right, shifted shadow, sharpest 2K wood grain |
| **Flow credits used (AI Ultra)** | `0` | `0` | `0` (`22,765 -> 22,765` after full page reload across all 34 files) |

## Per-Job Verdict

- **Keep `Nano Banana 2.1`** for raw candid street/human shots and face diversity.
- **Keep `Nano Banana 3`** for multi-step edits, transparent RGBA PNG assets (run `clean_nb3_alpha.py` to strip hidden `alpha=0` gray static), and exact brand HEX graphics.
- **Skip `Nano Banana Pro`** — it won no round in these tests (it tied 2.1 at `15/20` on Round 5C, and Round 4b had no clear winner).

## Methodology Notes & Disclosures

1. **Sample sizes:** `n=2` independent runs per model on Round 1 (candid street shots); `n=1` run per model on Round 2 (5-step chained edit), Round 3 (stylized + transparent sprite), Round 4a (brand HEX/text), and Round 4b (lamp relight). The per-job verdict rests on these single-run stress tests (`n=2` on candid).
2. **Resolution & conservative drift comparison:** `Nano Banana 3` outputs native `2048×2048`, whereas `Nano Banana 2.1` and `Nano Banana Pro` output `1024×1024`. For Round 2 background drift, `Nano Banana 3` outputs were downscaled to `1024×1024` (Lanczos) before pixel diffing against the shared `1024×1024` base desk image — a step that can only penalize `Nano Banana 3`, making its drift win conservative.
3. **Per-box Round 2 drift breakdown (Step 5 vs Step 0):** Drift was measured across four background anchor boxes (`wall_top`, `window_left`, `plant_upper_right`, `front_wood_edge`). Overall 4-box mean favors `NB 3` (`6.93` vs `2.1` `11.74` vs `Pro` `13.86`), though `NB 3` is not lowest in every single box: `window_left` measured `9.15` on `NB 3` vs `8.40` on `Pro` and `8.24` on `2.1`, while `NB 3` won `wall_top` (`3.77` vs `11.04`/`13.39`), `plant_upper_right` (`8.75` vs `12.26`/`14.55`), and `front_wood_edge` (`6.69` vs `13.31`/`15.90`).
4. **Round 4b relight:** All three models visibly moved the brass lamp from left to right and shifted the mug's cast shadow. We report this visually only (numeric left-vs-right frame luminance got more negative on all three models and is not cited as a flip metric).
5. **Total Flow file count & cost:** `34` Flow files total (`1` shared base desk image + `33` model outputs across Rounds 1–4). Flow credit balance on Google AI Ultra measured `22,765` before and `22,765` after full page reload (`0` Flow credits spent). Subscription pricing and Flow credit rules are subject to Google's terms; API pricing was not tested.

## License & Upstream Credit

- `clean_nb3_alpha.py` is released under the MIT License.
- Test runs executed in [Google Flow](https://flow.google.com/) on 9–10 Dec 2026.
- Reddit sources tested: [r/GeminiAI photorealism backlash thread](https://www.reddit.com/r/GeminiAI/comments/1ygrkky/nano_banana_3_ai_slop_compared_to_21/) and [r/GeminiAI transparent PNG `alpha=0` RGB noise discovery thread](https://www.reddit.com/r/GeminiAI/comments/1yg6uzb/nano_banana_3s_8k_transparent_png_was_55_mb_so_i/).
- Video: [Did Google's Nano Banana 3 Ruin Realism? (20-Detail Stress Test)](https://youtube.com/shorts/0SxEFuImFGA) — Cognitive Unload YouTube Short.
