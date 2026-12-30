import React from "react";
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { FONT, TYPE_FONT, resolveColor, textGlow } from "../style";
import type { Caption, Word } from "../types";

const BASE_SIZE = 0.088; // fraction ng LAPAD (~95px sa 1080): 3-4 salita ≈ 85% ng lapad, gaya ng reference
const LINE_GAP = 1.12; // agwat ng linya, sa multiple ng font size
const MAX_WIDTH = 0.88;
const CHAR_W = 0.68; // sinukat: lapad ng isang letra (em) ng Montserrat Black uppercase + spacing

const WordView: React.FC<{ w: Word; px: number; italic: boolean; palette: Record<string, string>; chars?: number }> = ({ w, px, italic, palette, chars }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const startF = Math.round(w.start * fps);
  if (chars !== undefined) {
    if (chars <= 0) return null;
  } else if (frame < startF) return null; // hindi pa nasasabi: hindi pa kita (lumalaki ang linya mula sa gitna)
  const pop = spring({ frame: frame - startF, fps, config: { damping: 11, stiffness: 260, mass: 0.6 } });
  const scale = chars !== undefined ? 1 : interpolate(pop, [0, 1], [1.18, 1]);
  const color = resolveColor(w.color, palette);
  return (
    <span
      style={{
        display: "inline-flex",
        alignItems: "center",
        transform: `scale(${scale})`,
        margin: `0 ${px * 0.2}px`,
        transformOrigin: "50% 60%",
        color,
        textShadow: textGlow(color, px, italic),
        fontStyle: italic ? "italic" : "normal",
      }}
    >
      {chars !== undefined ? w.text.slice(0, chars) : w.text}
      {w.src && (chars === undefined || chars >= w.text.length) ? (
        <Img src={staticFile(w.src)} style={{ height: px * 1.05, marginLeft: px * 0.2, filter: "drop-shadow(0 0 8px rgba(0,0,0,0.6))" }} />
      ) : null}
    </span>
  );
};

