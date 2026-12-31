# Speed_Anime_School_Bully: YouTube Shorts post kit

**Video:** `results/Speed_Anime_School_Bully.mp4` (54.6 s, 1080×1920, −14.3 LUFS)
**Thumbnail:** `results/Speed_Anime_School_Bully_thumbnail.jpg`
**Format:** COMMENTARY na si **KAI** ang nagkukuwento: orihinal na 2D anime-style mascot ng dailyidols
(AI-generated gamit ang open anime model: `python/char_gen.py` seed 21 → `python/char_cutout.py` → `renderer/public/chars/kai_base.png`).
Bumubuka ang bibig ayon sa boses, kumukurap, at nagre-react na may emoji. Boses: Kokoro **am_puck**.
Component: `renderer/src/components/AnimeNarrator.tsx` (`stickman: [{..., "char": "kai"}]`).
**Source:** `results/clips/japan_picks/18_Anime_High_School_Bullies.mp4` (360p → AI upscale)
**Music:** "Close Eyes" (mahina, ~−25 LUFS, naka-duck sa salita). ⚠️ May copyright; tingnan ang Studio → Content → Restrictions.

Naka-schedule: **Dec 31, 2026, 10:00 AM PH** (public). Video ID: `4QxHyDcRzb0`, https://youtube.com/shorts/4QxHyDcRzb0

**Kuwento:**
- Hook (flash-forward): "iShowSpeed walked into an anime high school in Japan, and saw something he couldn't ignore." + *SPEED VS ANIME BULLIES* 😤
- "Speed was exploring a real Japanese high school." → "I'm at a anime high school."
- "Then, at the end of the hallway, he saw this." → itinulak ng mga bully ang estudyante → "Oh my god. Don't you do that! Why you bullying him, bro? Hey, get up."
- "Speed helped him up." → "Don't let these people bully you. You're the man. Be strong. Show them your power."
- "But the student said no." → "No, no." / "What do you mean, no?" → "You're a strong guy. Come on, bro."
- "I better not see y'all bullying no more." → ending *NO MORE BULLIES* 😤 (loop)

## Title
Speed found a student getting bullied in Japan… 😤🇯🇵

## Description
iShowSpeed walked into an anime high school in Japan and stopped the bullies 😤 …but the student's answer was unexpected 😭

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #japan #anime #ishowspeedjapan #speedirl #shorts #viral

## Tags
ishowspeed, speed, ishowspeed japan, speed japan, speed anime, anime high school, ishowspeed bully, speed irl, ishowspeed funny moments, speed shorts

## Pinned comment
Would you have said "no" too? 😭 👇

Paano gawin ulit:
0. Gawin ang narration gamit ang `python/tts.py` (voice am_puck; nasa docstring ng build script ang mga linya).
1. `python3 results/Speed_Anime_School_Bully.build_source.py`
2. `python3 python/edit.py all raw-videos/Speed_Anime_School_Bully_cut.mp4 --name Speed_Anime_School_Bully --fit crop --words <words_cut.json> --hold-end 1.5 --ending "NO MORE BULLIES" --freeze-end --plan-only`
3. `python3 results/Speed_Anime_School_Bully.author_plan.py` tapos `python3 python/edit.py render --name Speed_Anime_School_Bully`
