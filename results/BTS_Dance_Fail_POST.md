# BTS_Dance_Fail: YouTube Shorts post kit (@dailyidols)

**Video:** `results/BTS_Dance_Fail.mp4` (35.5 s, 1080×1920)
**Thumbnail:** `results/BTS_Dance_Fail_thumbnail.jpg`
**Source:** "I JOINED BTS" (4K, upload ng user). Ito ang 6:43–8:12 na bahagi (dance practice at backstage). 9:16 tracked crop galing sa 4K, naka-zoom nang 1.3× sa dance room. Si Speed ang naka-pulang sapatos.
**Kuwento:** nagpa-practice si Speed ng sayaw kasama ang BTS → nagkamali ("I messed up" nang limang beses 😭) → tinuruan siya ("just do it like a spin") → "We gotta follow you" → take 2: "3, 2, 1… SWIM!" (nakuha na) → backstage chant na **"BANG BANGTAN!"** → group selfie.

> Pangalawang clip ito mula sa parehong video ng `Speed_Joins_BTS`. Walang inulit na eksena: concert iyon, dance practice at backstage ito.

## Title
**Speed messed up the BTS dance 😭💜**

Alternatives:
- BTS had to teach Speed their dance 😭
- "I messed up" 😭 Speed in BTS dance practice
- BTS has 8 members now 💜

## Description
```
Speed joined BTS dance practice… and messed up 😭 "I messed up, I messed up" 💀 but BTS said "we gotta follow you" and he nailed take 2 🔥 then the whole crew yelled BANG BANGTAN 💜

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #bts #kpop #army #speedbts #dance #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed bts, speed bts, bts, bts dance, kpop, army, bang bangtan, speed dance, speed kpop, speed irl, speed shorts, funny shorts

## Pinned comment (i-post at i-pin agad pagka-publish)
```
Should BTS make Speed the 8th member? 💜 yes or no 👇
```

## Posting time (PH time)
- **Lunes, Dec 28, 8:00 AM PH** (7 PM EST ng Dec 27). 24 oras ito pagkatapos ng Speed Joins BTS (Linggo, Dec 27).
- Dalawang BTS video ang magkasunod. Ayos lang iyon dahil magkaugnay sila: puwedeng ilagay sa comment ng isa ang link ng isa pa. Kung mas gusto mong may pagitan, ilipat ito sa Dec 29 at maglagay ng ibang video sa Dec 28.
- Huwag galawin ang video sa loob ng 24–48 oras pagka-post.

## ⚠️ Copyright check
May copyright ang dalawang background music ("Cool chill flex" at "Hype funk (chaos)"). Pagka-upload, tingnan ang **Studio → Content → Restrictions**.

## Edit breakdown
| Oras | Nangyayari |
|---|---|
| 0.0–2.5 | HOOK: *SPEED JOINED BTS DANCE PRACTICE* 😭. "I MESSED UP" ×4, palaki nang palaki ang text, pula ang huli (red flash) |
| 2.5–3.4 | Rewind: *MOMENTS EARLIER* (isang reverse whoosh na eksaktong haba) |
| 3.4–7.7 | *DANCE PRACTICE WITH BTS* 💜: "3, 2, 1…" |
| 7.7–12.3 | "WAIT… I THINK I **MESSED UP**", "I MESSED UP" 😭 (red tint) |
| 12.3–15.1 | "YOU GOTTA DO IT RIGHT BESIDE ME", "OR JUST DO A **SPIN**" |
| 15.1–18.3 | "WE GOTTA **FOLLOW YOU**", "FOLLOW **ME?**", "YOUR KOREAN IS OUR KOREAN" |
| 18.3–24.6 | *TAKE 2* 🎤: "3, 2, **1!**" = **pasok ng funk**, "**SWIM!**" (green flash) |
| 24.6–31.2 | *BACKSTAGE* (drop ng funk sa cut):  "WE GO LIKE BANG BANGTAN… LET'S GO! **BANG BANGTAN!**" 💜 |
| 31.2–35.5 | Selfie kasama ang BTS, tapos freeze: *BTS HAS 8 MEMBERS NOW* 💜 |

**Music (v2, walang loop):** naka-arrange sa `results/BTS_Dance_Fail_music.m4a`.
- **Hook at practice:** "Cool chill flex" (`background-music/06_flex_cool-chill_94bpm.mp3`), hindi pa nagagamit. Tuloy-tuloy itong tumutugtog, at kusang umaakyat ang kanta papunta sa take 2.
- **Mula sa "ONE!":** "Hype funk (chaos)" (`background-music/03_hype_funk-chaos_97bpm.mp3`, huling nagamit sa Bridge_Jump), mula umpisa. Malakas ang pasok sa "ONE!", humihina sandali, tapos ang **drop nito ay tumatama sa cut papuntang backstage**. Fade-out sa ending.
- Pinalitan nito ang v1 ("After being insulted"), na inulit ang iisang bar ng drop nang anim na beses.

**SFX:**
- reverse whoosh sa rewind;
- reverb hit sa ending.

Walang meme sound sa ibabaw ng boses ni Speed.

**Renderer:** may bagong optional na `ending.y` para sa emoji ending (default 0.53). Dito, 0.2 ang gamit para nasa itaas ng mga mukha sa selfie ang text.

Paano gawin ulit:
1. `python3 results/BTS_Dance_Fail.build_source.py` (kailangan ang 4K source at ang proxy sa `raw-videos/streams/`)
2. `edit.py all raw-videos/BTS_Dance_Fail_cut.mp4 --name BTS_Dance_Fail --fit crop --plan-only …`
3. `results/BTS_Dance_Fail.author_plan.py`
4. `edit.py render --name BTS_Dance_Fail`
