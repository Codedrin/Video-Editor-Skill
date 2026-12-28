# Who_Ate_The_Fried_Chicken: YouTube Shorts post kit (@dailyidols)

**Video:** `results/Who_Ate_The_Fried_Chicken.mp4` (33.4 s, 1080×1920)
**Thumbnail:** `results/Who_Ate_The_Fried_Chicken_thumbnail.jpg`
**Source:** Morioka stream, clip #10 (1:52:55–1:54:30). 9:16 tracked crop + AI upscale mula 360p.
**Kuwento:** hinanap ni Speed ang inorder niyang fried chicken. Si Jamal pala ang kumain, at lumabas siya sa kotse na puno pa ang bibig. Itinanggi pa niya ("No, I didn't"), tapos isinumbong siya ni Speed kay Sensei, dahil bawal ang fried chicken sa training.

## 🆕 Bagong style: "CASE FILE" (detective)
- **Noir na imbestigasyon:** black & white, mataas ang contrast, may vignette at film grain habang hinahanap ni Speed ang chicken.
- **Typewriter case notes sa itaas:** "CASE #001 / THE MISSING FRIED CHICKEN", "DETECTIVE SPEED IS ON THE CASE", "NEW LEAD: JAMAL", "LOCATION: THE CAR", "EVIDENCE: HIS MOUTH IS FULL", "SUSPECT DENIES EVERYTHING", "CASE REPORTED TO SENSEI".
- **Pulang rubber stamps:** SUSPECT #1, CASE OPEN, SUSPECT FOUND, LIE.
- **Babalik ang kulay** sa sandaling lumabas si Jamal sa kotse na ngumunguya, may white flash at "SUSPECT: JAMAL" na name tag.
- **Bagong ending:** naka-freeze si Jamal habang tumatawa, may malaking **GUILTY** stamp at tina-type na "CASE CLOSED".
- Nananatili pa rin ang flash-forward hook at rewind ("2 MINUTES EARLIER...").

Bago sa renderer (puwede nang gamitin sa susunod na edit): `grades` (noir), `stamps`, caption style na `typewriter`, at ending style na `case`.

## v2 (strategy na "retention by action")
- **Hook na pahiwatig lang (1.1 s):** lumabas si Jamal na nakatakip ang bibig, at nagtanong si Speed: "JAMAL, WHERE'S IT AT?". Putol ito bago ang "you ate it", at wala na ang SUSPECT #1 stamp.
- **CASE SOLVED progress bar sa itaas:** 80% sa hook, babalik sa 0% sa rewind, at tataas sa bawat clue (10, 30, 50, 75, 85, 95). Aabot lang sa 100% sa GUILTY sa dulo.
- **Loop:** walang fade to black at walang flash sa simula. Mula sa GUILTY, diretso ito pabalik kay Jamal na nakatakip ang bibig.
- Haba: 31.5 s (dating 33.4 s).

## Title
**Who ate the fried chicken? 🍗💀**

Alternatives:
- Jamal got caught with the fried chicken 🍗
- Detective Speed solved the case 🔍
- Jamal ate Speed's fried chicken 💀

## Description
```
Speed ordered fried chicken… and it disappeared 🍗🔍 The suspect? JAMAL 💀 "No, I didn't" (his mouth was full)

Follow @dailyidols for daily Speed moments 🔥

#ishowspeed #speed #jamal #japan #friedchicken #funny #shorts #viral

Music: "Monkeys Spinning Monkeys" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/
```
> ⚠️ Kailangan ang music credit sa description (CC BY 4.0). Huwag itong tanggalin.

## Tags
ishowspeed, speed, jamal, ishowspeed jamal, speed japan, ishowspeed japan, fried chicken, speed funny, speed irl, speed shorts, funny shorts

## Pinned comment (i-post at i-pin pagka-live)
```
Guilty or not guilty? 🍗👇
```

## Posting time
Hindi pa naka-schedule. Hinihintay ang desisyon ng user (hindi ito ia-upload nang hindi tinatanong).

## Copyright
Libre ang music (CC BY 4.0, kasama ang credit). Walang inaasahang music claim.

## Edit breakdown
| Oras | Nangyayari |
|---|---|
| 0.0–2.0 | HOOK (kulay): *WHO ATE THE FRIED CHICKEN?* 🍗. Lumabas si Jamal, takip ang bibig: "JAMAL, WHERE'S IT AT?", "YOU ATE IT.", may SUSPECT #1 stamp |
| 2.0–2.9 | Rewind: "2 MINUTES EARLIER..." (typewriter) |
| 2.9–12.95 | NOIR: "BRO, WHO ATE THE FRIED CHICKEN?" (CASE OPEN), "LET'S GET TO THE BOTTOM OF THIS", "JAMAL HAS IT?", "HE STUFFED IT IN HIS MOUTH", "REALLY?!" |
| 12.95–18.45 | KULAY: lumabas si Jamal na ngumunguya (SUSPECT FOUND, SUSPECT: JAMAL), "YOU ATE THE FRIED CHICKEN", "WOW." |
| 18.45–25.25 | "I WAS LOOKING FORWARD TO THAT FRIED CHICKEN", "I NEED SOME PROTEIN", Jamal: "NO, I DIDN'T." 🤥 (LIE stamp), "I NEED PROTEIN TOO" |
| 25.25–30.15 | Kay Sensei: "HE SAID IT'D BE HARD TO FINISH HIS TRAINING", "HE ATE THE CHICKEN" 🍗 |
| 30.15–33.4 | Ending: tumatawang Jamal, freeze, **GUILTY**, "CASE CLOSED" |

**SFX:**
- reverse whoosh sa rewind;
- mahinang thud sa bawat bagsak ng stamp;
- typewriter clicks habang tina-type ang case notes;
- boom sa GUILTY.

**Loudness:** −14.2 LUFS.

Paano gawin ulit:
1. `python3 results/Who_Ate_The_Fried_Chicken.build_source.py --hd` (kailangan ang `results/clips/japan_picks/10_Who_Ate_The_Fried_Chicken.mp4`)
2. `edit.py all raw-videos/Who_Ate_The_Fried_Chicken_cut.mp4 --name Who_Ate_The_Fried_Chicken --fit crop --plan-only …`
3. `results/Who_Ate_The_Fried_Chicken.author_plan.py`
4. `edit.py render --name Who_Ate_The_Fried_Chicken`