// Typewriter (case file): monospace na tina-type letra-letra sa itim na label, may kumikislap na cursor
const TypewriterView: React.FC<{ c: Caption; palette: Record<string, string> }> = ({ c, palette }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  if (t < c.start || t >= c.end) return null;
  const lines = c.lines.map((l) => l.map((w) => w.text).join(" "));
  const total = lines.reduce((n, l) => n + l.length, 0);
  const typeDur = c.typeDuration ?? Math.min(1.2, 0.045 * total);
  let budget = Math.floor(interpolate(t, [c.start, c.start + typeDur], [0, total], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
  const longest = Math.max(...lines.map((l) => l.length));
  const px = Math.min(0.05 * width * (c.size ?? 1), (0.86 * width) / (longest * 0.6));
  const typing = budget < total;
  const cursorOn = typing || Math.floor(t * 2.5) % 2 === 0;
  const out = interpolate(t, [c.end - 3 / fps, c.end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  let cursorPlaced = false;
  return (
    <AbsoluteFill style={{ opacity: out }}>
      {lines.map((l, i) => {
        const n = Math.min(budget, l.length);
        budget -= n;
        if (n <= 0 && i > 0) return null;
        const showCursor = !cursorPlaced && (n < l.length || i === lines.length - 1);
        if (showCursor) cursorPlaced = true;
        const color = resolveColor(c.lines[i][0]?.color ?? "white", palette);
        return (
          <div key={i} style={{ position: "absolute", left: 0, right: 0, top: c.y * height + i * px * 1.45, display: "flex", justifyContent: "center", transform: "translateY(-50%)" }}>
            <div style={{ fontFamily: TYPE_FONT, fontWeight: 700, fontSize: px, lineHeight: 1.2, color, background: "rgba(8,8,8,0.82)", padding: `${px * 0.12}px ${px * 0.35}px`, whiteSpace: "pre", textTransform: "uppercase", letterSpacing: "0.02em", boxShadow: "0 4px 14px rgba(0,0,0,0.5)" }}>
              {l.slice(0, n)}
              <span style={{ opacity: showCursor && cursorOn ? 1 : 0 }}>▌</span>
            </div>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// Documentary/storytime: maliit na puting text sa itim na pill (lower third) para sa AI narrator.
// Buong parirala ang lumalabas; may kulay ang mga keyword (w.color).
const NarratorView: React.FC<{ c: Caption; palette: Record<string, string> }> = ({ c, palette }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  const longest = Math.max(...c.lines.map((l) => l.reduce((n, w) => n + w.text.length + 1, 0)));
  const px = Math.min(0.05 * width * (c.size ?? 1), (0.84 * width) / (longest * 0.56));
  const s = spring({ frame: frame - Math.round(c.start * fps), fps, config: { damping: 14, stiffness: 260, mass: 0.6 } });
  const out = interpolate(t, [c.end - 3 / fps, c.end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <div style={{ position: "absolute", left: 0, right: 0, top: c.y * height, display: "flex", justifyContent: "center", transform: `translateY(-50%) scale(${interpolate(s, [0, 1], [0.92, 1])})` }}>
        <div style={{ background: "rgba(6,6,6,0.8)", borderRadius: px * 0.55, padding: `${px * 0.28}px ${px * 0.62}px`, boxShadow: "0 6px 18px rgba(0,0,0,0.45)", textAlign: "center" }}>
          {c.lines.map((l, i) => (
            <div key={i} style={{ fontFamily: FONT, fontWeight: 800, fontSize: px, lineHeight: 1.25, whiteSpace: "nowrap", letterSpacing: "0.01em" }}>
              {l.map((w, j) => {
                const col = resolveColor(w.color, palette);
                const on = t >= w.start;
                return (
                  <span key={j} style={{ color: col, opacity: on ? 1 : 0.55, marginRight: j < l.length - 1 ? px * 0.26 : 0 }}>{w.text}</span>
                );
              })}
            </div>
          ))}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Documentary/storytime: totoong sinabi ng tao, dilaw na may “quotation marks”, salita-salitang lumalabas.
const QuoteView: React.FC<{ c: Caption; palette: Record<string, string> }> = ({ c, palette }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  const longest = Math.max(...c.lines.map((l) => l.reduce((n, w) => n + w.text.length + 1, 0) + 2));
  const px = Math.min(0.06 * width * (c.size ?? 1), (0.88 * width) / (longest * 0.6));
  const out = interpolate(t, [c.end - 3 / fps, c.end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const nl = c.lines.length;
  return (
    <AbsoluteFill style={{ opacity: out }}>
      {c.lines.map((l, i) => (
        <div key={i} style={{ position: "absolute", left: 0, right: 0, top: c.y * height + i * px * 1.2, transform: "translateY(-50%)", display: "flex", justifyContent: "center", fontFamily: FONT, fontWeight: 900, fontSize: px, lineHeight: 1, whiteSpace: "nowrap" }}>
          {l.map((w, j) => {
            const f0 = Math.round(w.start * fps);
            if (frame < f0) return null;
            const pop = spring({ frame: frame - f0, fps, config: { damping: 11, stiffness: 260, mass: 0.6 } });
            const col = resolveColor(w.color, palette);
            const txt = `${i === 0 && j === 0 ? "\u201C" : ""}${w.text}${i === nl - 1 && j === l.length - 1 ? "\u201D" : ""}`;
            return (
              <span key={j} style={{ display: "inline-block", margin: `0 ${px * 0.21}px`, color: col, transform: `scale(${interpolate(pop, [0, 1], [1.15, 1])})`, WebkitTextStroke: `${px * 0.09}px #000`, paintOrder: "stroke fill", textShadow: `0 ${px * 0.06}px ${px * 0.18}px rgba(0,0,0,0.7)` }}>
                {txt}
              </span>
            );
          })}
        </div>
      ))}
    </AbsoluteFill>
  );
};

const CaptionView: React.FC<{ c: Caption; palette: Record<string, string> }> = ({ c, palette }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  if (t < c.start || t >= c.end) return null;
  if (c.style === "typewriter") return <TypewriterView c={c} palette={palette} />;
  if (c.style === "narrator") return <NarratorView c={c} palette={palette} />;
  if (c.style === "quote") return <QuoteView c={c} palette={palette} />;

  const italic = c.style === "action";
  const longest = Math.max(...c.lines.map((l) => l.reduce((n, w) => n + w.text.length + 1, 0) + (l.some((w) => w.src) ? 2 : 0)));
  const fit = (MAX_WIDTH * width) / (longest * CHAR_W);
  const px = Math.min(BASE_SIZE * width * (c.size ?? 1), fit);

  // typing effect: lumalabas ang caption letra-letra (default sa *action* captions)
  const typing = c.typing ?? c.style === "action";
  const total = c.lines.reduce((n, l) => n + l.reduce((m, w) => m + w.text.length, 0), 0);
  const typeDur = c.typeDuration ?? Math.min(0.6, 0.035 * total);
  let budget = typing ? Math.floor(interpolate(t, [c.start, c.start + typeDur], [0, total], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })) : 0;
  const charsFor = (w: Word) => {
    if (!typing) return undefined;
    const n = Math.min(budget, w.text.length);
    budget -= n;
    return n;
  };

  // mabilis na fade-out sa huling 3 frames
  const out = interpolate(t, [c.end - 3 / fps, c.end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  // emoji na nakadikit sa caption: nakagitna sa ibabaw ng unang linya, kasabay lumabas/mawala ng text
  let emojiEl: React.ReactNode = null;
  if (c.emojiSrc) {
    const at = c.emojiAt ?? c.start;
    const ef = Math.round(at * fps);
    if (frame >= ef) {
      const size = (c.emojiSize ?? 0.13) * width;
      const s = spring({ frame: frame - ef, fps, config: { damping: 9, stiffness: 240, mass: 0.6 } });
      const bob = 1 + 0.03 * Math.sin((t - at) * 6);
      const top = c.y * height - px * 0.5 - size * 0.12 - size;
      emojiEl = (
        <Img
          src={staticFile(c.emojiSrc)}
          style={{
            position: "absolute",
            width: size,
            height: size,
            left: width / 2 - size / 2,
            top,
            transform: `scale(${s * bob}) rotate(${interpolate(s, [0, 1], [-12, 0])}deg)`,
            transformOrigin: "50% 100%",
            filter: "drop-shadow(0 0 14px rgba(255,255,255,0.35)) drop-shadow(0 6px 10px rgba(0,0,0,0.6))",
          }}
        />
      );
    }
  }

  return (
    <AbsoluteFill style={{ opacity: out }}>
      {emojiEl}
      {c.lines.map((line, i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            top: c.y * height + i * LINE_GAP * px,
            transform: "translateY(-50%)",
            display: "flex",
            justifyContent: "center",
            fontFamily: FONT,
            fontWeight: 900,
            fontSize: px,
            letterSpacing: "0.04em",
            lineHeight: 1,
            whiteSpace: "nowrap",
            textTransform: "uppercase",
          }}
        >
          {line.map((w, j) => (
            <WordView key={j} w={w} px={px} italic={italic} palette={palette} chars={charsFor(w)} />
          ))}
        </div>
      ))}
    </AbsoluteFill>
  );
};

export const Captions: React.FC<{ captions: Caption[]; palette: Record<string, string> }> = ({ captions, palette }) => (
  <AbsoluteFill>
    {captions.map((c, i) => (
      <CaptionView key={i} c={c} palette={palette} />
    ))}
  </AbsoluteFill>
);
