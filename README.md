# Drin Video Editor

Video editor para sa YouTube Shorts ng **dailyidols** (watermark: `@DAILYIDOLS`), na sumusunod sa style ng Deagzz Shorts.

- **Python**: paghahanda ng video, transcription (word timing), pagpaplano ng edit, audio mix
- **Node.js (Remotion)**: animated na captions, emoji, arrows, circles, flashes, ending

Ang mga setting (watermark, kulay ng caption, resolution, color grade) ay nasa `config.json`.
Ang style at eksaktong sukat ay nasa `STYLE_GUIDE.md` at `EDIT_SPEC.md`.

## Mga folder

| Folder | Para saan |
|---|---|
| `raw-videos/` | Mga raw na video na ie-edit |
| `results/` | Ang mga final na edited video |
| `background-music/` | Library ng background songs + `library.json` (mood, BPM, drop) |
| `sounds/music/` | Ibang music (hal. audio galing sa reference) |
| `sounds/sfx/` | Sound effects. **Mahalaga ang pangalan ng file**, tingnan sa ibaba. |
| `references/` | Mga sample video ng style na ginagaya |
| `python/` | Python pipeline (`edit.py`) |
| `renderer/` | Node.js / Remotion renderer |

> May 100 MB limit kada file ang GitHub. Kapag mas malaki ang video, i-compress muna o gumamit ng Git LFS.

## Pangalan ng SFX files

Awtomatikong pinipili ang SFX ayon sa salita sa pangalan ng file:

| Kapag may ganitong salita sa filename | Ginagamit sa |
|---|---|
| `whoosh`, `swoosh`, `swish`, `transition` | Mga transition |
| `flash`, `camera`, `shutter` | Puting flash |
| `impact`, `boom`, `hit`, `punch`, `bass` | Pulang flash, gulat |
| `pop`, `bubble`, `click`, `ding` | Paglabas ng emoji |
| `riser`, `rise`, `build` | Build-up |
| `glitch`, `static` | Glitch transition |

Halimbawa: `sounds/sfx/whoosh_1.mp3`, `sounds/sfx/impact_bass.wav`, `sounds/sfx/pop.mp3`

## Setup (isang beses lang)

Kailangan: Python 3.10+, Node.js 18+, ffmpeg

```bash
pip install -r python/requirements.txt
cd renderer && npm install && cd ..
```

Sa unang takbo, ida-download ng whisper ang speech model mula sa huggingface.co (mga 500 MB para sa `small`).

## Paggamit

```bash
# Buong proseso: raw video -> results/my_video.mp4
python python/edit.py all raw-videos/my_video.mp4 --name my_video \
    --ending "KINDEST STREAMER EVER" --ending-emoji "❤️"

# Ilang clip na pagdudugtungin (para sa kuwento o compilation)
python python/edit.py all raw-videos/part1.mp4 raw-videos/part2.mp4 --name story

# Landscape na video: ipakita ang buong frame na may malabong background
python python/edit.py all raw-videos/wide.mp4 --name wide --fit blur

# Landscape na video: sundan ang mukha ng nagsasalita
python python/edit.py all raw-videos/wide.mp4 --name wide --fit face

# Bahagi lang ng video (segundo 10 hanggang 45)
python python/edit.py all raw-videos/long.mp4 --name clip --start 10 --end 45
```

Iba pang option: `--language tl` o `en`, `--model medium` (mas tumpak, mas mabagal), `--music sounds/music/x.mp3`,
`--ending-color red`, `--srt subs.srt` (sariling subtitles imbes na whisper), `--plan-only`.

## Auto-clipper (gaya ng Opus Clip)

Bigyan ng mahabang video (stream, vlog, podcast) at hahanapin nito ang mga bahaging may potensyal mag-viral.

