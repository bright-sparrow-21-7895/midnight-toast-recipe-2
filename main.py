"""Midnight PB&J Taco Toast for make.fun's The Midnight Toast Recipe Contest.

One slice of bread, four pantry ingredients, folded and fried in a pan.
The entry text is written verbatim to /output/entry.txt, no trailing newline.
"""

import os

ENTRY = """Midnight PB&J Taco Toast

One slice of soft white bread, spread thick with peanut butter on one half and strawberry jam on the other — then fold it in half like a taco and crimp the open edge with a fork so the jam can't escape. Melt a knob of butter in a hot pan, fry the folded toast 1 minute a side until golden and crackling, and dust with cinnamon while it sizzles. The jam goes molten, the peanut butter turns silky, and the outside shatters like a churro. Eat it over the sink, warm and dripping, in four bites. No plate, no washing up — just midnight, folded in half."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
