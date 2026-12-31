import os
from pathlib import Path

p = Path('/output/entry.txt')
p.write_text("Honestly, I saw you waving, but in eleven years on Route 42 nobody has ever waved at me just to say hi, so I panicked, honked twice like an idiot, and drove off before you could see me blush.", encoding='utf-8')
os.chmod(p, 0o644)