```bash
# Top 5 clips (raw cut) -> results/clips/stream/
python python/clip.py raw-videos/stream.mp4 --name stream

# Top 3 clips, awtomatikong ie-edit sa Deagzz style -> results/stream_clip01.mp4 ...
python python/clip.py raw-videos/stream.mp4 --name stream --top 3 --edit

# 30-60 segundo lang, Tagalog
python python/clip.py raw-videos/vlog.mp4 --name vlog --min 30 --max 60 --language tl
```

Sa `results/clips/<name>/` makikita ang:
- `clip_01_score63.mp4`: ang clip, at ang numero ay ang viral score (0-100)
- `REPORT.md`: listahan ng clips, oras, score, **kung bakit napili**, at transcript
- `clip_NN.words.json`: transcript ng clip, para hindi na ulitin ang whisper kapag ie-edit

Paano binibigyan ng score ang bawat clip (laging nagsisimula at nagtatapos sa buong pangungusap):

| Bahagi | Bigat | Ano ang hinahanap |
|---|---|---|
| hook | 24% | Malakas na simula sa unang 3s: tanong, "wait", "oh my god", "grabe", malakas na boses |
| energy | 18% | Lakas ng boses, sigawan, tawanan |
| emotion | 18% | Emosyonal na salita (panalo, problema, gulat), tawa, tandang padamdam |
| payoff | 14% | Tumataas ang energy papunta sa dulo (twist o climax) |
| pace | 10% | Tuloy-tuloy ang salita, walang patay na bahagi |
| motion | 8% | Galaw sa video |
| length | 8% | 20-45 segundo ang pinakamainam |

Ang `--edit` ay gumagamit ng `--fit face` bilang default: **sinusundan ng crop ang mukha** ng nagsasalita kapag landscape ang video (auto-reframe).
Puwede rin ito sa `edit.py`: `python python/edit.py all video.mp4 --name x --fit face`

**Limitasyon:** boses at transcript ang pangunahing batayan, kaya mas mahina ito sa mga clip na puro aksyon at walang salita.

## Detalyadong edit (mano-mano)

1. Gumawa ng plano nang hindi pa nire-render:
   ```bash
   python python/edit.py all raw-videos/my_video.mp4 --name my_video --plan-only
   ```
2. Buksan ang `renderer/public/work/my_video/edit.json` at baguhin o dagdagan. Ang `x`/`y` ay fraction ng screen (0 = kaliwa/itaas, 1 = kanan/ibaba), at ang oras ay nasa segundo.
3. I-render:
   ```bash
   python python/edit.py render --name my_video
   ```
4. Para makita habang ine-edit: `cd renderer && npm run studio`

### Mga puwedeng ilagay sa `edit.json`

```jsonc
// Caption: ilipat (y), palitan ang kulay ng salita, gawing *action* (italic)
{"start": 5.5, "end": 7.2, "y": 0.5, "style": "action",
 "lines": [[{"text": "*NOT", "start": 5.5, "end": 5.8, "color": "red"},
            {"text": "WORKING*", "start": 5.8, "end": 6.2, "color": "red"}]]}

// ❌/✅ sa dulo ng salita
{"text": "CAR", "start": 17.0, "end": 17.2, "color": "red", "emoji": "❌"}

// Emoji o pop-up (size = fraction ng lapad)
"emojis":   [{"emoji": "😂", "start": 17.0, "end": 19.0, "x": 0.5, "y": 0.42, "size": 0.18}]

// Pulang arrow (x,y = dulo ng arrow; angle = direksyon sa degrees, 90 = pababa)
"arrows":   [{"start": 5.5, "end": 7.2, "x": 0.6, "y": 0.62, "angle": 45}]

// Berdeng bilog na sumusunod sa bagay
"circles":  [{"start": 9.2, "end": 10.5, "keyframes": [{"t": 9.2, "x": 0.45, "y": 0.8}, {"t": 10.5, "x": 0.6, "y": 0.6}]}]

// Pulang spot sa sahig o tubig
"ellipses": [{"start": 13, "end": 15, "x": 0.5, "y": 0.8, "w": 0.7, "h": 0.06}]

// Name tag sa ulo, may HP hearts na nababawasan
"nameTags": [{"start": 0, "end": 2, "text": "ISHOWSPEED", "x": 0.3, "y": 0.24, "color": "red", "hearts": 4, "heartLoss": [1.0]}]

// Title card / kabanata
"titleCards": [{"start": 0, "end": 1.5, "line1": "SPEED IN MANILA", "line2": "(2026)"}]

// Flash transition: white, red, green, yellow, orange, magenta, bw, blur, glitch
"flashes":  [{"time": 7.3, "type": "bw", "duration": 0.4, "zoom": true}]

// Punch-in zoom
"zooms":    [{"start": 12.0, "end": 13.5, "scale": 1.2, "x": 0.5, "y": 0.4}]

// SFX sa tiyak na oras
"sfx":      [{"time": 7.25, "file": "sounds/sfx/whoosh_1.mp3", "volume": 0.8}]
```


