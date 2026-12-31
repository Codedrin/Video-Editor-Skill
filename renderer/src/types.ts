// Ang hugis ng edit.json (ginagawa ng python/editor/plan.py)

export type ColorName = "white" | "green" | "red" | "yellow" | "magenta" | "cyan" | string;

export type Word = {
  text: string;
  start: number;
  end: number;
  color: ColorName;
  emoji?: string; // hal. "❌" sa dulo ng salita
  src?: string | null;
};

export type Caption = {
  start: number;
  end: number;
  y: number; // 0..1 ng taas (center ng unang linya)
  style: "normal" | "action" | "quote" | "typewriter" | "narrator"; // narrator = AI narrator sa itim na pill; quote = dilaw na “sinabi” ng tao // typewriter = case-file na tina-type (monospace, itim na label)
  sentiment?: string;
  lines: Word[][];
  size?: number; // multiplier ng font size (default 1)
  typing?: boolean; // letra-letrang paglabas (default: true kapag style = "action")
  typeDuration?: number; // segundo
  emoji?: string; // emoji na nakadikit sa caption (gitna, sa ibabaw ng unang linya) — gaya ng Deagzz
  emojiSrc?: string | null;
  emojiAt?: number; // oras ng paglabas ng emoji (default: simula ng caption)
  emojiSize?: number; // fraction ng lapad (default 0.13)
};

export type EmojiItem = {
  emoji: string;
  src?: string | null;
  start: number;
  end: number;
  x: number;
  y: number;
  size: number; // fraction ng LAPAD
};

export type FlashType = "white" | "red" | "green" | "yellow" | "orange" | "magenta" | "bw" | "blur" | "glitch";

export type Flash = { time: number; type: FlashType; duration: number; zoom?: boolean };

export type Arrow = { start: number; end: number; x: number; y: number; angle: number; size?: number; color?: ColorName };

export type Keyframe = { t: number; x: number; y: number };
export type Circle = { start: number; end: number; keyframes: Keyframe[]; size?: number; color?: ColorName };

export type Ellipse = { start: number; end: number; x: number; y: number; w: number; h: number; color?: ColorName };

export type NameTag = {
  start: number;
  end: number;
  text: string;
  x: number;
  y: number;
  color?: ColorName;
  hearts?: number;
  heartLoss?: number[]; // mga oras kung kailan nababawasan ang puso
  keyframes?: Keyframe[]; // kapag meron: sinusundan ang tao (tracking), papalitan ang x/y
};

export type TitleCard = { start: number; end: number; line1: string; line2?: string; logo?: string };

export type Zoom = { start: number; end: number; scale: number; x?: number; y?: number };

export type Ending = {
  start: number;
  text: string;
  emoji: string;
  src?: string | null;
  color: ColorName;
  style?: "emoji" | "skull" | "photo" | "case"; // case = freeze + tatak (hal. GUILTY) + tina-type na text // skull = ☠️ icon + madilim/B&W na video (Deagzz batch 2); photo = malinaw na freeze na may puting polaroid frame
  freeze?: boolean; // i-freeze ang video sa simula ng ending
  y?: number; // emoji style: taas ng emoji (default 0.53); ang text ay 0.08 sa ilalim nito
  stamp?: string; // case style: salita sa tatak (default "GUILTY")
  fade?: boolean; // false = walang fade to black sa dulo (para mag-loop ang Short)
};

// Color grade sa isang bahagi ng video. noir = B&W, mataas ang contrast, vignette at film grain
export type Grade = { start: number; end: number; type: "noir" };

// Pulang rubber stamp na bumabagsak sa screen (hal. "CASE #001", "SUSPECT", "EVIDENCE")
export type Stamp = { start: number; end: number; text: string; x: number; y: number; rotate?: number; color?: ColorName; size?: number };

// "Retention by action" na progress bar sa itaas (hal. ESCAPE 0-100%, CASE SOLVED 0-100%)
// keyframes: [oras, porsyento]; linear ang pagitan. Pumipintig kapag tumataas.
export type Progress = { start: number; end: number; label: string; keyframes: [number, number][]; color?: ColorName; y?: number };

// Buong-frame na kulay (hal. pula sa *FAILED*, berde sa *PERFECT*)
export type Tint = { start: number; end: number; color: ColorName; strength?: number };

// 3D stickman na tagapagsalaysay (commentary style)
export type StickGesture = { time: number; duration?: number; type: "point" | "pointLeft" | "shrug" | "shock" | "wave" | "facepalm" | "laugh" | "think" };
export type StickNarrator = {
  start: number; end: number; exitAt?: number;
  x: number; y: number; size: number; // gitna-x at paa-y (0-1), taas bilang bahagi ng frame
  env?: number[]; envFps?: number; envStart?: number; // lakas ng boses bawat frame (0-1)
  gestures?: StickGesture[]; facing?: number; brow?: number; color?: string;
  char?: "stick" | "dai" | "kai"; art?: string; // "kai" = 2D anime na mascot (AnimeNarrator.tsx), art = PNG sa public/ // "dai" = anime-style na mascot ng channel (Mascot.tsx)
};

export type EditPlan = {
  name: string;
  video: string;
  width: number;
  height: number;
  fps: number;
  duration: number;
  watermark: string;
  watermarkY?: number; // 0-1, default 0.76 (ilipat kapag may captions sa ilalim ng blur-fit na frame)
  colors: Record<string, string>;
  captions: Caption[];
  emojis: EmojiItem[];
  flashes: Flash[];
  arrows: Arrow[];
  circles: Circle[];
  ellipses: Ellipse[];
  nameTags: NameTag[];
  titleCards: TitleCard[];
  zooms: Zoom[];
  ending: Ending | null;
  tints?: Tint[];
  grades?: Grade[];
  stamps?: Stamp[];
  stickman?: StickNarrator[];
  progress?: Progress[];
};
