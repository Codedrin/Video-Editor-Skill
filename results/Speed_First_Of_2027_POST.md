# Speed_First_Of_2027: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Speed_First_Of_2027.mp4` (56.4 s, 1080×1920, HD mula sa 1440p, walang upscale)
**Thumbnail:** `results/Speed_First_Of_2027_thumbnail.jpg`
**Naka-schedule:** Jan 7, 2027 8:00 AM PH, Public. YouTube ID `cf-9-ZMAcVI` (https://youtube.com/shorts/cf-9-ZMAcVI)
**Source:** Dubai New Year's Eve stream (Google Drive, `raw-videos/drive_irl/irl.webm`)
**Style:** documentary/commentary. Si KAI (original 2D anime narrator) ang nagkukuwento gamit ang boses na Puck. May pill captions para sa narration at dilaw na quotes para sa totoong sinabi.
**Kuwento:** "Haven't showered since last year", unang bark, flashback sa backflip, unang SIUUU ng 2027, tapos "Habibi".
**Music:** Murder In My Mind — Kordhell (mahina, naka-duck sa ilalim ng boses)

## Title
Speed's first SIUUU of 2027 🐐

Alternatives:
- Speed hasn't showered since last year 💀
- First bark of the year 😭
- Speed did all his firsts of 2027 🐐

## Description
```
iShowSpeed started 2027 with all his firsts… first backflip, first bark, first SIUUU 🐐 (and he "hasn't showered since last year" 💀)

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #siuuu #dubai #newyear #speedirl #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed siuuu, speed siu, ishowspeed bark, ishowspeed dubai, ishowspeed new year, speed irl, ishowspeed funny moments, speed shorts

## Pinned comment
What's YOUR first thing of 2027? 😂👇

## Paalala
- Huwag galawin ang Short sa loob ng 24–48 oras pagkatapos ma-publish.
- Tingnan ang Studio → Content → Restrictions para sa copyright claim ng music.

Paano gawin ulit:
0. Narration: `editor.docbuild.narrate()` (voice am_puck; nasa docstring ng build script ang mga linya).
1. `python3 results/Speed_First_Of_2027.build_source.py`
2. `python3 python/edit.py all raw-videos/Speed_First_Of_2027_cut.mp4 --name Speed_First_Of_2027 --fit crop --words <words_cut.json> --hold-end 1.5 --ending "FIRSTS OF 2027" --freeze-end --plan-only`
3. `python3 results/Speed_First_Of_2027.author_plan.py` tapos `python3 python/edit.py render --name Speed_First_Of_2027`
