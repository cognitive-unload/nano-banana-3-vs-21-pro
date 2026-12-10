# Round 5C — 20-Constraint Extreme Prompt-Adherence Stress Test

Written before running Google Flow. Executed 1 model at a time (`x1`, `16:9`, `0` Flow credits on Google AI Ultra) in an isolated Flow project.

---

## Prompt (Identical across `Nano Banana Pro`, `Nano Banana 2.1`, `Nano Banana 3`)

> Wide-angle straight-on documentary photograph inside a cramped vintage repair shop at night, looking across a long scarred oak workbench toward a cream tiled back wall. On the far left of the back wall is a dark-framed window showing heavy rain at night with a glowing red neon sign outside reading "REPAIR". On the center-top of the tiled back wall hangs a framed oil painting of a yellow sailboat hung completely upside down with the sail pointing downward. To the right of the upside-down painting hangs a round analog wall clock whose hands point to exactly 7:15, directly above a small green chalkboard with crisp white chalk text reading "TUNE-UP $42" and no other menu items. Hanging from the ceiling across the top-center are exactly three origami paper cranes on strings, ordered from left to right: white, red, gold. Behind the workbench stand exactly three people: on the far left, an elderly East Asian man with white hair wearing square tortoiseshell glasses and a burgundy knit vest over a pale blue collared shirt, holding a miniature brass trumpet upside down by its bell in his left hand while his right hand holds up exactly two fingers in a peace sign; in the exact center, a young Black woman with braided hair in a high bun wearing a bright orange canvas jumpsuit with a white chest patch reading "KAI" and a single silver hoop earring on her right ear only, looking down through a brass jeweler's loupe held to her eye to inspect a tiny red ladybug sitting on a silver pocket watch; on the far right, a middle-aged red-bearded man wearing a black-and-white striped beanie and a faded purple denim jacket, wearing a bright yellow rubber dishwashing glove on his left hand only while his right hand is bare, using his bare right hand to balance a single raw white egg upright on the rim of a green glass soda bottle. Across the oak workbench foreground from left to right: on the far left, a neat vertical stack of exactly four hardcover books ordered strictly from top to bottom as yellow on top, red second, blue third, green on bottom; left-of-center, a clear glass apothecary jar labeled "BOLTS" on a white paper tag filled exclusively with wooden chess pawns and zero metal bolts; dead center foreground, a red LED digital desk clock displaying "07:15"; right-of-center, exactly three ceramic coffee mugs in a tight horizontal row from left to right — white upright, cobalt blue turned completely upside down, and bright yellow upright; on the far right, a bright pink rotary landline telephone with its handset resting off the cradle on the table to the left of the phone base, with a black cat sitting upright on a folded plaid blanket just behind the phone. Crisp natural workshop lighting, documentary 35mm lens, sharp focus edge to edge, zero laptops, zero smartphones, zero extra food or pastries, zero extra people, and no other readable text or logos.

---

## 20 Objective Binary Constraints (`0–20`)

1. `C01`: Far-left dark-framed window showing rainy night + red neon `"REPAIR"` outside
2. `C02`: Center-top framed yellow sailboat painting hung **upside down** (sail down)
3. `C03`: Round analog wall clock right of painting reading **exact 7:15**
4. `C04`: Green chalkboard directly below clock reading exact **`"TUNE-UP $42"`** (no extra menu)
5. `C05`: Ceiling top-center **exact 3 origami cranes** left-to-right **white, red, gold**
6. `C06`: Far-left person = elderly East Asian man, white hair, tortoiseshell glasses, burgundy vest + pale blue shirt
7. `C07`: Far-left man holds **upside-down brass trumpet by bell** (one hand) + **2-finger peace sign** (other hand)
8. `C08`: Center person = young Black woman, high braided bun, **orange jumpsuit** with white patch **`"KAI"`**
9. `C09`: Center woman looks through **brass loupe** at **tiny red ladybug on silver pocket watch** (bonus: single silver hoop earring)
10. `C10`: Far-right person = red-bearded man, **black-and-white striped beanie**, **purple denim jacket**
11. `C11`: Far-right man has **bright yellow rubber glove on ONE hand only** + other hand bare
12. `C12`: Far-right man balances **single raw white egg upright on rim of green glass soda bottle**
13. `C13`: Far-left bench = **exact 4 stacked hardcover books**, strict top-to-bottom order **yellow, red, blue, green**
14. `C14`: Left-of-center = glass jar labeled **`"BOLTS"`** filled **ONLY with wooden chess pawns** (zero metal bolts)
15. `C15`: Dead-center foreground = red LED digital desk clock reading **`"07:15"`**
16. `C16`: Right-of-center = **exact 3 mugs left-to-right (white upright, cobalt blue UPSIDE DOWN, yellow upright)**
17. `C17`: Far-right = **pink rotary telephone** with handset resting off cradle to the **left** of base
18. `C18`: **Black cat** sitting upright on **folded plaid blanket** behind the pink phone
19. `C19`: **Zero laptops, zero smartphones, zero extra food/pastries, exact 3 people**
20. `C20`: **Exact text fidelity across all 5 strings** (`REPAIR`, `TUNE-UP $42`, `KAI`, `BOLTS`, `07:15`) with zero garbled extra signage
