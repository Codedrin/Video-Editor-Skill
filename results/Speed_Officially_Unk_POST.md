# Speed_Officially_Unk: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Speed_Officially_Unk.mp4` (57.2 s, 1080×1920, HD mula sa 1440p, walang upscale)
**Thumbnail:** `results/Speed_Officially_Unk_thumbnail.jpg`
**Naka-schedule:** Jan 6, 2027 8:00 AM PH, Public. YouTube ID `nin8U1KoDYw` (https://youtube.com/shorts/nin8U1KoDYw)
**Source:** Dubai New Year's Eve stream (Google Drive, `raw-videos/drive_irl/irl.webm`)
**Style:** documentary/commentary. Si KAI (original 2D anime narrator) ang nagkukuwento gamit ang boses na Puck. May pill captions para sa narration at dilaw na quotes para sa totoong sinabi.
**Kuwento:** Nalaman ni Speed na magiging 18 si Jamal, at 22 naman siya: "I'm Unk", "he never had a girlfriend", "Is Unk 25 plus?".
**Music:** NEON BLADE — MoonDeity (mahina, naka-duck sa ilalim ng boses)

## Title
Speed is officially Unk 👴😂

Alternatives:
- Speed found out Jamal is turning 18 😂
- "I'm officially Unk" 👴
- Is Unk 25 plus? 🤔

## Description
```
iShowSpeed is turning 22 and Jamal is turning 18… so Speed is officially Unk 👴😂 "Wait, is Unk 25 plus or no?"

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #unk #jamal #dubai #newyear #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed unk, speed unk, ishowspeed jamal, ishowspeed 22, ishowspeed dubai, speed irl, ishowspeed funny moments, speed shorts

## Pinned comment
At what age do you become Unk? 👴👇

## Paalala
- Huwag galawin ang Short sa loob ng 24–48 oras pagkatapos ma-publish.
- Tingnan ang Studio → Content → Restrictions para sa copyright claim ng music.

Paano gawin ulit:
0. Narration: `editor.docbuild.narrate()` (voice am_puck; nasa docstring ng build script ang mga linya).
1. `python3 results/Speed_Officially_Unk.build_source.py`
2. `python3 python/edit.py all raw-videos/Speed_Officially_Unk_cut.mp4 --name Speed_Officially_Unk --fit crop --words <words_cut.json> --hold-end 1.5 --ending "UNK STATUS: CONFIRMED" --freeze-end --plan-only`
3. `python3 results/Speed_Officially_Unk.author_plan.py` tapos `python3 python/edit.py render --name Speed_Officially_Unk`
