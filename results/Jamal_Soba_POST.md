# Jamal_Soba: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Jamal_Soba.mp4` (29.1 s, 1080×1920)
**Thumbnail:** `results/Jamal_Soba_thumbnail.jpg`
**Source:** 9:16 na footage na upload ng user ("Jamal vs Professional Soba Eater", 720p, `raw-videos/Jamal_Soba_src.mp4`). Ito rin ang eksena ng clip #14 sa Japan stream, pero mas malinaw at naka-9:16 na. Wanko soba challenge: si Jamal laban sa world champion. Natalo si Jamal, **45 laban sa 51** na mangkok.
**Style:** flash-forward hook, word captions na may kulay, at skull ending. Bahagi ito ng "Jamal can't stop eating" series.

## Title
**Jamal vs the world soba champion 🍜💀**

Alternatives:
- Jamal finally met his match 💀
- Jamal lost an eating contest?! 🍜
- Jamal vs a professional eater 💀

## Description
```
Jamal took on the wanko soba world champion in Japan 🍜 Speed was screaming the whole time… but the champion ate 51 bowls 💀

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #jamal #japan #wankosoba #speedirl #shorts #viral
```

## Tags
ishowspeed, speed, jamal, ishowspeed japan, wanko soba, eating contest, speed jamal, ishowspeed morioka, speed irl, speed shorts, japan food, funny shorts

## Pinned comment (i-post at i-pin agad pagka-publish)
```
Could you beat Jamal's 45 bowls? 🍜 yes or no 👇
```

## Posting time (PH time)
- **Sabado, Dec 26, 8:00 AM PH** (7 PM EST ng Dec 25). 24 oras ito pagkatapos ng Ronaldo Jersey (Biyernes, Dec 25).
- Huwag galawin ang video sa loob ng 24–48 oras pagka-post.

## Edit breakdown
**Layout:** naka-9:16 na ang source, kaya zoom at pan lang kada cut (walang tracked crop). In-scale sa 1080×1920.

| Oras | Nangyayari |
|---|---|
| 0.0–2.5 | HOOK: *JAMAL VS WORLD CHAMPION* 🍜, nakataas ang kamay ni Speed: "3, 2, 1… **FINISH!**" (red flash) |
| 2.5–3.4 | Rewind: *30 SECONDS EARLIER* (isang reverse whoosh na eksaktong haba) |
| 3.4–7.6 | "WANKO SOBA CHALLENGE, WHO CAN EAT MORE? JAMAL OR THE WORLD CHAMPION?" 🏆, "LET'S GO!" |
| 7.6–15.2 | Split-screen na kainan: "COME ON JAMAL… YOU'RE **LOSING!**" 😭, "HE'S KILLING BRO, HE'S **WINNING** RIGHT NOW!", "AGAIN JAMAL!" (nagsisimula ang tension music) |
| 15.2–17.7 | "3, 2, 1… **FINISH!**" (beat switch ng music) |
| 17.7–20.9 | *WORLD CHAMPION* 🏆: "THAT'S 50… **51**" (red flash) |
| 20.9–25.0 | *JAMAL*: "AND THIS… HE HAS **45**" 💀 (B&W) |
| 25.0–29.1 | Flex ng champion, tapos skull ending na *JAMAL FINALLY MET HIS MATCH* 💀 |

**Music:** "Tension → beat switch" (`background-music/05_tension_beat-switch_88bpm.mp3`). Hindi pa ito nagagamit sa ibang video.
- Pumapasok ang tension habang nagkakainan.
- Ang **beat switch ay tumatama sa "FINISH!"**.
- Inulit ang 3 bar pagkatapos ng switch para umabot sa dulo.
- Mahina ito habang sumisigaw si Speed (duck 0.45).

**SFX (sa reveal at aksyon lang):**
- reverse whoosh sa rewind;
- bass hit sa "FINISH!" ng hook at sa "51";
- drone hit sa "45";
- reverb hit sa skull ending.

Paano gawin ulit:
1. `python3 results/Jamal_Soba.build_source.py`
2. `edit.py all raw-videos/Jamal_Soba_cut.mp4 --name Jamal_Soba --fit crop --plan-only …`
3. `results/Jamal_Soba.author_plan.py`
4. `edit.py render --name Jamal_Soba`
