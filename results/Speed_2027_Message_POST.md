# Speed_2027_Message: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Speed_2027_Message.mp4` (62.7 s, 1080×1920, HD mula sa 1440p, walang upscale)
**Thumbnail:** `results/Speed_2027_Message_thumbnail.jpg`
**Naka-schedule:** Jan 8, 2027 8:00 AM PH, Public. YouTube ID `R7PDZIvSiZs` (https://youtube.com/shorts/R7PDZIvSiZs)
**Source:** Dubai New Year's Eve stream (Google Drive, `raw-videos/drive_irl/irl.webm`)
**Style:** documentary/commentary. Si KAI (original 2D anime narrator) ang nagkukuwento gamit ang boses na Puck. May pill captions para sa narration at dilaw na quotes para sa totoong sinabi.
**Kuwento:** Mensahe ni Speed sa fans bago mag-2027 ("Set a goal... write it down and focus on it... you made it past GTA 6"), tapos "Please God, give me a girlfriend", at binasa niya ang mga wish ng chat.
**Music:** Headlights (ultra slowed) — Alok & Alan Walker feat. KIDDO (mahina, naka-duck sa ilalim ng boses)

## Title
Speed's message for 2027 🙏

Alternatives:
- "Please God, give me a girlfriend" 😭
- Speed's New Year message to his fans 🙏
- Write it down and focus on it 🔥

## Description
```
Right before 2027, iShowSpeed stopped joking around: "Set a goal. Write it down and focus on it." 🙏 …then he made a wish of his own 😭

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #motivation #newyear2027 #dubai #goals #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed motivation, ishowspeed message, ishowspeed new year, speed goals 2027, ishowspeed girlfriend, ishowspeed dubai, speed irl, speed shorts

## Pinned comment
What's your goal for 2027? Write it down 👇🙏

## Paalala
- Huwag galawin ang Short sa loob ng 24–48 oras pagkatapos ma-publish.
- Tingnan ang Studio → Content → Restrictions para sa copyright claim ng music.

Paano gawin ulit:
0. Narration: `editor.docbuild.narrate()` (voice am_puck; nasa docstring ng build script ang mga linya).
1. `python3 results/Speed_2027_Message.build_source.py`
2. `python3 python/edit.py all raw-videos/Speed_2027_Message_cut.mp4 --name Speed_2027_Message --fit crop --words <words_cut.json> --hold-end 1.5 --ending "WRITE IT DOWN" --freeze-end --plan-only`
3. `python3 results/Speed_2027_Message.author_plan.py` tapos `python3 python/edit.py render --name Speed_2027_Message`
