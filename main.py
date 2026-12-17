import os

TEXT = """Perfect Iced Matcha Latte (1 tall glass, about 460 g)
4 g ceremonial-grade matcha
60 g water at 75 C
180 g cold whole milk
12 g honey (or 10 g sugar)
1 g fine sea salt (a pinch, wakes up the sweetness)
120 g ice cubes

Sift the matcha into a bowl so no clumps survive. Add the 75 C water and whisk in a fast W motion for 20 seconds, until glossy with fine foam. Stir the honey and salt into the cold milk until dissolved (oat milk works at the same 180 g). Fill a tall glass with the ice, pour in the sweetened milk, then slowly pour the matcha over the back of a spoon so it floats as a green layer on top. Stir once before drinking.

Tip: keep the ratio near 1 part matcha to 15 parts water, and never use boiling water -- 75 C keeps the colour vivid and the flavour sweet, not bitter."""

try:
    os.makedirs('/output', exist_ok=True)
    path = '/output/entry.txt'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(TEXT)
except OSError:
    os.makedirs('output', exist_ok=True)
    path = 'output/entry.txt'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(TEXT)
print(path)
print(TEXT)
print(len(TEXT), 'chars')
