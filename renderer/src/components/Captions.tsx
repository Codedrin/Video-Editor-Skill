import React from "react";
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { FONT, resolveColor, textGlow } from "../style";
import type { Caption, Word } from "../types";

const BASE_SIZE = 0.088; // fraction ng LAPAD (~95px sa 1080): 3-4 salita ≈ 85% ng lapad, gaya ng reference
const LINE_GAP = 1.12; // agwat ng linya, sa multiple ng font size
const MAX_WIDTH = 0.88;
const CHAR_W = 0.68; // sinukat: lapad ng isang letra (em) ng Montserrat Black uppercase + spacing

const WordView: React.FC<{ w: Word; px: number; italic: boolean; palette: Record<string, string> }> = ({ w, px, italic, palette }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const startF = Math.round(w.start * fps);
  if (frame < startF) return null; // hindi pa nasasabi: hindi pa kita (lumalaki ang linya mula sa gitna)
  const pop = spring({ frame: frame - startF, fps, config: { damping: 11, stiffness: 260, mass: 0.6 } });
  const scale = interpolate(pop, [0, 1], [1.28, 1]);
  const color = resolveColor(w.color, palette);
  return (
    <span
      style={{
        display: "inline-flex",
        alignItems: "center",
        transform: `scale(${scale})`,
        margin: `0 ${px * 0.14}px`,
        color,
        textShadow: textGlow(color, px, italic),
        fontStyle: italic ? "italic" : "normal",
      }}
    >
      {w.text}
      {w.src ? (
        <Img src={staticFile(w.src)} style={{ height: px * 1.05, marginLeft: px * 0.2, filter: "drop-shadow(0 0 8px rgba(0,0,0,0.6))" }} />
      ) : null}
    </span>
  );
};

const CaptionView: React.FC<{ c: Caption; palette: Record<string, string> }> = ({ c, palette }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  if (t < c.start || t >= c.end) return null;

  const italic = c.style === "action";
  const longest = Math.max(...c.lines.map((l) => l.reduce((n, w) => n + w.text.length + 1, 0) + (l.some((w) => w.src) ? 2 : 0)));
  const fit = (MAX_WIDTH * width) / (longest * CHAR_W);
  const px = Math.min(BASE_SIZE * width * (c.size ?? 1), fit);

  // mabilis na fade-out sa huling 3 frames
  const out = interpolate(t, [c.end - 3 / fps, c.end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  return (
    <AbsoluteFill style={{ opacity: out }}>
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
            <WordView key={j} w={w} px={px} italic={italic} palette={palette} />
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
