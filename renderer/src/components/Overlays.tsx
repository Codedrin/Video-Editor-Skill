import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { TYPE_FONT, FONT, resolveColor, textGlow } from "../style";
import type { Arrow, Circle, Ellipse, EmojiItem, NameTag, Progress, Stamp, TitleCard } from "../types";

type P = { palette: Record<string, string> };

const usePop = (start: number, end: number) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const visible = t >= start && t < end;
  const s = spring({ frame: frame - Math.round(start * fps), fps, config: { damping: 9, stiffness: 220, mass: 0.7 } });
  const out = interpolate(t, [end - 0.12, end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return { visible, s, out, t, frame, fps };
};

// ------------------------------------------------------------ Emoji / PNG pop-up
export const EmojiView: React.FC<{ e: EmojiItem }> = ({ e }) => {
  const { visible, s, out, t } = usePop(e.start, e.end);
  const { width, height } = useVideoConfig();
  if (!visible || !e.src) return null;
  const size = e.size * width;
  const bob = 1 + 0.03 * Math.sin((t - e.start) * 6);
  return (
    <Img
      src={staticFile(e.src)}
      style={{
        position: "absolute",
        width: size,
        height: size,
        left: e.x * width - size / 2,
        top: e.y * height - size / 2,
        transform: `scale(${s * bob * out})`,
        filter: "drop-shadow(0 0 18px rgba(255,255,255,0.35)) drop-shadow(0 8px 14px rgba(0,0,0,0.6))",
      }}
    />
  );
};

// ------------------------------------------------------------ Arrow
export const ArrowView: React.FC<{ a: Arrow } & P> = ({ a, palette }) => {
  const { visible, s, out, t } = usePop(a.start, a.end);
  const { width, height } = useVideoConfig();
  if (!visible) return null;
  const len = (a.size ?? 0.15) * width;
  const color = resolveColor(a.color ?? "red", palette);
  const bounce = Math.sin((t - a.start) * 9) * len * 0.06; // gumagalaw papunta sa target
  return (
    <div
      style={{
        position: "absolute",
        left: a.x * width,
        top: a.y * height,
        width: 0,
        height: 0,
        transform: `rotate(${a.angle}deg)`,
      }}
    >
      <svg
        width={len}
        height={len * 0.55}
        viewBox="0 0 100 55"
        style={{
          position: "absolute",
          left: -len - bounce,
          top: -(len * 0.55) / 2,
          transform: `scale(${s * out})`,
          transformOrigin: "100% 50%",
          filter: `drop-shadow(0 0 10px ${color}) drop-shadow(0 6px 8px rgba(0,0,0,0.6))`,
          overflow: "visible",
        }}
      >
        <path d="M2 20 L62 20 L62 4 L98 27.5 L62 51 L62 35 L2 35 Z" fill={color} stroke="#fff" strokeWidth={4} strokeLinejoin="round" />
      </svg>
    </div>
  );
};

// ------------------------------------------------------------ Tracking circle
const interpKey = (k: Circle["keyframes"], t: number) => {
  if (k.length === 1) return k[0];
  const ts = k.map((p) => p.t);
  return {
    t,
    x: interpolate(t, ts, k.map((p) => p.x), { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
    y: interpolate(t, ts, k.map((p) => p.y), { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
  };
};

export const CircleView: React.FC<{ c: Circle } & P> = ({ c, palette }) => {
  const { visible, s, out, t } = usePop(c.start, c.end);
  const { width, height } = useVideoConfig();
  if (!visible) return null;
  const d = (c.size ?? 0.25) * width;
  const p = interpKey(c.keyframes, t);
  const color = resolveColor(c.color ?? "green", palette);
  const stroke = width * 0.012;
  return (
    <div
      style={{
        position: "absolute",
        left: p.x * width - d / 2,
        top: p.y * height - d / 2,
        width: d,
        height: d,
        borderRadius: "50%",
        border: `${stroke}px solid ${color}`,
        boxShadow: `0 0 ${stroke * 2}px ${color}, inset 0 0 ${stroke * 2}px ${color}, 0 0 0 ${stroke * 0.35}px rgba(0,0,0,0.6)`,
        transform: `scale(${interpolate(s, [0, 1], [1.6, 1]) * out})`,
        opacity: Math.min(1, s * 2) * out,
      }}
    />
  );
};

// ------------------------------------------------------------ Spot ellipse (sa sahig/tubig)
export const EllipseView: React.FC<{ e: Ellipse } & P> = ({ e, palette }) => {
  const { visible, s, out } = usePop(e.start, e.end);
  const { width, height } = useVideoConfig();
  if (!visible) return null;
  const color = resolveColor(e.color ?? "red", palette);
  const w = e.w * width;
  const h = e.h * height;
  return (
    <div
      style={{
        position: "absolute",
        left: e.x * width - w / 2,
        top: e.y * height - h / 2,
        width: w,
        height: h,
        borderRadius: "50%",
        background: color,
        opacity: 0.85 * out,
        boxShadow: `0 0 40px ${color}`,
        transform: `scale(${s})`,
      }}
    />
  );
};

// ------------------------------------------------------------ Name tag + HP hearts
export const NameTagView: React.FC<{ n: NameTag } & P> = ({ n, palette }) => {
  const { visible, s, out, t } = usePop(n.start, n.end);
  const { width, height } = useVideoConfig();
  if (!visible) return null;
  const color = resolveColor(n.color ?? "cyan", palette);
  const px = 0.062 * width;
  const pos = n.keyframes && n.keyframes.length ? interpKey(n.keyframes, t) : { x: n.x, y: n.y };
  const lost = (n.heartLoss ?? []).filter((x) => t >= x).length;
  const hearts = n.hearts ?? 0;
  return (
    <div
      style={{
        position: "absolute",
        left: pos.x * width,
        top: pos.y * height,
        transform: `translate(-50%, -100%) scale(${s * out})`,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        fontFamily: FONT,
        fontWeight: 900,
        fontSize: px,
        color,
        textShadow: textGlow(color, px, true),
        whiteSpace: "nowrap",
      }}
    >
      {hearts > 0 ? (
        <div style={{ display: "flex", gap: px * 0.12, marginBottom: px * 0.25 }}>
          {Array.from({ length: hearts }, (_, i) => (
            <svg key={i} width={px * 1.1} height={px} viewBox="0 0 24 22" style={{ filter: "drop-shadow(0 0 6px rgba(255,0,0,0.8))" }}>
              <path d="M12 21 L2.5 11.5 A5.5 5.5 0 0 1 12 4 A5.5 5.5 0 0 1 21.5 11.5 Z" fill={i < hearts - lost ? "#FF1E3C" : "#222"} stroke="#000" strokeWidth={1.5} />
            </svg>
          ))}
        </div>
      ) : null}
      <div>{n.text.toUpperCase()}</div>
      <div style={{ width: 0, height: 0, borderLeft: `${px * 0.4}px solid transparent`, borderRight: `${px * 0.4}px solid transparent`, borderTop: `${px * 0.5}px solid ${color}`, marginTop: px * 0.15, filter: `drop-shadow(0 0 6px ${color})` }} />
    </div>
  );
};

// ------------------------------------------------------------ Title card (hal. "ISHOWSPEED IN WWE (2024)")
export const TitleCardView: React.FC<{ c: TitleCard } & P> = ({ c, palette }) => {
  const { visible, s, out } = usePop(c.start, c.end);
  const { width, height } = useVideoConfig();
  if (!visible) return null;
  const px = 0.07 * width;
  const y1 = resolveColor("yellow", palette);
  const r = resolveColor("red", palette);
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <div style={{ position: "absolute", top: 0.475 * height, left: 0, right: 0, textAlign: "center", transform: `translateY(-50%) scale(${s})`, fontFamily: FONT, fontWeight: 900, fontStyle: "italic", fontSize: px, color: y1, textShadow: textGlow(y1, px, true), letterSpacing: "0.03em" }}>
        {c.line1.toUpperCase()}
      </div>
      {c.line2 ? (
        <div style={{ position: "absolute", top: 0.475 * height + px * 1.15, left: 0, right: 0, textAlign: "center", transform: `translateY(-50%) scale(${s})`, fontFamily: FONT, fontWeight: 900, fontStyle: "italic", fontSize: px, color: r, textShadow: textGlow(r, px, true) }}>
          {c.line2}
        </div>
      ) : null}
      {c.logo ? (
        <Img src={staticFile(c.logo)} style={{ position: "absolute", width: 0.18 * width, left: 0.41 * width, top: 0.475 * height + px * 2.1, transform: `scale(${s})`, filter: "drop-shadow(0 0 12px rgba(0,0,0,0.7))" }} />
      ) : null}
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------ Rubber stamp (case file): bumabagsak, may konting tilt at gasgas
const StampMark: React.FC<{ text: string; px: number; color: string; seed: number }> = ({ text, px, color, seed }) => (
  <div style={{ position: "relative", fontFamily: FONT, fontWeight: 900, fontSize: px, lineHeight: 1, color, whiteSpace: "nowrap",
    padding: `${px * 0.16}px ${px * 0.32}px`, border: `${Math.max(6, px * 0.13)}px solid ${color}`, borderRadius: px * 0.14,
    letterSpacing: "0.05em", textTransform: "uppercase", background: "rgba(0,0,0,0.18)",
    WebkitMaskImage: `repeating-linear-gradient(${35 + seed * 17}deg, #000 0 ${px * 0.5}px, rgba(0,0,0,0.82) ${px * 0.5}px ${px * 0.58}px)`,
    filter: "drop-shadow(0 0 2px rgba(0,0,0,0.9)) drop-shadow(0 4px 8px rgba(0,0,0,0.6))" }}>
    {text}
  </div>
);

export const StampView: React.FC<{ s: Stamp; i: number } & P> = ({ s, i, palette }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  if (t < s.start || t >= s.end) return null;
  const k = interpolate(t, [s.start, s.start + 0.11], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.quad) });
  const scale = interpolate(k, [0, 1], [2.3, 1]);
  const out = interpolate(t, [s.end - 0.12, s.end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const shake = t - s.start > 0.11 && t - s.start < 0.25 ? Math.sin(frame * 2.7) * 0.006 * width : 0;
  const px = (s.size ?? 0.085) * width;
  return (
    <div style={{ position: "absolute", left: s.x * width + shake, top: s.y * height, transform: `translate(-50%, -50%) rotate(${s.rotate ?? -8}deg) scale(${scale})`, opacity: k * out }}>
      <StampMark text={s.text} px={px} color={resolveColor(s.color ?? "#E3241B", palette)} seed={i} />
    </div>
  );
};

// case ending: naka-freeze, bumagsak ang malaking tatak (GUILTY), tapos tina-type ang hatol sa ilalim
const CaseEnding: React.FC<{ e: { start: number; text: string; color: string; stamp?: string; fade?: boolean } } & P> = ({ e, palette }) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  if (t < e.start) return null;
  const vig = interpolate(t, [e.start, e.start + 0.3], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const st = e.start + 0.2;
  const k = interpolate(t, [st, st + 0.12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.quad) });
  const shake = t - st > 0.12 && t - st < 0.32 ? Math.sin(frame * 2.9) * 0.012 * width : 0;
  const text = e.text.replace(/\*/g, "");
  const shown = Math.floor(interpolate(t, [st + 0.35, st + 0.35 + 0.05 * text.length], [0, text.length], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
  const px = Math.min(0.062 * width, (0.86 * width) / (text.length * 0.6));
  const color = resolveColor(e.color, palette);
  const fade = interpolate(frame, [durationInFrames - Math.round(0.5 * fps), durationInFrames - 1], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.quad) });
  return (
    <AbsoluteFill style={{ transform: `translateX(${shake}px)` }}>
      <AbsoluteFill style={{ opacity: vig, background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 40%, rgba(0,0,0,0.7) 100%)" }} />
      {t >= st ? (
        <div style={{ position: "absolute", left: width / 2, top: 0.57 * height, transform: `translate(-50%, -50%) rotate(-12deg) scale(${interpolate(k, [0, 1], [2.6, 1])})`, opacity: k * 0.95 }}>
          <StampMark text={e.stamp ?? "GUILTY"} px={0.15 * width} color={resolveColor("#E3241B", palette)} seed={3} />
        </div>
      ) : null}
      {shown > 0 ? (
        <div style={{ position: "absolute", left: 0, right: 0, top: 0.675 * height, display: "flex", justifyContent: "center", transform: "translateY(-50%)" }}>
          <div style={{ fontFamily: TYPE_FONT, fontWeight: 700, fontSize: px, color, background: "rgba(8,8,8,0.85)", padding: `${px * 0.14}px ${px * 0.4}px`, whiteSpace: "pre", textTransform: "uppercase" }}>
            {text.slice(0, shown)}
          </div>
        </div>
      ) : null}
      {e.fade === false ? null : <AbsoluteFill style={{ backgroundColor: "#000", opacity: fade }} />}
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------ Progress bar ("retention by action")
const progAt = (k: [number, number][], t: number) => {
  if (t <= k[0][0]) return k[0][1];
  for (let i = 1; i < k.length; i++) {
    if (t <= k[i][0]) {
      const [t0, v0] = k[i - 1];
      const [t1, v1] = k[i];
      return v0 + ((v1 - v0) * (t - t0)) / Math.max(t1 - t0, 1e-3);
    }
  }
  return k[k.length - 1][1];
};

export const ProgressView: React.FC<{ g: Progress } & P> = ({ g, palette }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  if (t < g.start || t >= g.end || !g.keyframes.length) return null;
  const v = Math.max(0, Math.min(100, progAt(g.keyframes, t)));
  const dv = progAt(g.keyframes, t) - progAt(g.keyframes, t - 0.15);
  const pulse = dv > 0.5 ? 1.06 : 1;
  const color = resolveColor(g.color ?? "yellow", palette);
  const w = 0.74 * width;
  const h = 0.022 * height;
  const px = 0.034 * width;
  const appear = interpolate(t, [g.start, g.start + 0.15], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const full = v >= 99.5;
  return (
    <div style={{ position: "absolute", left: width / 2 - w / 2, top: (g.y ?? 0.045) * height, width: w, opacity: appear, transform: `scale(${pulse})`, transformOrigin: "50% 50%" }}>
      <div style={{ display: "flex", justifyContent: "space-between", fontFamily: FONT, fontWeight: 900, fontSize: px, color: "#fff", textShadow: "0 2px 4px rgba(0,0,0,0.9), 0 0 2px #000", marginBottom: px * 0.2, letterSpacing: "0.04em" }}>
        <span>{g.label.toUpperCase()}</span>
        <span style={{ color: full ? color : "#fff" }}>{Math.round(v)}%</span>
      </div>
      <div style={{ position: "relative", width: w, height: h, borderRadius: h / 2, background: "rgba(0,0,0,0.6)", border: "3px solid rgba(255,255,255,0.9)", overflow: "hidden", boxShadow: "0 3px 10px rgba(0,0,0,0.5)" }}>
        <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: `${v}%`, background: color, boxShadow: `0 0 14px ${color}` }} />
      </div>
    </div>
  );
};

// ------------------------------------------------------------ Watermark
export const Watermark: React.FC<{ text: string; y?: number }> = ({ text, y }) => {
  const { width, height } = useVideoConfig();
  if (!text) return null;
  const px = 0.036 * width;
  return (
    <div
      style={{
        position: "absolute",
        top: (y ?? 0.76) * height, // default = 84% ng 3:4 frame ni Deagzz, ligtas sa YouTube UI
        left: 0,
        right: 0,
        textAlign: "center",
        transform: "translateY(-50%)",
        fontFamily: FONT,
        fontWeight: 800,
        fontSize: px,
        letterSpacing: "0.02em",
        color: "rgba(255,255,255,0.92)",
        textShadow: "0 2px 4px rgba(0,0,0,0.85), 0 0 2px #000",
      }}
    >
      {text}
    </div>
  );
};

// ------------------------------------------------------------ Ending (emoji + punchline + fade)
// Puting flat na skull & crossbones (gaya ng ending ng Deagzz)
export const SkullIcon: React.FC<{ size: number }> = ({ size }) => (
  <svg width={size} height={size} viewBox="0 0 100 100">
    <g stroke="#fff" strokeWidth={9} strokeLinecap="round">
      <line x1={18} y1={62} x2={82} y2={92} />
      <line x1={82} y1={62} x2={18} y2={92} />
    </g>
    <g fill="#fff">
      {[[15, 58], [12, 66], [85, 58], [88, 66], [15, 96], [12, 88], [85, 96], [88, 88]].map(([x, y], i) => (
        <circle key={i} cx={x} cy={y} r={6} />
      ))}
      <path d="M50 8 C28 8 18 23 18 40 C18 52 24 58 31 61 L31 70 C31 74 34 76 38 76 L62 76 C66 76 69 74 69 70 L69 61 C76 58 82 52 82 40 C82 23 72 8 50 8 Z" />
    </g>
    <g fill="#111">
      <ellipse cx={37} cy={42} rx={9} ry={10} />
      <ellipse cx={63} cy={42} rx={9} ry={10} />
      <path d="M50 52 L45 61 L55 61 Z" />
      <rect x={40} y={67} width={2.6} height={9} rx={1} />
      <rect x={48.7} y={67} width={2.6} height={9} rx={1} />
      <rect x={57.4} y={67} width={2.6} height={9} rx={1} />
    </g>
  </svg>
);

const SkullEnding: React.FC<{ e: { start: number; text: string; color: string; fade?: boolean } } & P> = ({ e, palette }) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const s = spring({ frame: frame - Math.round((e.start + 0.1) * fps), fps, config: { damping: 8, stiffness: 220 } });
  const size = 0.17 * width;
  const color = resolveColor(e.color, palette);
  const px = 0.068 * width;
  const shake = t - e.start < 0.25 ? Math.sin(frame * 3.1) * 0.012 * width * (1 - (t - e.start) / 0.25) : 0;
  const flicker = 0.92 + 0.08 * Math.sin((t - e.start) * 9);
  const shown = Math.floor(interpolate(t, [e.start + 0.25, e.start + 0.8], [0, e.text.length], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
  const vig = interpolate(t, [e.start, e.start + 0.3], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const fade = interpolate(frame, [durationInFrames - Math.round(0.5 * fps), durationInFrames - 1], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.quad) });
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ opacity: vig, background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.75) 100%)" }} />
      <div style={{ position: "absolute", left: width / 2 - size / 2 + shake, top: 0.47 * height - size / 2, transform: `scale(${s})`, opacity: flicker, filter: "drop-shadow(0 0 18px rgba(255,255,255,0.8)) drop-shadow(0 0 40px rgba(255,255,255,0.35))" }}>
        <SkullIcon size={size} />
      </div>
      {e.text ? (
        <div style={{ position: "absolute", top: 0.62 * height, left: 0, right: 0, textAlign: "center", transform: "translateY(-50%)", fontFamily: FONT, fontWeight: 900, fontStyle: "italic", fontSize: Math.min(px, (0.9 * width) / (e.text.length * 0.72)), letterSpacing: "0.03em", color, textShadow: textGlow(color, px, true), whiteSpace: "nowrap" }}>
          {e.text.slice(0, shown)}
        </div>
      ) : null}
      {e.fade === false ? null : <AbsoluteFill style={{ backgroundColor: "#000", opacity: fade }} />}
    </AbsoluteFill>
  );
};

export const EndingView: React.FC<{ e: { start: number; text: string; src?: string | null; color: string; style?: string; stamp?: string; y?: number; fade?: boolean } } & P> = ({ e, palette }) => {
  if (e.style === "case") return <CaseEnding e={e} palette={palette} />;
  if (e.style === "skull") return <SkullEnding e={e} palette={palette} />;
  if (e.style === "photo") return (<><PhotoFrame start={e.start} /><EmojiEnding e={e} palette={palette} /></>);
  return <EmojiEnding e={e} palette={palette} />;
};

// puting polaroid na frame na pumapasok kasabay ng camera flash
const PhotoFrame: React.FC<{ start: number }> = ({ start }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const t = frame / fps;
  if (t < start) return null;
  const k = interpolate(t, [start, start + 0.25], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const b = 0.045 * width;
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: k }}>
      <AbsoluteFill style={{ borderStyle: "solid", borderColor: "#fff", borderWidth: `${b}px ${b}px ${b * 3.2}px ${b}px`,
        boxShadow: `inset 0 0 ${b}px rgba(0,0,0,0.45)` }} />
    </AbsoluteFill>
  );
};

const EmojiEnding: React.FC<{ e: { start: number; text: string; src?: string | null; color: string; y?: number; fade?: boolean } } & P> = ({ e, palette }) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  if (t < e.start) return null;
  const s = spring({ frame: frame - Math.round((e.start + 0.15) * fps), fps, config: { damping: 9, stiffness: 200 } });
  const color = resolveColor(e.color, palette);
  const px = 0.075 * width;
  const size = 0.18 * width;
  const bob = 1 + 0.03 * Math.sin((t - e.start) * 5);
  const fade = interpolate(frame, [durationInFrames - Math.round(0.5 * fps), durationInFrames - 1], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.in(Easing.quad),
  });
  // letter-by-letter na paglabas ng punchline
  const shown = Math.floor(interpolate(t, [e.start + 0.2, e.start + 0.7], [0, e.text.length], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
  return (
    <AbsoluteFill>
      {e.src ? (
        <Img
          src={staticFile(e.src)}
          style={{ position: "absolute", width: size, height: size, left: width / 2 - size / 2, top: (e.y ?? 0.53) * height - size / 2, transform: `scale(${s * bob})`, filter: "drop-shadow(0 0 22px rgba(255,255,255,0.45)) drop-shadow(0 8px 14px rgba(0,0,0,0.6))" }}
        />
      ) : null}
      {e.text ? (
        <div style={{ position: "absolute", top: ((e.y ?? 0.53) + 0.08) * height, left: 0, right: 0, textAlign: "center", transform: "translateY(-50%)", fontFamily: FONT, fontWeight: 900, fontStyle: "italic", fontSize: Math.min(px, (0.9 * width) / (e.text.length * 0.78)), letterSpacing: "0.03em", color, textShadow: textGlow(color, px, true), whiteSpace: "nowrap" }}>
          {e.text.slice(0, shown)}
        </div>
      ) : null}
      {e.fade === false ? null : <AbsoluteFill style={{ backgroundColor: "#000", opacity: fade }} />}
    </AbsoluteFill>
  );
};
