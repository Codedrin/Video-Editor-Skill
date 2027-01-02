# Speed_100M_Goal: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Speed_100M_Goal.mp4` (48.6 s, 1080×1920, HD mula sa 1440p, walang upscale)
**Thumbnail:** `results/Speed_100M_Goal_thumbnail.jpg`
**Naka-schedule:** Jan 4, 2027 8:00 AM PH, Public. YouTube ID `eO26Dd_mXQ4` (https://youtube.com/shorts/eO26Dd_mXQ4)
**Source:** Dubai New Year's Eve stream (Google Drive, `raw-videos/drive_irl/irl.webm`)
**Style:** documentary/commentary. Si KAI (original 2D anime narrator) ang nagkukuwento gamit ang boses na Puck. May pill captions para sa narration at dilaw na quotes para sa totoong sinabi.
**Kuwento:** Nagtawaran si Speed sa sarili niyang goal para sa 2027: 100M → "too far" → 75M → 80M → 100M subs. May malalaking numero sa screen habang nagtatawaran, tapos inasar si Jamal ("you're losing weight").
**Music:** METAMORPHOSIS — INTERWORLD (mahina, naka-duck sa ilalim ng boses)

## Title
Speed's 2027 goal is insane 🤯

Alternatives:
- Speed wants 100 MILLION subs in 2027 🤯
- Speed negotiated with himself 😂
- 100M or nothing 🔥

## Description
```
Minutes before midnight in Dubai, iShowSpeed set his goal for 2027… 100M? 75M? 80M? 😂 "I don't even know why I said that" 🤯

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #dubai #100million #newyear #speedirl #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed 100 million, speed subscribers, ishowspeed goal 2027, ishowspeed dubai, speed irl, ishowspeed jamal, ishowspeed funny moments, speed shorts

## Pinned comment
Will Speed hit 100M subs in 2027? YES or NO 👇

## Paalala
- Huwag galawin ang Short sa loob ng 24–48 oras pagkatapos ma-publish.
- Tingnan ang Studio → Content → Restrictions para sa copyright claim ng music.

Paano gawin ulit:
0. Narration: `editor.docbuild.narrate()` (voice am_puck; nasa docstring ng build script ang mga linya).
1. `python3 results/Speed_100M_Goal.build_source.py`
2. `python3 python/edit.py all raw-videos/Speed_100M_Goal_cut.mp4 --name Speed_100M_Goal --fit crop --words <words_cut.json> --hold-end 1.5 --ending "100M OR NOTHING" --freeze-end --plan-only`
3. `python3 results/Speed_100M_Goal.author_plan.py` tapos `python3 python/edit.py render --name Speed_100M_Goal`
