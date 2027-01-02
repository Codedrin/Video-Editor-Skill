# Speed_Burj_Khalifa: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Speed_Burj_Khalifa.mp4` (52.9 s, 1080×1920, HD mula sa 1440p, walang upscale)
**Thumbnail:** `results/Speed_Burj_Khalifa_thumbnail.jpg`
**Naka-schedule:** Jan 3, 2027 8:00 AM PH, Public. YouTube ID `CyrFX8d7anA` (https://youtube.com/shorts/CyrFX8d7anA)
**Source:** Dubai New Year's Eve stream (Google Drive, `raw-videos/drive_irl/irl.webm`)
**Style:** documentary/commentary. Si KAI (original 2D anime narrator) ang nagkukuwento gamit ang boses na Puck. May pill captions para sa narration at dilaw na quotes para sa totoong sinabi.
**Kuwento:** Pagkatapos ng fireworks, ipinakita sa Burj Khalifa ang sariling brand ni Speed (Balun). "It's me on a Burj Khalifa!" "I just hopped on a Burj Khalifa!" (x3).
**Music:** Can You Feel My Heart — Bring Me The Horizon (Giga Chad) (mahina, naka-duck sa ilalim ng boses)

## Title
iShowSpeed's face on the Burj Khalifa 😱🇦🇪

Alternatives:
- Speed didn't expect this in Dubai 😱
- The Burj Khalifa surprised Speed 🏙️
- Speed is on the Burj Khalifa 🔥

## Description
```
After the New Year's fireworks in Dubai, the Burj Khalifa showed something iShowSpeed never expected 😱 "I just hopped on a Burj Khalifa!" 🔥

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #dubai #burjkhalifa #newyear #speedirl #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed dubai, burj khalifa, speed burj khalifa, ishowspeed new year, speed irl, dubai new year 2027, ishowspeed funny moments, speed shorts

## Pinned comment
What would you do if YOUR face was on the Burj Khalifa? 👀👇

## Paalala
- Huwag galawin ang Short sa loob ng 24–48 oras pagkatapos ma-publish.
- Tingnan ang Studio → Content → Restrictions para sa copyright claim ng music.

Paano gawin ulit:
0. Narration: `editor.docbuild.narrate()` (voice am_puck; nasa docstring ng build script ang mga linya).
1. `python3 results/Speed_Burj_Khalifa.build_source.py`
2. `python3 python/edit.py all raw-videos/Speed_Burj_Khalifa_cut.mp4 --name Speed_Burj_Khalifa --fit crop --words <words_cut.json> --hold-end 1.5 --ending "SPEED ON THE BURJ" --freeze-end --plan-only`
3. `python3 results/Speed_Burj_Khalifa.author_plan.py` tapos `python3 python/edit.py render --name Speed_Burj_Khalifa`
