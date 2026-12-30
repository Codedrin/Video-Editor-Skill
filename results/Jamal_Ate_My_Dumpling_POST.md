# Jamal_Ate_My_Dumpling: YouTube Shorts post kit

**Video:** `results/Jamal_Ate_My_Dumpling.mp4` (37.5 s, 1080×1920, −14.0 LUFS)
**Thumbnail:** `results/Jamal_Ate_My_Dumpling_thumbnail.jpg`
**Format:** DOCUMENTARY / storytime (AI narrator na si Michael + totoong audio), gaya ng Speed_Teaches_Selfie
**Source:** `results/clips/japan_picks/09_Jamal_Ate_My_Dumpling.mp4` (360p → AI upscale)
**Music:** "Sahara" (mahina, ~−25 LUFS, naka-duck sa salita). ⚠️ May copyright; tingnan ang Studio → Content → Restrictions.

Naka-schedule: **Jan 2, 2027, 8:00 AM PH** (public). Video ID: `5L19hWojTRE`, https://youtube.com/shorts/5L19hWojTRE

**Kuwento:**
- Hook: "iShowSpeed's dumpling suddenly disappeared, and he blamed Jamal." + "WHO ATE THE DUMPLING?" 🥟
- "During a car ride in Japan, Speed was eating dumplings." → "Where did my dumpling go?" / "Did it fall down?" / "Chad, did I have a dumpling?"
- "Then he looked at Jamal." → split screen: "Jamal ate my dumpling, bro." ↔ Jamal: "I didn't. What are you talking about?" → "He stole my piece of dumpling." ↔ "I don't know dumpling."
- "But then, something nobody expected happened." → "Oh, it's another one." → "Henry bought me another one. What? What is this?"
- "Their driver, Henry, had bought him a brand new one." → "Thank you, Henry." → ending *THANK YOU, HENRY* 🙏 (loop)

## Title
Speed thought Jamal ate his dumpling… 🥟😭

## Description
Speed's dumpling disappeared in the car and he blamed Jamal 😭🥟 …but nobody expected what happened next 🙏

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #jamal #japan #ishowspeedjapan #speedirl #funny #shorts

## Tags
ishowspeed, speed, jamal, ishowspeed jamal, ishowspeed japan, speed japan, speed dumpling, ishowspeed funny moments, speed irl, speed shorts

## Pinned comment
Did Jamal really eat it? 🤔 Yes or no? 👇

Paano gawin ulit:
0. Gawin ang narration gamit ang `python/tts.py` (nasa docstring ng build script ang mga linya).
1. `python3 results/Jamal_Ate_My_Dumpling.build_source.py`
2. `python3 python/edit.py all raw-videos/Jamal_Ate_My_Dumpling_cut.mp4 --name Jamal_Ate_My_Dumpling --fit crop --words <words_cut.json> --hold-end 1.5 --ending "THANK YOU HENRY" --freeze-end --plan-only`
3. `python3 results/Jamal_Ate_My_Dumpling.author_plan.py` tapos `python3 python/edit.py render --name Jamal_Ate_My_Dumpling`