**Tracking ng name tag** — lagyan ng `keyframes` para sumunod ang text sa tao:
```json
"nameTags": [{"start": 0.35, "end": 2.3, "text": "BTS", "color": "cyan",
  "keyframes": [{"t": 0.35, "x": 0.437, "y": 0.448}, {"t": 1.4, "x": 0.375, "y": 0.402}, {"t": 2.3, "x": 0.15, "y": 0.375}]}]
```
Pwede ring auto: `python3 python/track.py <video> --start <sec> --end <sec> --box x,y,w,h --anchor top` (OpenCV tracker, minsan nag-d-drift kapag lumalaki ang tao — i-check at ayusin by hand).

**Background music** na may ducking (humihina kapag may nagsasalita):
```json
"music": {"file": "sounds/music/ref_speed_wwe_music.m4a", "start": 0.3, "volume": 0.4, "duck": 0.35}
```

Mga kulay: `white`, `green`, `red`, `yellow`, `magenta`, `cyan`, `orange` (o anumang `#hex`).

## Emoji

3D emoji mula sa [Microsoft Fluent Emoji](https://github.com/microsoft/fluentui-emoji) (MIT license), awtomatikong dina-download.
Nasa `python/editor/emoji.py` ang listahan. Magdagdag doon kung may kulang.

## Lisensya ng Remotion

Libre ang Remotion para sa mga indibidwal at kumpanyang may 3 empleyado o mas kaunti. Tingnan ang remotion.dev/license.


## Background music library (`background-music/`)

Bawat kanta ay naka-catalog sa `background-music/library.json`: mood, BPM, haba, lakas (LUFS) at **drop** (segundo kung saan bumabagsak ang beat).

| File | Mood | BPM | Drop | Bagay sa |
|---|---|---|---|---|
| `01_aura_suelta-el-miedo_108bpm.mp3` | aura, emotional, cinematic | 108 | 14.72s | pagkikita sa sikat, emotional, ending reveal |
| `02_aura_phonk-hyper-slowed_102bpm.mp3` | aura, phonk, dark, flex | 102 | 6.7s | aura moment, slow-mo, dominating |
| `03_hype_funk-chaos_97bpm.mp3` | hype, chaos, funny, shock | 97 | 4.78s | kalokohan, gulat/scare, mabilis na edit |
| `04_fight_hard-phonk_136bpm.mp3` | fight, intense, sports | 136 | 13.15s | away, wrestling, kompetisyon |
| `05_tension_beat-switch_88bpm.mp3` | tension, drama, confrontation | 88 | 11.5s | harapan, "wait for it", before→after |
| `06_flex_cool-chill_94bpm.mp3` | flex, cool, chill, luxury | 94 | 17.0s | kotse/pera/luxury, relaxed na kwentuhan |
| `07_sigma_calm-cold_100bpm.mp3` | sigma, calm, unbothered | 100 | – | deadpan reaction, maraming salita |
| `08_sigma_br-funk-cocky_88bpm.mp3` | sigma, funk, cocky, rizz | 88 | 7.5s | rizz/cocky moment (⚠️ may Portuguese lyrics) |
| `09_comeback_quiet-to-drop_100bpm.mp3` | comeback, revenge, aura | 100 | 7.3s | clapback/payback, tahimik tapos BOOM |
| `sounds/music/ref_speed_wwe_music.m4a` | hype, chaos, funny | – | – | chaotic IRL, mahabang clip |

Puwedeng maraming mood: `--mood aura,comeback` (mas mataas ang priority ng nauna).

Gamit:
```bash
python3 python/edit.py all raw-videos/x.mp4 --name x --mood aura --ending "BRO HAS AURA" --ending-emoji 🔥
python3 python/edit.py all raw-videos/x.mp4 --name x --music auto
```
Awtomatikong itinatapat ng editor ang **drop** ng kanta sa climax ng video (simula ng ending, o ang flash na malapit sa 70%), nilele-level ang volume ayon sa LUFS, at hinihinaan habang may nagsasalita.

**Pagdagdag ng bagong kanta:** ilagay sa `background-music/` na may pangalang `NN_mood_pangalan_BPMbpm.mp3`, tapos magdagdag ng entry sa `library.json` (o ipagawa kay Claude — pakikinggan/i-a-analyze niya ang BPM, drop, lyrics at mood).


## SFX compilation → hiwa-hiwalay na sound effects (`python/sfx_chop.py`)

```bash
python3 python/sfx_chop.py chop compilation.mp3            # hahatiin sa tahimik na pagitan
python3 python/sfx_chop.py chop comp.mp3 --db -64 --min-silence 0.01 --cuts 2.8,4.12   # magkakadikit na sounds
# i-edit ang "name" sa sounds/sfx/_chop/segments.json (o "skip"), tapos:
python3 python/sfx_chop.py apply
```
- Bawat sound ay ini-normalize sa -3 dBFS at pinapangalanang `<uri>_<detalye>_NN.wav`.
- **Duplicate check:** bago isama, ikinukumpara ang "fingerprint" ng tunog sa lahat ng nasa `sounds/sfx/` (kahit iba ang lakas, format o may konting katahimikan). Kapag ≥90% pareho, hindi na isasama.
- Ang unang salita ng pangalan ang uri na ginagamit ng editor: `whoosh`, `impact`, `pop`, `ding`, `riser`, `typing`, `flash`, `glitch`, `drone`, `buzzer`, `meme`.
- `meme_*` (laugh, get out, yooo) at `drone_*` ay hindi awtomatikong inilalagay: ilagay nang manual sa `sfx` ng `edit.json` sa tamang moment.


## Skull ending ☠️ at attempt counter (mula sa references batch 2)

```bash
# skull ending (default kapag walang --ending-emoji): ☠️ + orange-red na text, madilim/B&W na video
python3 python/edit.py all raw-videos/x.mp4 --name x --ending "BRO WILL REMEMBER" --freeze-end

# emoji ending (dati): --ending "KINDEST EVER" --ending-emoji ❤️   (o --ending-style emoji)

# attempt counter: oras lang = bagong attempt, oras=resulta = failed / almost / perfect / success / failed-again
python3 python/edit.py all raw-videos/x.mp4 --name x \
    --attempts "8.8,10.1=failed,13.9,15.2=almost,18.9,21.5=perfect" --ending "BRO CAN DO ANYTHING"
```
- Attempt labels: `*FIRST ATTEMPT*` (green) → `*SECOND ATTEMPT*` (yellow) → `*THIRD ATTEMPT*` (red)..., maliit na typing text sa itaas (Y 0.10).
- `failed` = pulang tint + impact, `perfect` = berdeng tint + shimmer, `almost` = cyan. Puwede ring sariling text: `12.5=SO CLOSE`.
- Sa `edit.json`: `ending.style: "skull"`, `ending.freeze: true`, at `tints: [{"start", "end", "color", "strength"}]` para sa kahit anong full-frame na kulay.
- Mabilis na preview ng ilang frame: `cd renderer && node stills.mjs ../renderer/public/work/<name>/edit.json /tmp/out 5,10,20`

## Post checklist (from YouTube Studio analytics, Dec 2026)
The flash-forward + rewind hook works: Bridge_Jump v2 had 83% "stayed to watch" (the channel's typical range is 40–55%) and 109% average viewed. Keep it on every edit.

**Rewind sound (dapat sabay sa video):** isang `whoosh_reverse_01` lang, pinutol sa eksaktong haba ng rewind gamit ang `seek`/`dur` (hal. `{"file": ..., "time": 1.8, "seek": 0.49, "dur": 0.9}`), para tumapos ang swell sa paglapag. Walang glitch, stutter o scrub na nagpapatong-patong.

**SFX rule (feedback ng user):** may SFX lang kapag may **nakikitang galaw**: wasiwas (whoosh, nagsisimula sa mismong swing), tama o hiwa (`impact_snap` + `impact_boom-bass`, eksakto sa frame ng contact), sigaw o reveal (isang boom), riser na **tumatapos** sa climax (`seek`/`dur`), at skull ending. Bawal ang meme sounds sa ibabaw ng sariling sigaw ng tao, whoosh sa bawat jump cut, at chime o shutter na walang kaugnay na nangyayari. Hanapin muna ang eksaktong frame ng galaw bago maglagay ng SFX.

After publishing:
1. **Pinned question comment:** post a short question viewers can answer fast (yes/no, a number, "what would you do"), then pin it. Every `*_POST.md` has one ready.
2. **Reply to or heart the early comments** within the first hour.
3. **Don't touch it for 24–48 hours:** no changes to the title, thumbnail or video, and no delete/re-upload. Wait for the retention curve.
4. **Leave 24 hours between uploads.** Best time is 8:00 AM PH (7 PM EST).

## Tracked 9:16 crop (default para sa landscape na stream)
Gaya ng references, **full 9:16 na walang blur**. Sa bawat segment, itakda ang gitna ng crop (x 0–1) sa taong nagsasalita o nagre-react, may pan sa loob ng segment at hard cut sa pagitan. Tingnan ang `SEG` sa `results/Samurai_Safety_Sword.build_source.py`. Pagkatapos, `--fit crop` at standard na layout ng captions (speech y≈0.62, action y≈0.27).

**Linaw / totoong 1080p (para sa 360p–720p na source):** huwag i-scale gamit ang ffmpeg. I-crop sa native na laki, tapos AI upscale (Real-ESRGAN general-x4v3, ONNX, CPU lang, ~0.5 s/frame):
```bash
python3 results/Samurai_Safety_Sword.build_source.py --hd    # crop 202x360 -> python/upscale.py -> 1080x1920
python3 python/upscale.py in_native.mp4 out_1080.mp4 --blend 0.85   # standalone
```
Nasa `models/realesr-general-x4v3.onnx` ang model (ginawa ng `python/esrgan_onnx.py` mula sa opisyal na `.pth`). Pinakamalinaw pa rin kung 1080p ang download ng stream mismo.

## Blur-fit layout (kapag kailangang makita ang buong frame)
Kapag `--fit blur` (hal. 360p na stream), nasa gitna ang buong frame (y ≈ 0.34–0.66). Ilagay ang **action captions sa taas (y 0.25)** at ang **speech sa ilalim (y ≈ 0.745)**, at ilipat ang watermark sa loob ng frame gamit ang `"watermarkY": 0.62` sa `edit.json`. Huwag lalampas sa ~4 maiikling salita bawat linya para hindi lumiit ang font. Halimbawa: `results/Samurai_Safety_Sword.author_plan.py`.
