# Deagzz Shorts – Style Guide

Batay sa frame-by-frame na pagsusuri ng mga video sa `references/`.
Dadagdagan pa ito kapag may bagong sample.

## Reference #1: `China_Be_Making_Anything.mp4`

- Haba: **19.2 segundo**
- Size: 720×960 (3:4), 30 fps. Puwedeng 1080×1920 (9:16) ang original na in-export para sa Shorts.
- Kuwento: may RC car na "ayaw gumana" → "baka reverse?" → twist: **remote pala ang kotse** (pinapaandar ng kotse ang remote).

### Timeline (bawat beat)

| Oras | Nangyayari | Edit |
|---|---|---|
| 0.0–1.9 | "And we have something here" | Hook agad, walang intro. Mabilis na handheld shot. |
| 1.9–3.0 | "It's an *RC car*" | Puti ang caption, **pula** ang keyword, may PNG ng RC car na naka-pop sa tabi ng tao. |
| 3.0–3.6 | "You can try it" | Buong caption ay **berde**. |
| 3.6–5.0 | *"RC car"* (tinatawanan) | Nakapanipi ang keyword at umuulit. |
| 5.0–5.5 | "Yeah" | Isang salita lang, berde. |
| 5.5–7.2 | \*NOT WORKING\* | **Pulang** sound-effect caption na may asterisk, plus **arrow** na nakaturo sa kotse. |
| 7.2–7.4 | Transition | **Black and white na flash o overexposure** + whoosh. Lipat sa ibang anggulo. |
| 7.4–9.0 | "Ahh!" / "It's not working" | Pula = problema. |
| 9.2–10.5 | Kinuha ang kotse | **Berdeng bilog** na nakasunod sa kotse (tracking highlight). |
| 9.5–12 | "Maybe *the reverse*?" | Puti + berdeng keyword. |
| 12–14 | Tahimik na build-up | Walang caption, hinahayaan ang tensyon, may riser na tunog. |
| 14.0–14.3 | Transition | **Pulang flash** na may white speed-lines (impact). |
| 14.5–16.5 | "What the hell!" | Pulang caption sa reaksyon. |
| 16.7 | Transition | **Blur o zoom** transition. |
| 17–19.2 | Punchline | Malabo at madilim ang background, may 😂 emoji, at caption na "REMOTE CONTROL CAR ❌ / CAR CONTROL REMOTE ✅". Fade to black sa dulo. |

### Captions (pinakamahalagang bahagi)

- **Font:** makapal, ALL CAPS, malapad na sans-serif (kahawig ng Montserrat Black o "The Bold Font").
- **Posisyon:** gitna ng screen, medyo nasa ibaba ng mukha. Hindi sa pinakaibaba.
- **Word-by-word:** lumalabas ang bawat salita kasabay ng pagsasalita.
- **Kulay ayon sa emosyon:**
  - Puti: normal na salita
  - **Berde (#39FF14 na may glow):** positibo o mahalagang keyword
  - **Pula (#FF2020 na may glow):** problema, gulat, o sound-effect text
- **Glow o outline:** may itim na outline at may kulay na glow kaya laging nababasa.
- Maikli: 1 hanggang 4 na salita lang bawat linya.
- `*text*` para sa sound effects o aksyon, at `"text"` para sa sarcasm.

### Visual effects

- **Watermark:** `@DEAGZZZSHORTS` sa ibabang gitna, maliit, puti, buong video.
- **Pop-up na PNG** (larawan ng bagay na binabanggit).
- **Arrow** na nakaturo sa importanteng bagay.
- **Tracking circle** (berdeng bilog) sa importanteng bagay.
- **Emoji** sa punchline (😂, ❌, ✅).
- **Color grade:** mataas ang contrast at saturation, at bahagyang matalas.
- **Transitions:** flash (puti o pula), speed-lines, blur zoom. Ginagamit sa mga twist lang, hindi sa bawat cut.
- **Ending:** blur at darken sa background, punchline text, tapos mabilis na fade out.

### Audio

- Maingay at **pantay ang lakas** (mga -10 dB RMS buong video, heavily compressed). Walang tahimik na bahagi.
- May **background beat** na tuloy-tuloy (makikita sa regular na beat sa spectrogram), mahina sa ilalim ng boses.
- **SFX** sa bawat transition: whoosh o flash sa 7.3s, riser sa 12–14s, impact sa 14s, at blur o whoosh sa 16.7s.

### Bakit ito maraming views

1. **Hook sa unang segundo.** Walang intro, diretso sa aksyon at sa "we have something here", kaya na-cu-curious agad ang nanonood.
2. **Maikli (19s) at may twist sa dulo.** Mataas ang retention, at madalas pinapanood ulit (loop) para intindihin ang punchline.
3. **Kuwento: setup → problema → twist.** May curiosity gap, kaya gustong malaman ng tao kung bakit ayaw gumana.
4. **Laging may gumagalaw sa screen.** Captions, circles, arrows, at flash tuwing 1 hanggang 2 segundo, kaya walang dahilan para mag-scroll.
5. **Mababasa kahit naka-mute.** Maraming nanonood nang walang tunog, at dahil sa kulay ng caption, naiintindihan agad ang emosyon.
6. **Pinapaliwanag ang punchline sa text (❌/✅).** Kahit hindi gets ang joke, makukuha pa rin, kaya mas maraming share at comment.
7. **Trending na tao o content.** Reaction o clip ng sikat na creator, may built-in na audience.
8. **Watermark sa gitna-ibaba.** Mahirap i-crop, kaya brand awareness kahit i-repost.

## Ang gagawin ng editor (plano)

1. I-crop o i-scale papuntang 1080×1920 (9:16).
2. Auto-transcribe (Whisper) para makuha ang timing ng bawat salita.
3. Word-by-word captions na may puti, berde o pula ayon sa keyword.
4. Watermark.
5. Color grade (contrast, saturation, sharpen).
6. Transitions (flash, blur zoom) na may SFX mula sa `sounds/sfx/`.
7. Background music mula sa `sounds/music/`, mahina sa ilalim ng boses (ducking), at compression para pantay ang lakas.
8. Ending: blur, darken, punchline text, at fade.
9. I-save sa `results/`.
