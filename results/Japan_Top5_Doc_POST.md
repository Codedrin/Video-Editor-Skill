# Japan_Top5_Doc: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Japan_Top5_Doc.mp4` (70.1 s, 1080×1920, −13.7 LUFS)
**Thumbnail:** `results/Japan_Top5_Doc_thumbnail.jpg`
**Source:** Morioka stream, mga clip #11, #12, #01, #04 at #05 sa `results/clips/japan_picks/`. 9:16 tracked crop + AI upscale (Real-ESRGAN x4) mula 360p.
**Format:** DOCUMENTARY COMPILATION na countdown (may AI narrator na nagpapaliwanag ng bawat moment, gaya ng Speed_Teaches_Selfie): "TOP 5 CRAZIEST MOMENTS IN JAPAN" (#5 → #1).

## Retention at attention
- **Hook (1.4 s):** pahiwatig ng #1. Tumalon si Speed para humiwa gamit ang espada, at puputulin bago tumama. May "TOP 5 CRAZIEST MOMENTS IN JAPAN" at "WAIT FOR #1 😱".
- **COUNTDOWN bar sa itaas:** 90% sa hook bilang pahiwatig, babalik sa 0 sa #5, at tataas sa bawat numero. Aabot lang sa 100% sa "I'M A SAMURAI!".
- **Malaking numero (#5…#1)** na may white flash, whoosh at pop sa simula ng bawat moment, at label sa itaas (hal. "#4 · JAMAL'S OLD TOWN ROAD 🤠").
- Ang **pinakamaganda sa huli (#1)**, kaya mananatili ang manonood hanggang sa dulo.
- **Loop ending:** photo freeze na *SAMURAI SPEED* ⚔️, walang fade.
- **Mahinang music** ("RAPTURE", INTERWORLD) sa ilalim ng boses, at SFX sa mga hiwa ng espada at sa breakdance.

**Narration (Michael):**
- Hook: "The five craziest moments of iShowSpeed in Japan. And number one is insane."
- #5: "Number five. Speed rode a decorated horse, in a festival parade." → "iShowSpeed, riding a horse in Japan."
- #4: "Number four. Then Jamal climbed on a horse too, and started singing." → "I'm gonna take my horse to the old town road" → "Poor horse. Why are you doing this to this horse, bro?"
- #3: "Number three. While meeting fans, Speed suddenly dropped down, and started breakdancing." → breakdance ("WAIT WHAT?!")
- #2: "Number two. A real samurai master showed them how to cut, with a safety sword." → "Sensei, shouldn't we be cutting a rock?" → hiwa → "What the hell?! Sensei!"
- #1: "And number one. It was Speed's turn to become a samurai." → hiwa ni Speed → "Let's go, bro! I'm a samurai! Let's go!"
- Ending: *SAMURAI SPEED* ⚔️ (loop)

Mga narrator caption sa itim na pill; mga sinabi ng tao sa dilaw na may “quotes”.

## Title
**Speed's TOP 5 craziest moments in Japan 🇯🇵😱**

Alternatives:
- Wait for #1… Speed in Japan was crazy 😱
- Speed became a samurai in Japan ⚔️ (Top 5 moments)
- 5 craziest things Speed did in Japan 🇯🇵

## Description
```
Speed's 5 craziest moments in Japan 🇯🇵 Festival horses, Jamal on the old town road, a surprise breakdance, a safety sword… and #1 is insane ⚔️😱

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #japan #ishowspeedjapan #samurai #jamal #speedirl #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed japan, speed japan, speed samurai, ishowspeed samurai, jamal, speed compilation, ishowspeed funny moments, speed irl, speed shorts

## Pinned comment (i-post at i-pin pagka-live)
```
Which moment was the craziest? 5, 4, 3, 2 or 1? 👇
```

## Posting time
Naka-schedule: **Jan 1, 2027, 8:00 AM PH** (public). Video ID: `BFIG9ny3SrM`, https://youtube.com/shorts/BFIG9ny3SrM

## Copyright
⚠️ Music: "RAPTURE" (INTERWORLD), mahina sa ilalim ng boses. Copyrighted ito, kaya pagka-upload, tingnan ang Studio → Content → Restrictions kung may claim.

Paano gawin ulit:
0. Gawin ang narration gamit ang `python/tts.py` (nasa docstring ng build script ang mga linya).
1. `python3 results/Japan_Top5_Doc.build_source.py` (o `--preview` para mabilis, walang AI upscale). Gumagawa rin ito ng words_cut.json.
2. `python3 python/edit.py all raw-videos/Japan_Top5_Doc_cut.mp4 --name Japan_Top5_Doc --fit crop --words <words_cut.json> --hold-end 1.3 --ending "SAMURAI SPEED" --freeze-end --plan-only`
3. `python3 results/Japan_Top5_Doc.author_plan.py`
4. `python3 python/edit.py render --name Japan_Top5_Doc`
