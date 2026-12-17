import React from "react";
import { AbsoluteFill, Easing, OffthreadVideo, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Captions } from "./components/Captions";
import {
  ArrowView,
  CircleView,
  EllipseView,
  EmojiView,
  EndingView,
  NameTagView,
  TitleCardView,
  Watermark,
} from "./components/Overlays";
import { loadFonts } from "./style";
import type { EditPlan, Flash } from "./types";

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

  let origin = "50% 50%";
  const z = plan.zooms.find((z) => t >= z.start && t < z.end);
  if (z && z.x !== undefined && z.y !== undefined) origin = `${z.x * 100}% ${z.y * 100}%`;

  const e = plan.ending;
  if (e && t >= e.start) {
    // ending: blur + darken + mabagal na zoom-in
    const k = interpolate(t, [e.start, e.start + 0.3], [0, 1], clamp);
    blur = Math.max(blur, 7 * k);
    bright = bright * (1 - 0.32 * k);
    scale = Math.max(scale, 1 + 0.06 * interpolate(t, [e.start, plan.duration], [0, 1], clamp));
  }

  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#000" }}>
      <AbsoluteFill
        style={{
          transform: `translateX(${shiftX}px) scale(${scale})`,
          transformOrigin: origin,
          filter: `grayscale(${gray}) blur(${blur}px) brightness(${bright}) hue-rotate(${hue}deg)`,
        }}
      >
        <OffthreadVideo src={staticFile(plan.video)} muted style={{ width: "100%", height: "100%", objectFit: "cover" }} />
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

export const Main: React.FC<{ plan: EditPlan }> = ({ plan }) => {
  const p = plan.colors ?? {};
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <VideoLayer plan={plan} />
      {/* 2. highlights */}
      {plan.ellipses.map((e, i) => <EllipseView key={`el${i}`} e={e} palette={p} />)}
      {plan.circles.map((c, i) => <CircleView key={`c${i}`} c={c} palette={p} />)}
      {/* 3. arrows, name tags */}
      {plan.arrows.map((a, i) => <ArrowView key={`a${i}`} a={a} palette={p} />)}
      {plan.nameTags.map((n, i) => <NameTagView key={`n${i}`} n={n} palette={p} />)}
      {/* 4. emoji */}
      {plan.emojis.map((e, i) => <EmojiView key={`e${i}`} e={e} />)}
      {/* 5. captions at title cards */}
      <Captions captions={plan.captions} palette={p} />
      {plan.titleCards.map((c, i) => <TitleCardView key={`t${i}`} c={c} palette={p} />)}
      {/* 6. watermark */}
      <Watermark text={plan.watermark} />
      {plan.ending ? <EndingView e={plan.ending} palette={p} /> : null}
      {/* 7. flashes sa ibabaw ng lahat */}
      <FlashLayer flashes={plan.flashes} />
    </AbsoluteFill>
  );
};
