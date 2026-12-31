import React from "react";
import { AbsoluteFill, Easing, Freeze, OffthreadVideo, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Captions } from "./components/Captions";
import { StickmanView } from "./components/Stickman";
import { AnimeNarratorView } from "./components/AnimeNarrator";
import {
  ArrowView,
  CircleView,
  EllipseView,
  EmojiView,
  EndingView,
  NameTagView,
  ProgressView,
  StampView,
  TitleCardView,
  Watermark,
} from "./components/Overlays";
import { loadFonts, resolveColor } from "./style";
import type { EditPlan, Flash, Grade, Tint } from "./types";

loadFonts();

const FLASH_COLOR: Record<string, string> = {
  white: "rgba(255,255,255,1)",
  red: "rgba(255,25,25,0.75)",
  green: "rgba(57,255,20,0.7)",
  yellow: "rgba(255,230,0,0.65)",
  orange: "rgba(255,140,0,0.7)",
  magenta: "rgba(255,43,214,0.65)",
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// Lakas ng flash sa oras t (0..1): mabilis pumasok, medyo mabagal lumabas
const flashAmount = (f: Flash, t: number) => {
  const d = f.duration;
  if (t < f.time - d * 0.4 || t > f.time + d) return 0;
  return interpolate(t, [f.time - d * 0.4, f.time, f.time + d], [0, 1, 0], clamp);
};

const VideoLayer: React.FC<{ plan: EditPlan }> = ({ plan }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;

  let gray = 0;
  let blur = 0;
  let bright = 1;
  let scale = 1;
  let shiftX = 0;
  let hue = 0;
  let contrast = 1;

  for (const f of plan.flashes) {
    const a = flashAmount(f, t);
    if (f.type === "bw") {
      // black & white na unti-unting bumabalik ang kulay
      const g = interpolate(t, [f.time - 0.02, f.time, f.time + f.duration + 0.5], [0, 1, 0], clamp);
      gray = Math.max(gray, g);
      bright = Math.max(bright, 1 + a * 0.8);
    } else if (f.type === "blur") {
      blur = Math.max(blur, a * 40);
    } else if (f.type === "glitch") {
      shiftX += a * 30 * Math.sin(frame * 2.3);
      hue += a * 90;
    }
    if (f.zoom && t >= f.time && t < f.time + 0.45) {
      // punch-in zoom pagkatapos ng flash
      scale = Math.max(scale, interpolate(t, [f.time, f.time + 0.45], [1.12, 1], { ...clamp, easing: Easing.out(Easing.cubic) }));
    }
  }

  for (const z of plan.zooms) {
    if (t >= z.start && t < z.end) {
      const ramp = interpolate(t, [z.start, z.start + 0.15, z.end - 0.1, z.end], [1, z.scale, z.scale, 1], clamp);
      scale = Math.max(scale, ramp);
    }
  }

  // noir grade: B&W + mataas na contrast (mabilis pumasok/lumabas)
  for (const g of plan.grades ?? []) {
    const k = interpolate(t, [g.start, g.start + 0.08, g.end - 0.08, g.end], [0, 1, 1, 0], clamp);
    if (k > 0 && g.type === "noir") {
      gray = Math.max(gray, k);
      contrast = Math.max(contrast, 1 + 0.35 * k);
      bright = bright * (1 - 0.08 * k);
    }
  }

  let origin = "50% 50%";
  const z = plan.zooms.find((z) => t >= z.start && t < z.end);
  if (z && z.x !== undefined && z.y !== undefined) origin = `${z.x * 100}% ${z.y * 100}%`;

  const e = plan.ending;
  if (e && t >= e.start) {
    const k = interpolate(t, [e.start, e.start + 0.3], [0, 1], clamp);
    if (e.style === "case") {
      // case ending: kupas na kulay, mataas na contrast, bahagyang zoom-in
      gray = Math.max(gray, 0.55 * k);
      contrast = Math.max(contrast, 1 + 0.25 * k);
      scale = Math.max(scale, 1 + 0.04 * interpolate(t, [e.start, plan.duration], [0, 1], clamp));
    } else if (e.style === "photo") {
      // photo ending: malinaw na litrato (walang blur/dilim), bahagyang zoom-in
      scale = Math.max(scale, 1 + 0.03 * interpolate(t, [e.start, plan.duration], [0, 1], clamp));
    } else if (e.style === "skull") {
      // skull ending: halos B&W, madilim, konting blur, mabagal na zoom-in
      gray = Math.max(gray, 0.85 * k);
      blur = Math.max(blur, 3 * k);
      bright = bright * (1 - 0.42 * k);
      scale = Math.max(scale, 1.04 + 0.08 * interpolate(t, [e.start, plan.duration], [0, 1], clamp));
    } else {
      // ending: blur + darken + mabagal na zoom-in
      blur = Math.max(blur, 7 * k);
      bright = bright * (1 - 0.32 * k);
      scale = Math.max(scale, 1 + 0.06 * interpolate(t, [e.start, plan.duration], [0, 1], clamp));
    }
  }
  const video = <OffthreadVideo src={staticFile(plan.video)} muted style={{ width: "100%", height: "100%", objectFit: "cover" }} />;
  const frozen = e && e.freeze && t >= e.start ? <Freeze frame={Math.round(e.start * fps)}>{video}</Freeze> : video;

  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#000" }}>
      <AbsoluteFill
        style={{
          transform: `translateX(${shiftX}px) scale(${scale})`,
          transformOrigin: origin,
          filter: `grayscale(${gray}) contrast(${contrast}) blur(${blur}px) brightness(${bright}) hue-rotate(${hue}deg)`,
        }}
      >
        {frozen}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const FlashLayer: React.FC<{ flashes: Flash[] }> = ({ flashes }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {flashes.map((f, i) => {
        const col = FLASH_COLOR[f.type];
        if (!col) return null;
        const a = flashAmount(f, t);
        if (a <= 0) return null;
        return <AbsoluteFill key={i} style={{ backgroundColor: col, opacity: a, mixBlendMode: f.type === "white" ? "normal" : "screen" }} />;
      })}
    </AbsoluteFill>
  );
};

// Buong-frame na color tint (pula sa FAILED, berde sa PERFECT): mabilis pumasok/lumabas
const TintLayer: React.FC<{ tints: Tint[]; palette: Record<string, string> }> = ({ tints, palette }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {tints.map((x, i) => {
        if (t < x.start || t > x.end) return null;
        const a = interpolate(t, [x.start, x.start + 0.06, x.end - 0.12, x.end], [0, 1, 1, 0], clamp) * (x.strength ?? 0.55);
        return <AbsoluteFill key={i} style={{ backgroundColor: resolveColor(x.color, palette), opacity: a, mixBlendMode: "color" }} />;
      })}
    </AbsoluteFill>
  );
};

