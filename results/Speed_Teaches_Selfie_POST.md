# Speed_Teaches_Selfie: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Speed_Teaches_Selfie.mp4` (34.1 s, 1080×1920)
**Thumbnail:** `results/Speed_Teaches_Selfie_thumbnail.jpg`
**Source:** Morioka stream, clip #07 (`results/clips/japan_picks/07_Speed_Teaches_Fan_Selfie.mp4`). 9:16 tracked crop at split screen, AI upscale (Real-ESRGAN x4) mula 360p.
**Kuwento:** tumakbo ang mga Japanese fan papunta sa kotse ni Speed. Hindi marunong mag-selfie ang isang bata, kaya imbes na umalis, tinuruan siya ni Speed ("point it up… press the white one"). Sa dulo, may regalo pa ang mga fan para kay Speed.

## 🆕 Bagong style: DOCUMENTARY / STORYTIME
Batay sa reference na `references/Speed_Found_Fake_Balun_Shoes_Storytime.mp4`.
- **AI narrator** (Kokoro, boses na *Michael*): nagkukuwento sa pagitan ng totoong audio. Maliit na puting text sa **itim na pill**, may dilaw na keyword.
- **Mga quote ni Speed:** dilaw na text na may **“quotation marks”**, lumalabas habang sinasabi.
- **Split screen** sa usapan (mga fan sa itaas, si Speed sa ibaba).
- Dahan-dahang zoom sa mga bahaging may narrator.
- **Mahinang background music** ("Headlights (slowed)", mga 10–12 dB sa ilalim ng boses), at **SFX** sa mga nakikitang aksyon: whoosh kapag nahati ang screen, riser at bass hit papunta sa pagtuturo, camera shutter at flash sa selfie, pop sa regalo, at impact sa freeze.
- Hook = buod ng kuwento + pahiwatig ng payoff (ang selfie nila), may "SPEED IN JAPAN".
- Loop ending: photo freeze na *FAN FOR LIFE* 🫶, walang fade.

Bago sa renderer: caption style na `narrator` at `quote`. Bagong script: `python/tts.py`.

## Title
**A fan in Japan didn't know how to take a selfie… 😭**

Alternatives:
- Speed taught a Japanese fan how to take a selfie 📸
- This fan didn't know how to take a selfie 😭🇯🇵
- Speed did something nobody expected in Japan 🫶

## Description
```
A young fan in Japan ran up to Speed's car… but he didn't know how to take a selfie 😭 So instead of driving away, Speed taught him step by step 📸🫶

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #japan #ishowspeedjapan #wholesome #speedirl #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed japan, speed japan, speed selfie, ishowspeed fan, speed wholesome, speed irl, ishowspeed wholesome moments, speed shorts

## Pinned comment (i-post at i-pin pagka-live)
```
Would you know how to take a selfie with Speed? 📸👇
```

## Posting time
Naka-schedule: **Dec 31, 8:00 AM PH** (public). Video ID: `xweMatNaZ3Q`, https://youtube.com/shorts/xweMatNaZ3Q

## Copyright
⚠️ Music: "Headlights (slowed)" (Alok & Alan Walker feat. KIDDO), mahina sa ilalim ng boses. Copyrighted ito, kaya pagka-upload, tingnan ang Studio → Content → Restrictions kung may claim (kadalasan ay ads lang ang napupunta sa may-ari, hindi block).

## Edit breakdown
| Oras | Nangyayari |
|---|---|
| 0.0–4.7 | HOOK: selfie nila + "SPEED IN JAPAN". Narrator: "iShowSpeed met a little fan in Japan, who didn't know how to take a selfie." |
| 4.7–7.6 | Narrator: "During his stream, fans ran up to Speed's car." |
| 7.6–10.4 | Split screen: “Are you my fan too, bro?” |
| 10.4–13.4 | “Bro, here, you're NOT giving to me.” / “He don't know how to take a picture, bro.” |
| 13.4–17.5 | Narrator (twist): "But instead of driving away, Speed did something nobody expected." |
| 17.5–20.7 | Split screen: “Look, look. This is how you take a selfie, G. Come here.” |
| 20.7–27.0 | “You gotta point it UP, bro.” / “Press the white one.” / “That's how you take a selfie, bro.” |
| 27.0–29.4 | Narrator: "Then the fans had a surprise for him." |
| 29.4–32.6 | Regalo: “Oh, you give me one piece!” “Yes!” |
| 32.6–34.1 | Photo freeze: *FAN FOR LIFE* 🫶 (loop) |

Paano gawin ulit:
1. Gawin ang narration: `python/tts.py` (Michael, speed 1.1). Nasa docstring ng build script ang mga linya.
2. `python3 results/Speed_Teaches_Selfie.build_source.py` (o `--preview` para mabilis, walang AI upscale)
3. `python3 python/edit.py all raw-videos/Speed_Teaches_Selfie_cut.mp4 --name Speed_Teaches_Selfie --fit crop --words <words> --hold-end 1.5 --ending "FAN FOR LIFE" --freeze-end --plan-only`
4. `python3 results/Speed_Teaches_Selfie.author_plan.py`
5. `python3 python/edit.py render --name Speed_Teaches_Selfie`
