# Japan_Top5: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Japan_Top5.mp4` (56.8 s, 1080×1920, −14.8 LUFS)
**Thumbnail:** `results/Japan_Top5_thumbnail.jpg`
**Source:** Morioka stream, mga clip #11, #12, #01, #04 at #05 sa `results/clips/japan_picks/`. 9:16 tracked crop + AI upscale (Real-ESRGAN x4) mula 360p.
**Format:** COMPILATION na countdown: "TOP 5 CRAZIEST MOMENTS IN JAPAN" (#5 → #1).

## Retention at attention
- **Hook (1.4 s):** pahiwatig ng #1. Tumalon si Speed para humiwa gamit ang espada, at puputulin bago tumama. May "TOP 5 CRAZIEST MOMENTS IN JAPAN" at "WAIT FOR #1 😱".
- **COUNTDOWN bar sa itaas:** 90% sa hook bilang pahiwatig, babalik sa 0 sa #5, at tataas sa bawat numero. Aabot lang sa 100% sa "I'M A SAMURAI!".
- **Malaking numero (#5…#1)** na may white flash, whoosh at pop sa simula ng bawat moment, at label sa itaas (hal. "#4 · JAMAL'S OLD TOWN ROAD 🤠").
- Ang **pinakamaganda sa huli (#1)**, kaya mananatili ang manonood hanggang sa dulo.
- **Loop ending:** photo freeze na *SAMURAI SPEED* ⚔️, walang fade.
- **Mahinang music** ("RAPTURE", INTERWORLD) sa ilalim ng boses, at SFX sa mga hiwa ng espada at sa breakdance.

| # | Moment | Oras |
|---|---|---|
| Hook | Tumalon si Speed para humiwa (putol) | 0.0–1.4 |
| #5 | Sumakay si Speed sa festival horse: "Look at me… riding a horse in Japan" | 1.4–10.3 |
| #4 | Jamal: "I'm gonna take my horse to the old town road" → "Why are you doing this to this horse, bro?" | 10.3–23.3 |
| #3 | Biglang nag-breakdance si Speed sa harap ng mga fan | 23.3–29.1 |
| #2 | "Shouldn't we be cutting a rock?" → hiniwa ni Sensei gamit ang *safety sword* → "WHAT THE HELL? SENSEI!" | 29.1–40.9 |
| #1 | Si Speed ang humiwa → "Arigatou gozaimasu" → "I'M A SAMURAI! LET'S GO!" | 40.9–55.4 |
| End | *SAMURAI SPEED* ⚔️ (loop) | 55.4–56.8 |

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
Hindi pa naka-schedule. Hinihintay ang desisyon ng user (hindi ito ia-upload nang hindi tinatanong).

## Copyright
⚠️ Music: "RAPTURE" (INTERWORLD), mahina sa ilalim ng boses. Copyrighted ito, kaya pagka-upload, tingnan ang Studio → Content → Restrictions kung may claim.

Paano gawin ulit:
1. `python3 results/Japan_Top5.build_source.py` (o `--preview` para mabilis, walang AI upscale). Gumagawa rin ito ng words_cut.json.
2. `python3 python/edit.py all raw-videos/Japan_Top5_cut.mp4 --name Japan_Top5 --fit crop --words <words_cut.json> --hold-end 1.3 --ending "SAMURAI SPEED" --freeze-end --plan-only`
3. `python3 results/Japan_Top5.author_plan.py`
4. `python3 python/edit.py render --name Japan_Top5`
