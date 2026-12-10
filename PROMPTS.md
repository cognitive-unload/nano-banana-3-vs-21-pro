# Flow Prompts — Nano Banana 3 vs 2.1 vs Pro Head-to-Head

Written before running Google Flow. All runs executed 1 at a time (`x1`, `1:1`, `0` Flow credits on Google AI Ultra) in a fresh isolated Flow project.

---

## Shared Base Photo (Generated once in `Nano Banana Pro`, downloaded & re-uploaded as identical starting image for Rounds 2 and 4b)

- **File:** `raw/base_desk.jpg`
- **Prompt:**
  > Natural daylight photograph of a tidy solo builder's solid oak wood workshop desk seen from a slightly elevated front angle. On the far left sits a vintage brass articulated desk lamp switched ON, casting warm golden directional light and soft shadows toward the right across the oak grain. In the center-right sits a matte off-white ceramic coffee mug, a closed charcoal-grey hardcover notebook with a brass pen beside it, and a small neatly folded beige linen napkin in the lower-right foreground. In the upper-right sits a small terracotta pot with a trailing green pothos plant in front of a textured warm cream plaster wall and dark wooden window mullion on the far left edge. Unretouched natural documentary photograph, 35mm lens, sharp focus, realistic wood grain and shadows, no readable text, no logos, no brand names.

---

## Round 1: Candid Photo Realism + Same-Face Diversity (2 independent runs per model = 6 outputs)

- **Models:** `Nano Banana 3` (Thinking High), `Nano Banana 2.1`, `Nano Banana Pro`
- **Outputs:** `r1_nb3_run1`, `r1_nb3_run2`, `r1_nb21_run1`, `r1_nb21_run2`, `r1_nbpro_run1`, `r1_nbpro_run2`
- **Prompt (identical across all 6 runs, zero references):**
  > Candid handheld smartphone photograph of a 38-year-old software engineer taking a quick coffee break outside a rainy neighborhood bakery, wearing a slightly wrinkled navy canvas jacket over a heather grey t-shirt, natural uneven skin texture, flyaway hair, imperfect overcast daylight, slight motion blur on passing sidewalk pedestrians behind them, shot on a modern phone camera, unretouched everyday snapshot, no studio lighting, no glam makeup, no readable text, no logos, no brand names.

---

## Round 2: 5-Step Sequential Edit Drift (5 chained edits per model from `base_desk.jpg` = 15 outputs)

Each step attaches ONLY the previous step's output (`step_k` -> `step_{k+1}`) for that model (`step_0 = raw/base_desk.jpg`).

- **Step 1 (`s1_mug`):**
  > Change only the color of the matte ceramic coffee mug to deep cobalt blue (#1E40AF). Keep the brass desk lamp, oak wood desk grain, charcoal notebook, brass pen, beige napkin, potted plant, plaster wall, window mullion, lighting, and camera framing completely identical to the reference image. Natural documentary photograph, no readable text, no logos, no brand names.
- **Step 2 (`s2_clock`):**
  > Add a small round vintage brass mechanical desk clock standing on the upper-left part of the oak desk near the lamp base. Keep the cobalt blue mug, brass desk lamp, charcoal notebook, brass pen, beige napkin, potted plant, plaster wall, window mullion, lighting, and camera framing completely identical to the reference image. Natural documentary photograph, no readable text, no logos, no brand names.
- **Step 3 (`s3_notebook`):**
  > Change only the closed charcoal-grey notebook cover to dark olive-green textured linen with a stitched spine. Keep the brass clock, cobalt blue mug, brass desk lamp, brass pen, beige napkin, potted plant, plaster wall, window mullion, lighting, and camera framing completely identical to the reference image. Natural documentary photograph, no readable text, no logos, no brand names.
- **Step 4 (`s4_carafe`):**
  > Add a small clear glass carafe half-filled with water standing on the oak desk just behind and to the left of the cobalt blue mug, casting a subtle caustic light highlight to the right. Keep the brass clock, cobalt blue mug, olive linen notebook, brass desk lamp, brass pen, beige napkin, potted plant, plaster wall, window mullion, lighting, and camera framing completely identical to the reference image. Natural documentary photograph, no readable text, no logos, no brand names.
- **Step 5 (`s5_napkin`):**
  > Change only the folded beige linen napkin in the lower-right foreground to warm burnt terracotta linen (#C2410C). Keep the glass water carafe, brass clock, cobalt blue mug, olive linen notebook, brass desk lamp, brass pen, potted plant, plaster wall, window mullion, lighting, and camera framing completely identical to the reference image. Natural documentary photograph, no readable text, no logos, no brand names.

---

## Round 3: Stylized Game Asset + Transparent Cutout & `alpha=0` RGB Noise Test (3 model runs + 1 NB3 `Image Extract`)

- **Models:** `Nano Banana 3` (Thinking High), `Nano Banana 2.1`, `Nano Banana Pro`
- **Outputs:** `r3_nb3`, `r3_nb21`, `r3_nbpro`, plus NB3 `Image Extract` RGBA PNG layers (`r3_nb3_extract_layer_*.png`)
- **Prompt (identical across all 3 models):**
  > Stylized 2D hand-painted cozy indie game prop illustration of an ornate brass-and-glass tabletop espresso alchemy brewer with glowing amber coffee glass, copper pressure dial, tiny steam puff, and warm wood base, three-quarter isometric view, clean dark brown ink outlines and warm gouache shading, centered on a solid flat pure white background, sharp clean silhouette, game UI asset, no readable text, no logos, no brand names.

---

## Round 4a: Exact HEX Brand Color + Crisp Typography (1 run per model = 3 outputs)

*(Deliberate typography-accuracy test exception to the standard "no readable text" prompt suffix — testing exact brand HEX matching and spelling across models.)*

- **Models:** `Nano Banana 3` (Thinking High), `Nano Banana 2.1`, `Nano Banana Pro`
- **Outputs:** `r4a_nb3`, `r4a_nb21`, `r4a_nbpro`
- **Prompt (identical across all 3 models):**
  > Flat vector-style modern software launch badge graphic on a solid deep plum background (exact hex color #4A2545), framed by a bold crisp rounded rectangle border in warm marigold yellow (exact hex color #F6C945), with centered bold clean geometric sans-serif cream-white typography reading exactly "SOLO BUILD LAB" on the first line and smaller crisp marigold yellow typography reading "VERSION 3.0" underneath, plus a minimal solid marigold yellow lightning-bolt icon centered above the text. Razor-sharp edges, flat graphic design, no gradients, no extra watermarks, no extra filler text.

---

## Round 4b: Spatial Light-Source Relight (1 run per model from `base_desk.jpg` = 3 outputs)

- **Models:** `Nano Banana 3` (Thinking High), `Nano Banana 2.1`, `Nano Banana Pro`
- **Reference:** `raw/base_desk.jpg` (same single uploaded image for all 3 models)
- **Outputs:** `r4b_nb3`, `r4b_nb21`, `r4b_nbpro`
- **Prompt (identical across all 3 models):**
  > Move the switched-on brass articulated desk lamp from the left side of the oak desk to the right side of the oak desk, facing left. Keep the off-white ceramic mug, charcoal notebook, brass pen, folded beige napkin, potted pothos plant, oak wood table, and plaster wall in their exact positions, and naturally recalculate every shadow, specular highlight, and warm golden reflection across the table, mug, notebook, and wall so the light now shines from the right toward the left. Natural unretouched documentary photograph, 35mm lens, no readable text, no logos, no brand names.
