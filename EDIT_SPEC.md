# Edit Spec: eksaktong placement (para sa editor)

Sinukat mula sa mga frame ng 4 na reference gamit ang 10% grid.
Lahat ng numero ay para sa **1080×1920** (9:16) na output.
Ang `%` ay porsyento ng taas (Y) o lapad (X) ng screen. Ang Y=0% ay itaas.

> **Paalala sa pag-convert:** 3:4 (720×960) ang mga reference file. Sa 9:16 na output, ang mga **laki** (font, emoji) ay sinusukat batay sa **lapad**, at ang mga Y na posisyon ay kinonvert na parang nakagitna ang 3:4 frame sa 9:16. Halimbawa, ang watermark na 84% sa 3:4 ay nagiging **76%** sa 9:16. Ang aktwal na mga numerong ginagamit ay nasa `renderer/src/components/`: captions 0.088×lapad (~95 px), emoji 0.18×lapad, watermark Y=76%, ending emoji Y=53%, ending text Y=61%.

## 1. Mga layer (mula ibaba pataas)

1. Video (may color grade)
2. Highlights: tracking circle, spot ellipse, glow sa katawan
3. Arrow / name tag / HP hearts
4. Emoji / PNG pop-up
5. Captions
6. Watermark
7. Flash transitions (nasa ibabaw ng lahat, sandali lang)

## 2. Captions (normal na salita)

| Setting | Halaga |
|---|---|
| Posisyon | Gitna ang X. **Y ≈ 48–52%** ang default (center line). |
| Kapag may mukha o importanteng bagay sa gitna | Ibaba sa **Y ≈ 58–62%** o itaas sa **Y ≈ 40%**. Huwag tatakpan ang mukha. |
| Font | Makapal at malapad na geometric sans, ALL CAPS (Montserrat Black o ExtraBold). Medyo maluwag ang letter-spacing (+2%). |
| Laki | Taas ng letra ≈ **3.8% ng taas** → mga **72 px** na font size sa 1920 |
| Max na lapad | **85%** ng lapad (mga 920 px). Kapag lumampas, gawing 2 linya. |
| Haba | 1 hanggang 4 na salita bawat linya, max 2 linya |
| Line spacing | 2nd linya ay nasa **+4.5%** ng Y sa ilalim ng 1st |
| Outline | Itim na stroke, ~**4 px** |
| Shadow | Itim na drop shadow, offset 0,4 px, blur 8 |
| Glow | Outer glow na **kapareho ng kulay ng text**, blur ~12 px, opacity 70% |
| Animation | **Word-by-word**: bawat salita ay lumalabas sa simula ng pagbigkas nito, may **pop**: scale 115% → 100% sa loob ng 0.1s. Naiiwan ang mga naunang salita hanggang matapos ang linya. |
| Pag-alis | Mabilis na fade o blur-out, 0.1–0.15s, o tuluyang nawawala sa cut |

### Kulay (nasa `config.json`)

| Kulay | Hex | Kailan gagamitin |
|---|---|---|
| Puti | `#FFFFFF` | Default na salita |
| Berde | `#39FF14` | Panalo, positibo, "yes", "let's go", payoff |
| Pula | `#FF2020` | Problema, gulat, mura, "not working", babala ("wait for it") |
| Dilaw | `#FFE600` | Mahalagang pangalan o keyword, sound effect ("BARK"), title card |
| Magenta | `#FF2BD6` | Emosyonal o malambing ("changed my life", "thank you so much") |
| Cyan | `#00E5FF` | Bagay o gamit ("metal detector"), cool na sandali |

**Panuntunan:** isa o dalawang keyword lang sa bawat linya ang may ibang kulay. Ang iba ay puti. Puwedeng buong linya ang may kulay kung isang emosyon lang ito (hal. buong pula na "WHAT THE HELL!").

## 3. Asterisk captions (aksyon, SFX, narration)

- Format: `*TEXT*`, hal. `*NOT WORKING*`, `*SEARCHING AGAIN*`, `*AFTER GETTING RKO*`
- **Italic** na bersyon ng parehong font
- Isang kulay lang ang buong caption (pula, dilaw o berde)
- Mas malakas ang glow (opacity 90%)
- Posisyon: pareho sa normal, **Y ≈ 50%**. Kapag "after" shot na may arrow, puwedeng nasa **Y ≈ 18%**.
- Lumalabas nang **letter-by-letter o word-by-word** sa loob ng 0.3–0.5s

## 4. Quote captions (sarcasm o keyword)

- `"RC CAR"`, `"REAL VOICE"`, `"CHINESE"`: naka-quotes, iba ang kulay ng laman ng quotes

## 5. Emoji at PNG pop-up