// Noir overlay: vignette + gumagalaw na film grain + manipis na gasgas, habang may noir grade
const GradeLayer: React.FC<{ grades: Grade[] }> = ({ grades }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  const g = grades.find((x) => x.type === "noir" && t >= x.start && t < x.end);
  if (!g) return null;
  const k = interpolate(t, [g.start, g.start + 0.08, g.end - 0.08, g.end], [0, 1, 1, 0], clamp);
  const seed = frame % 8;
  const scratchX = ((frame * 37) % 97) / 97;
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: k }}>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.62) 100%)" }} />
      <svg width={width} height={height} style={{ position: "absolute", opacity: 0.16, mixBlendMode: "overlay" }}>
        <filter id={`grain${seed}`}><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={2} seed={seed} stitchTiles="stitch" /></filter>
        <rect width="100%" height="100%" filter={`url(#grain${seed})`} />
      </svg>
      {frame % 5 < 2 ? <div style={{ position: "absolute", left: scratchX * width, top: 0, width: 2, height, background: "rgba(255,255,255,0.18)" }} /> : null}
    </AbsoluteFill>
  );
};

export const Main: React.FC<{ plan: EditPlan }> = ({ plan }) => {
  const p = plan.colors ?? {};
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <VideoLayer plan={plan} />
      <TintLayer tints={plan.tints ?? []} palette={p} />
      <GradeLayer grades={plan.grades ?? []} />
      {/* 2. highlights */}
      {plan.ellipses.map((e, i) => <EllipseView key={`el${i}`} e={e} palette={p} />)}
      {plan.circles.map((c, i) => <CircleView key={`c${i}`} c={c} palette={p} />)}
      {/* 3. arrows, name tags */}
      {plan.arrows.map((a, i) => <ArrowView key={`a${i}`} a={a} palette={p} />)}
      {plan.nameTags.map((n, i) => <NameTagView key={`n${i}`} n={n} palette={p} />)}
      {(plan.progress ?? []).map((g, i) => <ProgressView key={`g${i}`} g={g} palette={p} />)}
      {(plan.stamps ?? []).map((s, i) => <StampView key={`s${i}`} s={s} i={i} palette={p} />)}
      {/* 4. emoji */}
      {plan.emojis.map((e, i) => <EmojiView key={`e${i}`} e={e} />)}
      {/* 4b. 3D stickman narrator */}
      {(plan.stickman ?? []).map((s, i) => (s.char === "kai" ? <AnimeNarratorView key={`sm${i}`} s={s} /> : <StickmanView key={`sm${i}`} s={s} />))}
      {/* 5. captions at title cards */}
      <Captions captions={plan.captions} palette={p} />
      {plan.titleCards.map((c, i) => <TitleCardView key={`t${i}`} c={c} palette={p} />)}
      {/* 6. watermark */}
      <Watermark text={plan.watermark} y={plan.watermarkY} />
      {plan.ending ? <EndingView e={plan.ending} palette={p} /> : null}
      {/* 7. flashes sa ibabaw ng lahat */}
      <FlashLayer flashes={plan.flashes} />
    </AbsoluteFill>
  );
};
