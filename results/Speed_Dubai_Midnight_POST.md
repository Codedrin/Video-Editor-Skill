# Speed_Dubai_Midnight: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Speed_Dubai_Midnight.mp4` (59.9 s, 1080×1920, HD mula sa 1440p, walang upscale)
**Thumbnail:** `results/Speed_Dubai_Midnight_thumbnail.jpg`
**Naka-schedule:** Jan 5, 2027 8:00 AM PH, Public. YouTube ID `wpS2_WU5VYQ` (https://youtube.com/shorts/wpS2_WU5VYQ)
**Source:** Dubai New Year's Eve stream (Google Drive, `raw-videos/drive_irl/irl.webm`)
**Style:** documentary/commentary. Si KAI (original 2D anime narrator) ang nagkukuwento gamit ang boses na Puck. May pill captions para sa narration at dilaw na quotes para sa totoong sinabi.
**Kuwento:** Countdown sa Burj Khalifa, backflip ni Speed pagpatak ng 2027 (ipinangako niya kay Jamal), fireworks, at ang reaksyon niya.
**Music:** Live Another Day — Kordhell (mahina, naka-duck sa ilalim ng boses)

## Title
How Speed started 2027 in Dubai 🎆

Alternatives:
- Speed's first backflip of 2027 🎆
- Speed promised Jamal a backflip at midnight 😳
- Midnight at the Burj Khalifa 🇦🇪

## Description
```
iShowSpeed promised Jamal a backflip at midnight… and he actually did it in front of the Burj Khalifa 🎆 "I don't believe it right now" 🔥

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #dubai #burjkhalifa #newyear2027 #fireworks #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed dubai, ishowspeed new year, burj khalifa fireworks, speed backflip, ishowspeed backflip, dubai new year 2027, ishowspeed jamal, speed shorts

## Pinned comment
Where did YOU watch the New Year countdown? 🎆👇

## Paalala
- Huwag galawin ang Short sa loob ng 24–48 oras pagkatapos ma-publish.
- Tingnan ang Studio → Content → Restrictions para sa copyright claim ng music.

Paano gawin ulit:
0. Narration: `editor.docbuild.narrate()` (voice am_puck; nasa docstring ng build script ang mga linya).
1. `python3 results/Speed_Dubai_Midnight.build_source.py`
2. `python3 python/edit.py all raw-videos/Speed_Dubai_Midnight_cut.mp4 --name Speed_Dubai_Midnight --fit crop --words <words_cut.json> --hold-end 1.5 --ending "HAPPY 2027" --freeze-end --plan-only`
3. `python3 results/Speed_Dubai_Midnight.author_plan.py` tapos `python3 python/edit.py render --name Speed_Dubai_Midnight`
