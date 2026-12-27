import { continueRender, delayRender, staticFile } from "remotion";

export const FONT = "DIMontserrat";
export const TYPE_FONT = "DITypewriter"; // FreeMono Bold (GNU FreeFont): para sa typewriter captions at case-file stamps

let loaded = false;
export const loadFonts = () => {
  if (loaded || typeof document === "undefined") return;
  loaded = true;
  const handle = delayRender("fonts");
  const faces = [
    new FontFace(FONT, `url(${staticFile("fonts/Montserrat.ttf")})`, { weight: "100 900", style: "normal" }),
    new FontFace(FONT, `url(${staticFile("fonts/Montserrat-Italic.ttf")})`, { weight: "100 900", style: "italic" }),
    new FontFace(TYPE_FONT, `url(${staticFile("fonts/FreeMonoBold.ttf")})`, { weight: "100 900", style: "normal" }),
  ];
  Promise.all(faces.map((f) => f.load()))
    .then((fs) => fs.forEach((f) => document.fonts.add(f)))
    .finally(() => continueRender(handle));
};

const DEFAULT_COLORS: Record<string, string> = {
  white: "#FFFFFF",
  green: "#39FF14",
  red: "#FF2020",
  yellow: "#FFE600",
  magenta: "#FF2BD6",
  cyan: "#00E5FF",
  orange: "#FF8A00",
};

export const resolveColor = (c: string | undefined, palette: Record<string, string>) => {
  if (!c) return "#FFFFFF";
  if (c.startsWith("#")) return c;
  const key = c === "normal" ? "white" : c === "positive" ? "green" : c === "negative" ? "red" : c === "emphasis" ? "yellow" : c === "emotional" ? "magenta" : c === "cool" ? "cyan" : c;
  return palette[key] ?? DEFAULT_COLORS[key] ?? "#FFFFFF";
};

// Itim na outline + glow na kapareho ng kulay + drop shadow (gaya ng Deagzz)
export const textGlow = (color: string, px: number, strong = false) => {
  const o = Math.max(2, Math.round(px * 0.055));
  const outline = [
    [o, 0], [-o, 0], [0, o], [0, -o], [o, o], [-o, -o], [o, -o], [-o, o],
  ]
    .map(([x, y]) => `${x}px ${y}px 0 #000`)
    .join(", ");
  const isWhite = color.toUpperCase() === "#FFFFFF";
  const glowA = isWhite ? "rgba(255,255,255,0.35)" : color + (strong ? "F2" : "CC");
  const glowB = isWhite ? "rgba(255,255,255,0.15)" : color + (strong ? "99" : "66");
  return `${outline}, 0 0 ${px * 0.18}px ${glowA}, 0 0 ${px * 0.45}px ${glowB}, 0 ${px * 0.07}px ${px * 0.14}px rgba(0,0,0,0.85)`;
};
