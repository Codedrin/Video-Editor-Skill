# Speed_Wall_Run: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Speed_Wall_Run.mp4` (24.5 s, 1080×1920)
**Thumbnail:** `results/Speed_Wall_Run_thumbnail.jpg`
**Source:** 9:16 na clip mula sa user (`raw-videos/Speed_Slide.mp4`, 24 s)
**Kuwento:** ang "physics challenge". Nasa ilalim ng pink na butas si Speed, at ang tanging paraan paakyat ay tumakbo paikot sa pader. Tumakbo siya patagilid sa pader, nakaakyat, at tumakbo diretso sa camera na gulat ang mukha.

## v2 (strategy na "retention by action")
- **Hook na pahiwatig lang:** tumatakbo si Speed sa pader, may tanong na *"CAN HE MAKE IT OUT?"* at label na *"THE ONLY WAY OUT IS THE WALL"*. Hindi pa ipinapakita kung nakaakyat siya.
- **ESCAPE progress bar sa itaas:** ~60% sa hook, babalik sa 0% sa rewind, at tataas habang tumatakbo. Aabot lang sa 100% sa "HE MADE IT!".
- **Loop:** walang fade to black at walang flash sa simula. 1.4 s lang ang hold ng photo ending, kaya diretso itong uulit.
- Haba: 23.5 s (dating 24.5 s).

## Title
**Speed ran on the wall 😱**

Alternatives:
- Speed vs the physics challenge 🤯
- The only way out is running on the walls 😱
- Speed broke physics 🤯

## Description
```
The only way out was to run AROUND the walls… and Speed actually did it 😱🤯

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #physics #challenge #parkour #shorts #viral
```

## Tags
ishowspeed, speed, ishowspeed physics challenge, speed wall run, physics challenge, speed parkour, speed irl, speed shorts, ishowspeed china, funny shorts

## Pinned comment (i-post at i-pin pagka-live)
```
Could you make it out of the pit? 😱 yes or no 👇
```

## Posting time (PH time)
- **Lunes, Dec 28, 10:00 PM PH** (9 AM EST), ayon sa hiling ng user.
- 14 na oras lang ito pagkatapos ng BTS Dance Fail (8:00 AM). Mas maikli ito sa 24-oras na payo ng Studio, pero magkaiba ang audience ng oras na iyon (umaga sa US).
- Huwag galawin ang video sa loob ng 24–48 oras pagka-post.

## ⚠️ Copyright check
May copyright ang background music na "Close Eyes" (DVRST). Pagka-upload, tingnan ang **Studio → Content → Restrictions**.

## Edit breakdown
| Oras | Nangyayari |
|---|---|
| 0.0–2.2 | HOOK: *SPEED VS PHYSICS* 😱, "HE'S RUNNING ON THE WALL" (patagilid na takbo, dumaan sa harap ng camera) |
| 2.2–3.1 | Rewind: *MOMENTS EARLIER* (isang reverse whoosh na eksaktong haba) |
| 3.1–9.0 | *THE PHYSICS CHALLENGE* 🤯: "THIS IS THE PHYSICS CHALLENGE", "THE ONLY WAY UP IS RUNNING ALL AROUND", "I'M STUCK DOWN THERE", "**LET'S GO!**" |
| 9.0–22.0 | Ang takbo: "HE'S ACTUALLY DOING IT", "RUNNING ON THE WALL" 😱, "ALMOST THERE…", "**HE MADE IT!**" |
| 22.0–24.5 | Photo ending: gulat na mukha ni Speed sa camera: *SPEED BEAT PHYSICS* 🤯 |

**Music:** "Close Eyes" (`background-music/16_phonk_close-eyes-dvrst.mp3`), hindi pa nagagamit sa ibang video. Walang loop:
- **Hook:** ibang bahagi ng kanta (60 s).
- **Kuwento:** tuloy-tuloy, at tumatapat ang drop sa simula ng takbo. Hininaan nang 3 dB pagkatapos ng drop.

**SFX:**
- whoosh kapag dumaan si Speed sa harap ng camera (hook at kuwento);
- reverse whoosh sa rewind;
- reverb hit sa photo ending.

Paano gawin ulit:
1. `python3 results/Speed_Wall_Run.build_source.py`
2. `edit.py all raw-videos/Speed_Wall_Run_cut.mp4 --name Speed_Wall_Run --fit crop --plan-only …`
3. `results/Speed_Wall_Run.author_plan.py`
4. `edit.py render --name Speed_Wall_Run`
