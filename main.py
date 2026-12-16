import os

TEXT = """1. 0-2 min: Ladle out 750 ml (3 cups, about 1/3 pot) into a bowl; keep it.
2. 2-5 min: Add 750 ml hot unsalted water, 400 g frozen peas/corn or drained unsalted beans, 1 tsp sugar.
3. 5-12 min: Simmer 7 minutes; taste. Still salty? Swap another 250 ml soup for 250 ml water, simmer 3 minutes.
4. 12-15 min: Stir in 1 tbsp lemon juice/vinegar and 2 tbsp olive oil/butter; simmer 2 minutes, add herbs if available.
5. Serve; freeze reserved salty soup to season a future unsalted batch.
Why it works: Replacing broth truly lowers salt concentration; acid and fat rebalance flavour.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
