TEXT = """ONE FORMULA, SAME FACE
1 Freeze ANCHOR, paste verbatim; edit slots only. Anchor changed = discard set, regenerate, never patch.
ANCHOR "Mara 34: oval face, wide cheeks, narrow chin; almond brown eyes 1 width apart, straight thick brows/nose, full lip, mole left jaw; olive porous skin; black centre-part, flat hairline."
2 LOCK: "35mm photo, 85mm f/2.8, grain; cream/sage/rust only; key camera-left 45°, 3200K warm, right rim, low contrast."
3 [ANCHOR]+[LOCK]+[POSE standing][WARDROBE rust coat][SCENE market][CAMERA waist-up eye-level]; defaults shown, change 1 slot/image, wardrobe in palette. New face: new ANCHOR, same rest.
4 Mara x3, ANCHOR+LOCK: rust coat dawn market waist-up; sage sweater rain window close-up gaze left; cream shirt night train 3/4 profile.
5 QC fail: eye shape/spacing, mole, hairline moved; key not left/warm; off-palette; hands ≠5 fingers; plastic skin. Regenerate frozen; 2nd fail drop scene, never edit ANCHOR.
6 Thumbnail all 3, squint: one woman, or scrap set."""

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
print(TEXT)
print(len(TEXT) + 1)
