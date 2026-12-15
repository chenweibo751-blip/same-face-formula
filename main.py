#!/usr/bin/env python3
"""One reusable AI-image formula: same face, same style, same light, any scene."""
import os
from pathlib import Path

ENTRY = """ONE FORMULA, SAME FACE — paste verbatim, change only [SLOTS]
LOCK (never reword/reorder; wording drift = face drift): "Mara Vale, 32, oval face, high cheekbones, straight nose, amber almond eyes, thick dark brows, small mole left cheek, full lips, chin-length black bob with blunt fringe, warm olive skin, no makeup look"
STYLE LOCK: "photoreal editorial portrait, 85mm f/2, shallow depth, fine film grain, muted teal-and-amber grade, matte skin, sharp catchlights"
LIGHT LOCK: "soft window key light camera-left 45°, gentle fill, warm rim, golden-hour 3200K, soft shadows, no flash, no neon"
TEMPLATE: [LOCK] + [STYLE] + [LIGHT] + "wearing [OUTFIT], [ACTION/EXPRESSION], in [SCENE], [SHOT: close-up/medium/wide], looking [GAZE]" + NEGATIVE: "different person, changed age/ethnicity/hairstyle, extra mole, beauty filter, plastic skin, cartoon, deformed hands, text, watermark"
SETTINGS: same seed + same face-reference image (front, neutral, plain bg) every generation; identity/face weight 0.8-0.9, style weight 0.5, denoise 0.35-0.45 for edits; 4:5, upscale last, never re-roll seed to fix a scene — fix the slot.
3 SCENES (only slots change): 1) CLOSE-UP: cream knit, slight smile, sunlit café window, gaze at camera. 2) MEDIUM: rust trench, holding coffee, rainy Lisbon street, gaze left, wet reflections kept muted teal-amber. 3) WIDE: navy suit, arms crossed, brutalist office at dusk, gaze at camera, Mara 1/3 frame, face still readable.
REUSE: swap Mara's LOCK block once for your character (age+face geometry+eyes+brows+1 unmistakable mark+hair+skin), keep STYLE/LIGHT/settings frozen; new outfit/scene/shot = new slot values only.
CHECK BEFORE ACCEPT (reject if any fail): □ LIKENESS: mole side, eye/brow shape, nose, bob+fringe match reference at 100% zoom, age ±2y □ LIGHT: key still camera-left, warm 3200K, soft shadow edge, catchlight position unchanged □ PALETTE: teal shadows/amber skin, no saturation or neon creep, skin not orange/grey □ STYLE: grain, matte skin, 85mm compression present; no filter/cartoon drift. Fix one variable per retry; two fails = lower denoise, raise face weight 0.05.
"""
def _validate_entry(entry):
    """校验 ENTRY 结构完整，避免提交时缺字段才被 check 拦下。"""
    text = entry if isinstance(entry, str) else str(entry.get("title", "")) + str(entry.get("description", ""))
    if not text.strip():
        raise ValueError("ENTRY must not be empty")
    if "[SLOTS]" not in text and "SLOT" not in text.upper():
        raise ValueError("ENTRY must keep the [SLOTS] placeholder")
    return True


if __name__ == "__main__":
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output" if Path("/output").exists() else "."))
    _validate_entry(ENTRY)
    out.mkdir(parents=True, exist_ok=True); (out / "entry.txt").write_text(ENTRY)
    os.chmod(out / "entry.txt", 0o644)
    print(ENTRY); print(f"[{len(ENTRY)} chars -> {out/'entry.txt'}]")
