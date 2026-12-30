# Jamal_Dumpling_Stickman: YouTube Shorts post kit (SAMPLE ng bagong format)

**Video:** `results/Jamal_Dumpling_Stickman.mp4` (37.5 s, 1080×1920, −14.0 LUFS)
**Thumbnail:** `results/Jamal_Dumpling_Stickman_thumbnail.jpg`
**Format:** COMMENTARY na may **3D STICKMAN narrator** (bago). Sa halip na tao sa gilid, isang 3D stickman
(orihinal na disenyo: puti, itim na outline, dilaw na cap) sa kaliwang ibaba ang nagkukuwento.
- Bumubuka ang bibig ayon sa boses ni Michael (`python/editor/stickman.py` → `env`).
- Kumukumpas habang nagsasalita; kumukurap; nakaharap sa video.
- Mga gesture: point, pointLeft, shrug, shock, wave, facepalm, laugh, think (may kasamang ekspresyon ng mukha).
- Component: `renderer/src/components/Stickman.tsx` (Remotion + three.js). Plan field: `stickman: [...]`.

**Paalala:** Parehong kuwento at footage ito ng `Jamal_Ate_My_Dumpling` (naka-schedule na sa Jan 2).
Huwag i-upload pareho; sample lang ito para makita ang bagong format.

Paano gawin ulit:
1. Patakbuhin muna ang Jamal_Ate_My_Dumpling (build_source → edit.py all --plan-only → author_plan).
2. `python3 results/Jamal_Dumpling_Stickman.author_plan.py`
3. `python3 python/edit.py render --name Jamal_Dumpling_Stickman`
