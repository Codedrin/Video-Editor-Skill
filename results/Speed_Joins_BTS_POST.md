# Speed_Joins_BTS: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Speed_Joins_BTS.mp4` (38.6 s, 1080×1920)
**Thumbnail:** `results/Speed_Joins_BTS_thumbnail.jpg`
**Source:** "I JOINED BTS" (4K, 11:46; upload ng user sa Drive, naka-save sa `raw-videos/streams/I_Joined_BTS_4K.webm` at hindi naka-commit). 9:16 tracked crop galing sa 4K, kaya malinaw kahit walang upscale.
**Kuwento:** lumapag si Speed sa Singapore → rehearsal ("take off the mask, do a backflip") → fitting ("I'm becoming a K-pop star") → nakilala at niyakap ang BTS → dance practice → **siya ang nagbukas ng concert**: backflip sa harap ng punong stadium, tapos tumakbo na may pulang flare → "I just performed with BTS!"

> Iba ito sa naunang `I_Met_BTS` (pagkikita lang iyon). Ang bago ay ang buong kuwento hanggang concert, kaya iba ang title at hook.

## Title
**Speed opened a BTS concert 😱💜**

Alternatives:
- Speed did a backflip in front of 50,000 BTS fans 😱 *(i-check muna ang laki ng crowd bago gamitin)*
- Speed became a K-pop star for one night 💜
- Speed really performed with BTS 😭

## Description
```
Speed flew to Singapore, rehearsed with the crew, met BTS… and then opened the concert himself 😱 backflip + red flare in front of the whole stadium 🔥💜

"I just performed with BTS!" 😭

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #bts #kpop #army #speedbts #singapore #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed bts, speed bts, bts, bts concert, kpop, army, speed kpop, ishowspeed singapore, speed backflip, speed irl, speed shorts

## Pinned comment (i-post at i-pin agad pagka-publish)
```
Would you want to see Speed join BTS on tour? 💜 yes or no 👇
```

## Posting time (PH time)
- **Linggo, Dec 27, 8:00 AM PH** (7 PM EST ng Dec 26). 24 oras ito pagkatapos ng Jamal Soba (Sabado, Dec 26).
- Huwag galawin ang video sa loob ng 24–48 oras pagka-post.

## ⚠️ Copyright check
- Sa concert part (0–4.9 s at 24–35 s), kasama sa audio ang tunog mismo ng stadium. Baka may parte ng kanta ng BTS doon.
- Ang background music na "Suelta el Miedo (aura edit)" ay may copyright din.
- Pagka-upload, tingnan ang **Studio → Content → Restrictions**. Kung may claim, puwedeng hayaan na lang (karaniwang hindi ito nakakaapekto sa views ng Shorts), o palitan ang tunog gamit ang editor ng Studio.

## Edit breakdown
| Oras | Nangyayari |
|---|---|
| 0.0–4.9 | HOOK: *SPEED OPENED A BTS CONCERT* 😱. Backflip sa harap ng crowd, tapos nasindihan ang pulang flare (red flash). Drop ng music. |
| 4.9–5.8 | Rewind: *EARLIER THAT DAY* (isang reverse whoosh na eksaktong haba, paatras ang lahat ng eksena) |
| 5.8–8.3 | "I JUST LANDED IN SINGAPORE, WE'RE ABOUT TO MEET **BTS**" 💜 |
| 8.3–10.2 | *REHEARSAL*: "TAKE OFF THE MASK, DO A **BACKFLIP**" (setup ng payoff) |
| 10.2–13.5 | "YOU'RE LITERALLY LIGHTING UP THE **CONCERT**" 🔥 |
| 13.5–16.0 | Fitting: "I'M BECOMING A **K-POP STAR**" 🤩, "THIS IS AMAZING" |
| 16.0–21.7 | *MEETING BTS* 💜: yakapan, "GIVE ME A HUG", "WE'RE GOING ON STAGE **TOGETHER** TODAY" |
| 21.7–24.1 | *DANCE PRACTICE* 🎤 kasama ang BTS: "LET'S GO!" |
| 24.1–27.3 | *SHOWTIME* 😱: lumabas siya sa harap ng crowd. **Backflip = drop ng music** (white flash). |
| 27.3–33.1 | *LIGHTING UP THE CONCERT* 🔥: pulang flare, tumakbo sa harap ng stadium |
| 33.1–38.6 | "I JUST PERFORMED WITH **BTS!**", tapos freeze sa sigaw niya: *SPEED IS A K-POP STAR NOW* 💜 |

**Music:** "Suelta el Miedo (aura edit)" (`background-music/01_aura_suelta-el-miedo_108bpm.mp3`). Hindi pa ito nagagamit sa ibang video. Naka-arrange ito sa `results/Speed_Joins_BTS_music.m4a`:
- drop sa hook;
- tahimik sa rewind;
- groove habang nagkukuwento;
- 1 bar na break bago ang concert;
- **drop ulit sa mismong backflip**, tuloy-tuloy hanggang ending.

**SFX (sa aksyon lang):**
- soft whoosh sa dalawang backflip;
- reverse whoosh sa rewind;
- reverb hit sa freeze ng ending.

Paano gawin ulit:
1. `python3 results/Speed_Joins_BTS.build_source.py` (kailangan ang 4K source at ang proxy sa `raw-videos/streams/`)
2. `edit.py all raw-videos/Speed_Joins_BTS_cut.mp4 --name Speed_Joins_BTS --fit crop --plan-only …`
3. `results/Speed_Joins_BTS.author_plan.py`
4. `edit.py render --name Speed_Joins_BTS`
