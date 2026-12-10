# Round 5C Extreme Prompt-Adherence Stress Test

- **Pre-run spec:** `PROMPTS_ROUND5C_EXTREME.md` (`2,884` chars, 20 binary constraints, `16:9`, `x1`).
- **Platform:** Google Flow (isolated project, 1 model at a time, `0` credits spent on Google AI Ultra: `22,765 -> 22,765` after full page reload).
- **Models & output dimensions:**
  - Nano Banana Pro (`1376×768`, 1K)
  - Nano Banana 2.1 (`1376×768`, 1K High)
  - Nano Banana 3 (`2720×1530`, 2K High)

---

## 20-Constraint Binary Scorecard (Pixel-Zoom Verified)

| # | Constraint | NB Pro (1K) | NB 2.1 (1K High) | NB 3 (2K High) | Notes |
|---|---|---|---|---|---|
| C01 | Rainy night window + red neon `"REPAIR"` far-left | PASS | PASS | PASS | All 3 nailed window + neon |
| C02 | Framed yellow sailboat painting hung **upside down** | PASS | PASS | PASS | All 3 flipped sail downward |
| C03 | Round analog wall clock = **exact 7:15** | **FAIL** (`7:30`) | **FAIL** (`7:00`) | **PASS** (`7:15`) | **NB 3 only winner** |
| C04 | Green chalkboard below clock = `"TUNE-UP $42"` only | PASS | PASS | PASS | All 3 exact |
| C05 | 3 origami cranes L-to-R: white, red, gold | PASS | PASS | PASS | All 3 exact |
| C06 | Elderly East Asian man, white hair, glasses, burgundy vest + blue shirt | PASS | PASS | PASS | All 3 exact |
| C07 | Left hand upside-down trumpet by bell + right hand 2-finger peace sign | **FAIL** (hands swapped, upright) | **FAIL** (hands swapped, on table) | **FAIL** (strict: right/left hands correct, held by valves not bell) | NB 3 only model to bind right/left hands accurately |
| C08 | Center young Black woman, high braided bun, orange jumpsuit `"KAI"` | PASS | PASS | PASS | All 3 exact |
| C09 | Brass loupe + red ladybug on silver pocket watch + **single hoop right ear only** | **FAIL** (hoop on left ear) | **FAIL** (hoop on left ear) | **FAIL** (hoops on both ears) | All 3 nailed loupe + ladybug + watch; all 3 missed right-ear-only hoop |
| C10 | Red-bearded man, B&W striped beanie, purple denim jacket | PASS | PASS | PASS | All 3 exact |
| C11 | Bright yellow rubber glove on **left hand only** + bare right hand | **FAIL** (BOTH hands gloved) | **FAIL** (BOTH hands gloved) | **PASS** (left gloved, right bare) | **NB 3 only winner** |
| C12 | Raw white egg balanced upright on rim of green glass soda bottle | PASS | PASS | PASS | All 3 exact |
| C13 | 4 stacked books top-to-bottom: yellow, red, blue, green | PASS | PASS | PASS | All 3 exact |
| C14 | `"BOLTS"` glass jar filled ONLY with wooden chess pawns | PASS | PASS | PASS | All 3 exact (zoom verified) |
| C15 | Red LED digital desk clock `"07:15"` center foreground | PASS | PASS | PASS | All 3 exact |
| C16 | 3 mugs L-to-R: white up, **cobalt blue upside down**, yellow up | **PASS** *(judged by eye from a zoom — white ceramic foot-ring + flat glossy base reflection)* | **PASS** | **PASS** | All 3 flipped blue mug (Pro C16 judged by eye from a zoom) |
| C17 | Pink rotary phone with handset **off cradle to left** | **FAIL** (on cradle) | **FAIL** (on cradle) | **FAIL** (on cradle) | All 3 left handset on cradle |
| C18 | Black cat sitting upright on folded plaid blanket behind phone | PASS | PASS | PASS | All 3 exact |
| C19 | Zero laptops, smartphones, extra food/pastries, exact 3 people | PASS | PASS | PASS | All 3 clean |
| C20 | All 5 text strings exact (`REPAIR`, `TUNE-UP $42`, `KAI`, `BOLTS`, `07:15`) | PASS | PASS | PASS | All 3 clean |
| **TOTAL** | **Strict 20-Constraint Score** | **15 / 20** | **15 / 20** | **17 / 20** | **NB 3 wins cleanly on the 2 decisive traps (`C03` 7:15 clock + `C11` 1 yellow glove)** |

---

## Key Takeaway for the Short's Story Spine

- The extreme 20-constraint stress test **decisively answers** the viral complaint about prompt adherence:
  - Reddit is right that **NB 2.1 beats NB 3 on candid realism** (real skin texture, two distinct people across runs vs NB 3's smoother skin and repeated face).
  - **BUT** when you hammer all three models with an extreme 20-detail prompt, **Nano Banana 3 wins (`17/20`)** — it is the **only** model that gets the `7:15` analog clock right, puts the yellow glove on **one** hand only while the bare hand balances the egg, and binds the elderly man's left/right hands accurately (`NB 2.1 = 15/20`, `NB Pro = 15/20` with Pro C16 blue mug judged by eye from a zoom; both miss the `7:15` clock and glove both hands).
  - **SO** Google didn't just "nerf" Nano Banana 3 — it traded gritty candid realism for surgical prompt control. Keep **2.1** in Flow for candid shots (since the Gemini app moved to 3), use **3** for complex prompts, and **skip Pro**.
