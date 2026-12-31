// 2D anime-style na narrator ("KAI", orihinal na mascot ng dailyidols; AI-generated na art sa public/chars/kai_base.png).
// Bumubuka ang bibig ayon sa boses (env), kumukurap, humihinga/umuugoy, at nagre-react (talon, iling, tawa, tagilid)
// na may emoji bubble sa tabi ng ulo. Lahat ng sukat sa loob ng SVG ay nasa pixel ng 512x768 na art.
import React from "react";
import { Easing, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import type { StickGesture, StickNarrator } from "../types";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const wob = (t: number, a: number) => Math.sin(t * 1.7 + a) * 0.6 + Math.sin(t * 3.1 + a * 2.3) * 0.3 + Math.sin(t * 5.3 + a * 0.7) * 0.1;

// sukat ng art at posisyon ng mukha (pixel sa 512x768)
const ART = { w: 512, h: 768, mouth: [257, 276], eyes: [[212, 213], [298, 213]], skin: "rgb(255,236,227)", head: [256, 150] };

const EMO: Record<StickGesture["type"], string> = {
  point: "1f449", pointLeft: "1f449", shrug: "1f937", shock: "1f631", wave: "1f44b", facepalm: "1f926", laugh: "1f602", think: "1f914",
};

export const AnimeNarratorView: React.FC<{ s: StickNarrator }> = ({ s }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  if (t < s.start - 0.01 || t > s.end) return null;

  const env = s.env ?? [];
  const k = Math.round((t - (s.envStart ?? 0)) * (s.envFps ?? fps));
  let talk = Math.min(1, Math.max(0, env[k] ?? 0));
  const talkSlow = Math.min(1, Math.max(0, ((env[k - 3] ?? 0) + (env[k - 6] ?? 0) + (env[k] ?? 0)) / 3));
  const ph = (t + 0.7) % 3.4;
  const blink = ph < 0.1 ? 1 : 0;

  // galaw ng buong katawan (px sa frame, deg)
  const H = s.size * height, W = H * ART.w / ART.h, u = H / 700;
  let dx = 0, dy = -talkSlow * 7 * u, rot = Math.sin(t * 0.9) * 0.8 + wob(t * 0.8, 3) * talkSlow * 1.4, sc = 1 + Math.sin(t * 2.2) * 0.006;
  let emo: { hex: string; w: number; t0: number } | null = null;
  for (const g of s.gestures ?? []) {
    const d = g.duration ?? 1.2;
    const w = interpolate(t, [g.time - 0.12, g.time + 0.05, g.time + d - 0.2, g.time + d], [0, 1, 1, 0], { ...clamp, easing: Easing.inOut(Easing.cubic) });
    if (w <= 0) continue;
    const lt = t - g.time;
    switch (g.type) {
      case "shock": dy -= Math.max(0, Math.sin(Math.min(1, Math.max(0, lt / 0.45)) * Math.PI)) * 70 * u * w; dx += Math.sin(t * 55) * 5 * u * w; talk = Math.max(talk, 0.85 * w); break;
      case "laugh": dy -= Math.abs(Math.sin(t * 13)) * 14 * u * w; rot += Math.sin(t * 13) * 2.5 * w; talk = Math.max(talk, 0.55 * w * (0.6 + 0.4 * Math.abs(Math.sin(t * 13)))); break;
      case "think": rot -= 6 * w; dy += 4 * u * w; break;
      case "facepalm": rot += 5 * w; dy += 12 * u * w; break;
      case "point": rot += 4 * w; dx += 14 * u * w; break;
      case "pointLeft": rot -= 4 * w; dx -= 14 * u * w; break;
      case "shrug": dy -= Math.abs(Math.sin(lt * 7)) * 10 * u * w; break;
      case "wave": rot += Math.sin(t * 10) * 2.2 * w; break;
    }
    if (!emo || w > emo.w) emo = { hex: EMO[g.type], w, t0: g.time };
  }

  // pasok: umaakyat mula sa ibaba
  const enter = spring({ frame: frame - Math.round(s.start * fps), fps, config: { damping: 13, stiffness: 120, mass: 0.8 } });
  const exit = s.exitAt ? interpolate(t, [s.exitAt, s.exitAt + 0.3], [0, 1], clamp) : 0;
  const left = s.x * width - W / 2, top = s.y * height - H;

  // bibig: hugis-D na bumubuka; tinatakpan muna ng kulay-balat ang orihinal na ngiti
  const [mx, my] = ART.mouth;
  const mw = 30 + talk * 7, mh = 2.5 + talk * 17, y0 = my - 3;
  const mouthPath = `M ${mx - mw / 2} ${y0} Q ${mx} ${y0 - 2.5} ${mx + mw / 2} ${y0} Q ${mx + mw / 2 - 2} ${y0 + mh * 1.25} ${mx} ${y0 + mh * 1.3} Q ${mx - mw / 2 + 2} ${y0 + mh * 1.25} ${mx - mw / 2} ${y0} Z`;

  const ePop = emo ? spring({ frame: frame - Math.round(emo.t0 * fps), fps, config: { damping: 9, stiffness: 220, mass: 0.6 } }) : 0;
  return (
    <div style={{ position: "absolute", left: left + dx, top: top + dy + (1 - enter) * H * 0.7 + exit * H, width: W, height: H,
      transform: `rotate(${rot}deg) scale(${sc})`, transformOrigin: "50% 100%", opacity: Math.min(1, enter * 1.4) * (1 - exit) }}>
      <Img src={staticFile(s.art ?? "chars/kai_base.png")} style={{ width: "100%", height: "100%", filter: "drop-shadow(0 6px 14px rgba(0,0,0,0.55))" }} />
      <svg viewBox={`0 0 ${ART.w} ${ART.h}`} style={{ position: "absolute", left: 0, top: 0, width: "100%", height: "100%" }}>
        {talk > 0.06 ? (
          <g>
            <ellipse cx={mx} cy={my} rx={24} ry={8.5} fill={ART.skin} />
            <clipPath id="kaiMouth"><path d={mouthPath} /></clipPath>
            <path d={mouthPath} fill="#4a1418" />
            <g clipPath="url(#kaiMouth)">
              <rect x={mx - mw / 2} y={y0 - 3} width={mw} height={4.5} fill="#ffffff" />
              <ellipse cx={mx} cy={y0 + mh * 1.2} rx={mw * 0.3} ry={mh * 0.35} fill="#e0697a" />
            </g>
            <path d={mouthPath} fill="none" stroke="#2a0a0c" strokeWidth={1.4} />
          </g>
        ) : null}
        {blink ? ART.eyes.map(([ex, ey], i) => (
          <g key={i}>
            <ellipse cx={ex} cy={ey} rx={22} ry={15} fill={ART.skin} />
            <path d={`M ${ex - 20} ${ey + 1} Q ${ex} ${ey + 8} ${ex + 20} ${ey + 1}`} fill="none" stroke="#1b1b22" strokeWidth={3} strokeLinecap="round" />
          </g>
        )) : null}
      </svg>
      {emo && emo.w > 0.05 ? (
        <Img src={staticFile(`emoji/${emo.hex}.png`)} style={{ position: "absolute", width: W * 0.3, left: W * 0.68, top: H * 0.02,
          transform: `scale(${ePop * emo.w}) rotate(${Math.sin(t * 6) * 8}deg)`, filter: "drop-shadow(0 4px 8px rgba(0,0,0,0.5))" }} />
      ) : null}
    </div>
  );
};
