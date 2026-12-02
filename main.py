from pathlib import Path

TEXT = """XO Lap Cheong Fried Rice (for 2)
400g cold cooked jasmine rice, loosened; 80g lap cheong (cured sausage), 5mm dice; 2 eggs+pinch salt, beaten; 120g gai lan (Chinese broccoli), 2cm; 3 spring onions, whites/greens split; 3 garlic, minced; 15g ginger, julienned; 1 red chilli, sliced.
Sauce: 2 tbsp XO, 1 tbsp soy, 2 tsp Shaoxing, 1 tsp sugar, 1/2 tsp white pepper, 1 tsp sesame oil.
1. Smoking wok, 1 tbsp oil: sausage 90 sec, edges crisp in its fat; lift out.
2. Medium-high: eggs 30 sec into soft ribbons; lift out.
3. High, 1 tbsp oil: garlic/ginger/chilli/whites 20 sec; gai lan 60 sec till vivid.
4. Rice one layer 45 sec, toss, press 45 sec (smoky crisp grains). Sauce round wok edge; toss 60 sec.
5. Return sausage/egg/greens; toss 30 sec. Deep salty-sweet, peppery, bitter greens.
Variations: 150g prawns, 60 sec/side; or 150g mushrooms+mushroom XO (vegetarian).
Tips: 1) Day-old dry rice; fresh: tray 30 min. 2) Don't crowd wok-steam=soggy; batch. 3) Sauce last round hot edge, never pooled.
"""

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