| Uri | Laki | Posisyon |
|---|---|---|
| Emoji habang may kuwento (😂 🤯 😭) | ~**13% ng taas** (~250 px) | Gitna ang X, **direktang nasa itaas ng caption** (Y ≈ caption Y − 8%) |
| Emoji o PNG na pumapalit sa caption (Pikachu) | ~**17% ng taas** (~320 px) | Kung nasaan ang caption, o sa tabi ng taong nagsasalita |
| PNG ng bagay (RC car) | ~**30% ng lapad** | Sa tabi ng taong bumabanggit, malapit sa kamay, Y ≈ 55–65% |
| ❌ / ✅ | Kasing-taas ng text | Sa dulo mismo ng linya ng caption |

- Animation: **pop-in** (scale 0 → 120% → 100% sa 0.2s), may bahagyang **glow** at shadow
- Habang nakalabas: bahagyang **pulse o bob** (±3% scale)
- Style: 3D emoji (Apple-style), hindi flat

## 6. Arrow

- Kulay: pula `#FF2020` na may puting outline (3 px) at shadow
- Laki: ~**15% ng lapad** (~160 px)
- Posisyon: **diagonal**, galing sa taas-gilid at nakaturo sa bagay o tao, nasa ~5% layo mula rito
- Animation: pop-in tapos bahagyang **bounce** papunta sa target

## 7. Tracking circle (highlight)

- Berdeng bilog `#39FF14`, kapal ~**1.2% ng lapad** (~13 px), may glow
- Laki: ~**25% ng lapad** (~270 px diameter)
- **Sinusundan ang bagay** frame by frame habang gumagalaw
- Lumalabas na may scale pop

## 8. Spot ellipse (lugar sa sahig o tubig)

- Pulang ellipse `#FF2020`, opacity ~85%, may glow
- Laki: **70% ng lapad**, 10% ng taas, nakahiga ayon sa perspective ng sahig
- Kasama ng arrow na nakaturo dito

## 9. Name tag (sa ulo)

- Text: pangalan, ALL CAPS, **cyan o pula**, may glow
- Laki ng font: ~**3% ng taas**
- Posisyon: **direktang nasa itaas ng ulo**, may maliit na **pababang tatsulok** (▼) sa ilalim
- Puwedeng may **HP hearts** (❤️ × 4) sa tabi, na nababawasan kapag tinatamaan

## 10. Title card / chapter marker

- Linya 1: `PANGALAN IN LUGAR` na dilaw, italic, Y ≈ **47%**
- Linya 2: `(TAON)` na pula, Y ≈ **52%**
- Logo sa ilalim: ~**18% ng lapad**, Y ≈ **60%**
- Tagal: 1.5–2s, bawat bagong kabanata

## 11. Mapa (biyahe)

- Buong screen na mapa, naka-highlight ang bansa (pula o pink)
- Eroplano (puti, may shadow) na gumagalaw sa ruta
- Caption sa gitna: `*BANSA TO BANSA*`, Y ≈ 50%, puti + kulay ng bansa
- Pagdating: caption `*LANDED IN BANSA*` na may **bandila** sa likod (~30% lapad)

## 12. Watermark

- Text: `@DAILYIDOLS` (galing sa `config.json`)
- Posisyon: gitna ang X, **Y ≈ 84%**
- Laki: taas ng letra ≈ **2% ng taas** (~38 px font)
- Puti, bold, may maliit na itim na shadow, opacity 90%
- Nasa **buong video**, hindi gumagalaw

## 13. Flash transitions

| Uri | Kailan | Tagal |
|---|---|---|
| Puting flash | Lipat ng eksena o panahon | 0.1–0.2s |
| Pulang flash | Tinamaan, gulat, problema | 0.15s |
| Berdeng flash | Panalo o nahanap | 0.15s |
| Dilaw o orange na light-leak | Masayang lipat | 0.2s |
| Magenta tint | Nakakatawang reaksyon | 0.2s |
| **B&W** (black and white na unti-unting bumabalik ang kulay) | Flashback, malungkot o seryosong sandali | 0.3–0.5s |
| Blur o zoom blur | Bago ang ending | 0.2s |
| Glitch | Malaking twist | 0.15s |

- Laging may **SFX** (whoosh, impact o camera flash) kasabay ng transition
- Hindi sa bawat cut. Sa **mga lipat ng eksena, twist at malaking reaksyon lang**.

## 14. Ending (pare-pareho sa lahat)

1. Blur o zoom-blur transition (0.2s)
2. Huling shot: **blur + darken** ang background (brightness −30%), may bahagyang slow zoom-in
3. Emoji (😂 ❤️ 😭) sa gitna, Y ≈ **50–58%**, ~13% ng taas
4. Punchline caption na naka-asterisk, Y ≈ **62–68%**, berde o pula
5. Hold ng 2 segundo
6. **Fade to black** sa huling 0.5s

## 15. Color grade

- Contrast +15%, saturation +25%, sharpen (unsharp 5×5, 1.0)
- Bahagyang vignette

## 16. Audio

- Normalize sa mga **−14 LUFS** at compression (pantay ang lakas)
- Background music sa ilalim ng boses (ducking: −12 dB kapag may nagsasalita)
- SFX sa bawat transition, pop-up at highlight
