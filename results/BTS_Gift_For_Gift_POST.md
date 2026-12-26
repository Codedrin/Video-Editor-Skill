# BTS_Gift_For_Gift: YouTube Shorts post kit (@dailyidols)

**Video:** `results/BTS_Gift_For_Gift.mp4` (27.9 s, 1080×1920)
**Thumbnail:** `results/BTS_Gift_For_Gift_thumbnail.jpg`
**Source:** "I JOINED BTS" (4K, upload ng user). Ito ang 4:30–5:13 na bahagi (pagkikita at palitan ng regalo). 9:16 tracked crop galing sa 4K.
**Kuwento:** binigyan ng BTS si Speed ng asul na kahon, at gumanti siya ng isang dakot na puting gift bag para sa kanila ("gift for gift!"). Sinabi pa ng BTS na nakita nila ang **Super Idol challenge** ni Speed.

> Pangatlong clip ito mula sa parehong video. Walang inulit na eksena: concert ang `Speed_Joins_BTS`, dance practice at backstage ang `BTS_Dance_Fail`, at palitan ng regalo ito.

## Title
**Speed gave BTS gifts back 🎁💜**

Alternatives:
- BTS knew about Speed's Super Idol challenge 😭
- "Gift for gift" 🎁 Speed x BTS
- Speed met BTS and they gave him a gift 💜

## Description
```
BTS gave Speed a gift… so he came back with gifts for ALL of them 🎁😭 "Gift for gift!" 💜

They even knew about his Super Idol challenge 💀

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #bts #kpop #army #speedbts #superidol #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed bts, speed bts, bts, kpop, army, super idol, speed super idol, bts gift, speed meets bts, speed irl, speed shorts

## Pinned comment (i-post at i-pin agad pagka-publish)
```
What do you think was in BTS's gift box? 💙 👇
```

## Posting time (PH time)
- **Martes, Dec 29, 8:00 AM PH** (7 PM EST ng Dec 28). 24 oras ito pagkatapos ng BTS Dance Fail (Lunes, Dec 28).
- Tatlong BTS video ito nang magkakasunod (Dec 27, 28, 29). Kung ayaw mong magsawa ang audience, puwedeng maglagay ng ibang video sa pagitan.
- Huwag galawin ang video sa loob ng 24–48 oras pagka-post.

## ⚠️ Copyright check
May copyright ang background music na "Can You Feel My Heart" (Bring Me The Horizon). Pagka-upload, tingnan ang **Studio → Content → Restrictions**.

## Edit breakdown
| Oras | Nangyayari |
|---|---|
| 0.0–3.7 | HOOK: *SPEED GAVE BTS GIFTS* 🎁. Iniabot ni Speed ang mga bag: "GIFT FOR GIFT… **I'M RICH!**" 🤑 |
| 3.7–4.6 | Rewind: *MOMENTS EARLIER* (isang reverse whoosh na eksaktong haba) |
| 4.6–9.7 | *MEETING BTS* 💜: "**SPEED!**", "WHAT'S UP?", "THANKS FOR COMING!" (hawak ni Speed ang asul na kahon) |
| 9.7–13.0 | "I SAW YOU DOING THE **SUPER IDOL** CHALLENGE" 😭 (yellow flash) |
| 13.0–16.7 | "Y'ALL LIKE THE **FIT?**", "WE IN THE SAME VIBE, SAME MOOD" |
| 16.7–18.5 | "I WANNA GIVE Y'ALL A **GIFT** TOO" 🎁 |
| 18.5–22.1 | "GIFT FOR GIFT, GIFT FOR GIFT!", "**I'M RICH!**" 🤑 |
| 22.1–24.5 | "THANKS FOR COMING LIKE FOR REAL", "OF COURSE BRO" |
| 24.5–27.9 | Photo ending: nakangiti si Speed, hawak ang asul na kahon, kasama ang BTS: *SPEED × BTS* 💜 |

**Music:** "Can You Feel My Heart" (`background-music/20_aura_can-you-feel-my-heart-gigachad.mp3`, buong kanta), hindi pa nagagamit sa ibang video. Walang loop:
- **Hook:** ibang bahagi ng kanta (60 s).
- **Kuwento:** tuloy-tuloy mula sa umpisa, at tumatapat ang pagtaas ng kanta (15 s) sa unang "GIFT FOR GIFT". Fade-out sa ending.

**SFX:**
- reverse whoosh sa rewind;
- reverb hit sa photo ending.

Paano gawin ulit:
1. `python3 results/BTS_Gift_For_Gift.build_source.py` (kailangan ang 4K source at ang proxy sa `raw-videos/streams/`)
2. `edit.py all raw-videos/BTS_Gift_For_Gift_cut.mp4 --name BTS_Gift_For_Gift --fit crop --plan-only …`
3. `results/BTS_Gift_For_Gift.author_plan.py`
4. `edit.py render --name BTS_Gift_For_Gift`
