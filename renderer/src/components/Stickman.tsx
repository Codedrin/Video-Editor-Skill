// 3D na stickman na tagapagsalaysay (commentary style). Orihinal na disenyo: puting makinis na katawan, itim na outline,
// bilog na ulo na may mata at bibig. Ang bibig at ulo ay sumusunod sa lakas ng boses (env, isang value bawat frame).
import React, { useMemo } from "react";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";
import { Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import type { StickNarrator, StickGesture } from "../types";
import { DaiFigure } from "./Mascot";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const OUT = new THREE.MeshBasicMaterial({ color: "#000000", side: THREE.BackSide });

// makinis na "noise" na walang random (para pareho ang bawat render)
const wob = (t: number, a: number) => Math.sin(t * 1.7 + a) * 0.6 + Math.sin(t * 3.1 + a * 2.3) * 0.3 + Math.sin(t * 5.3 + a * 0.7) * 0.1;

type Pose = {
  bodyY: number; bodyTurn: number; lean: number; head: [number, number, number];
  lArm: [number, number]; lFore: number; rArm: [number, number]; rFore: number; shoulder: number; lLeg: number; rLeg: number; bounce: number;
};

const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const mixPose = (a: Pose, b: Partial<Pose>, k: number): Pose => {
  const o: any = { ...a };
  for (const key of Object.keys(b) as (keyof Pose)[]) {
    const va = a[key] as any, vb = b[key] as any;
    o[key] = Array.isArray(va) ? va.map((x: number, i: number) => lerp(x, vb[i], k)) : lerp(va, vb, k);
  }
  return o;
};

// mga gesture. Ang "lArm/rArm" = [z (palabas/patagilid), x (paharap)] na pag-ikot ng braso sa balikat.
// Ang kaliwang braso ng stickman ay nasa kanan ng screen (+x).
const GESTURE: Record<StickGesture["type"], (t: number) => Partial<Pose>> = {
  point: (t) => ({ lArm: [1.45 + Math.sin(t * 9) * 0.04, 0.25], lFore: 0.05, bodyTurn: 0.35, head: [0.05, 0.45, 0] }),
  pointLeft: (t) => ({ rArm: [-1.45 - Math.sin(t * 9) * 0.04, 0.25], rFore: -0.05, bodyTurn: -0.35, head: [0.05, -0.45, 0] }),
  shrug: () => ({ lArm: [0.55, 0.35], lFore: 1.9, rArm: [-0.55, 0.35], rFore: -1.9, shoulder: 0.09, head: [0, 0, 0.22] }),
  shock: (t) => ({ lArm: [2.55, 0.1], lFore: 0.35, rArm: [-2.55, 0.1], rFore: -0.35, lean: -0.1, head: [-0.15, 0, 0], bounce: Math.abs(Math.sin(t * 9)) * 0.08 }),
  wave: (t) => ({ lArm: [2.5, 0], lFore: 0.5 + Math.sin(t * 14) * 0.45, head: [0, 0.2, 0.1] }),
  facepalm: () => ({ rArm: [-0.4, 1.2], rFore: -2.5, head: [0.35, -0.15, 0], lean: 0.12 }),
  laugh: (t) => ({ lArm: [0.35, 0.6], lFore: 1.6, rArm: [-0.35, 0.6], rFore: -1.6, lean: 0.18 + Math.sin(t * 18) * 0.05, head: [0.2 + Math.sin(t * 18) * 0.08, 0, 0] }),
  think: () => ({ rArm: [-0.3, 1.0], rFore: -2.3, lArm: [0.35, 0.8], lFore: 1.5, head: [-0.1, 0.25, 0.15] }),
};

// ekspresyon ng mukha sa bawat gesture (kilay pataas/pababa, nakabukang bibig)
const FACE: Partial<Record<StickGesture["type"], { brow?: number; mouth?: number }>> = {
  shock: { brow: 0.07, mouth: 0.85 }, laugh: { brow: 0.03, mouth: 0.6 }, think: { brow: 0.035 }, facepalm: { brow: -0.03 }, shrug: { brow: 0.045 },
};

const Part: React.FC<{ geo: THREE.BufferGeometry; mat: THREE.Material; pos?: [number, number, number]; out?: number; scale?: [number, number, number] }> = ({ geo, mat, pos = [0, 0, 0], out = 1.12, scale }) => (
  <group position={pos} scale={scale}>
    <mesh geometry={geo} material={mat} />
    <mesh geometry={geo} material={OUT} scale={[out, out, out]} />
  </group>
);

const Figure: React.FC<{ s: StickNarrator; t: number; talk: number; blink: number; brow: number; pose: Pose; mat: THREE.Material; geos: Record<string, THREE.BufferGeometry> }> = ({ s, t, talk, blink, brow, pose, mat, geos }) => {
  const dark = useMemo(() => new THREE.MeshStandardMaterial({ color: "#111111", roughness: 0.4 }), []);
  const mouthMat = useMemo(() => new THREE.MeshBasicMaterial({ color: "#2a0a0a" }), []);
  const accent = useMemo(() => new THREE.MeshStandardMaterial({ color: s.color ?? "#FFD400", roughness: 0.35, metalness: 0.05 }), [s.color]);
  const L = 0.58; // haba ng braso (itaas o ibaba)
  const arm = (side: 1 | -1, a: [number, number], fore: number) => (
    <group position={[side * 0.2, 0.55 + pose.shoulder, 0]} rotation={[-a[1], 0, a[0]]}>
      <Part geo={geos.limb} mat={mat} pos={[0, -L / 2, 0]} />
      <group position={[0, -L, 0]} rotation={[0, 0, fore]}>
        <Part geo={geos.joint} mat={mat} />
        <Part geo={geos.limb} mat={mat} pos={[0, -L / 2, 0]} />
        <Part geo={geos.hand} mat={mat} pos={[0, -L - 0.02, 0]} />
      </group>
    </group>
  );
  const leg = (side: 1 | -1, r: number) => (
    <group position={[side * 0.13, -0.38, 0]} rotation={[r, 0, side * 0.06]}>
      <Part geo={geos.leg} mat={mat} pos={[0, -0.42, 0]} />
      <Part geo={geos.foot} mat={dark} pos={[0, -0.86, 0.07]} out={1.08} />
    </group>
  );
  const mouthOpen = 0.12 + talk * 0.95;
  return (
    <group position={[0, pose.bodyY + pose.bounce, 0]} rotation={[pose.lean, pose.bodyTurn, Math.sin(t * 1.3) * 0.02]}>
      {/* katawan (spine) at sinturon na may kulay */}
      <Part geo={geos.spine} mat={mat} pos={[0, 0.12, 0]} />
      <Part geo={geos.belt} mat={accent} pos={[0, -0.33, 0]} out={1.06} />
      {/* ulo */}
      <group position={[0, 1.0 + pose.shoulder * 0.5, 0]} rotation={pose.head}>
        <Part geo={geos.head} mat={mat} out={1.06} />
        {/* mata */}
        {[-1, 1].map((k) => (
          <mesh key={k} geometry={geos.eye} material={dark} position={[k * 0.14, 0.06, 0.355]} scale={[1, Math.max(0.08, 1 - blink), 0.6]} />
        ))}
        {/* kilay: tumataas kapag gulat */}
        {[-1, 1].map((k) => (
          <mesh key={`b${k}`} geometry={geos.brow} material={dark} position={[k * 0.14, 0.2 + brow + talk * 0.02, 0.35]} rotation={[0, 0, -k * 0.12]} />
        ))}
        {/* bibig */}
        <mesh geometry={geos.mouth} material={mouthMat} position={[0, -0.14, 0.36]} scale={[1 + talk * 0.15, mouthOpen, 0.4]} />
        {/* cap na may kulay (accent) */}
        <group position={[0, 0.24, 0]} rotation={[-0.12, 0, 0]}>
          <Part geo={geos.cap} mat={accent} out={1.05} />
          <Part geo={geos.brim} mat={accent} pos={[0, 0.02, 0.28]} out={1.06} />
        </group>
      </group>
      {arm(1, pose.lArm, pose.lFore)}
      {arm(-1, pose.rArm, pose.rFore)}
      {leg(1, pose.lLeg)}
      {leg(-1, pose.rLeg)}
    </group>
  );
};

export const StickmanView: React.FC<{ s: StickNarrator }> = ({ s }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  const geos = useMemo(() => ({
    head: new THREE.SphereGeometry(0.4, 48, 32),
    eye: new THREE.SphereGeometry(0.06, 20, 14),
    brow: new THREE.BoxGeometry(0.13, 0.03, 0.02),
    mouth: new THREE.SphereGeometry(0.09, 24, 16),
    cap: new THREE.SphereGeometry(0.39, 40, 20, 0, Math.PI * 2, 0, Math.PI / 2),
    brim: new THREE.CylinderGeometry(0.2, 0.2, 0.03, 32, 1, false, 0, Math.PI).rotateY(-Math.PI / 2).scale(1.3, 1, 1.2),
    spine: new THREE.CapsuleGeometry(0.115, 0.74, 8, 20),
    belt: new THREE.CylinderGeometry(0.15, 0.15, 0.09, 28),
    limb: new THREE.CapsuleGeometry(0.085, 0.5, 8, 16),
    joint: new THREE.SphereGeometry(0.09, 16, 12),
    hand: new THREE.SphereGeometry(0.12, 20, 14),
    leg: new THREE.CapsuleGeometry(0.095, 0.72, 8, 16),
    foot: new THREE.SphereGeometry(0.13, 20, 12).scale(1, 0.55, 1.6),
  }), []);
  const mat = useMemo(() => new THREE.MeshStandardMaterial({ color: "#f4f4f4", roughness: 0.32, metalness: 0.02 }), []);

  if (t < s.start - 0.01 || t > s.end) return null;
  const k = Math.round((t - (s.envStart ?? 0)) * (s.envFps ?? fps));
  const env = s.env ?? [];
  let talk = Math.min(1, Math.max(0, (env[k] ?? 0) * 1.0));
  const talkSlow = Math.min(1, Math.max(0, ((env[k - 3] ?? 0) + (env[k - 6] ?? 0) + (env[k] ?? 0)) / 3));
  let brow = s.brow ?? 0;
  // kurap bawat ~3.2 s
  const ph = (t + 0.7) % 3.2;
  const blink = ph < 0.12 ? Math.sin((ph / 0.12) * Math.PI) : 0;

  // basic na pose: humihinga, umuugoy; kumukumpas ang mga kamay habang nagsasalita
  let pose: Pose = {
    bodyY: Math.sin(t * 2.2) * 0.012, bodyTurn: (s.facing ?? 0) + wob(t * 0.5, 1) * 0.06, lean: 0.02 + talkSlow * 0.04,
    head: [wob(t, 2) * 0.05 + talk * 0.09, (s.facing ?? 0) * 0.6 + wob(t * 0.7, 3) * 0.12, wob(t * 0.6, 4) * 0.06],
    lArm: [0.22 + talkSlow * (0.45 + wob(t * 1.4, 5) * 0.3), 0.15 + talkSlow * 0.5], lFore: 0.15 + talkSlow * (0.9 + wob(t * 1.8, 6) * 0.5),
    rArm: [-0.22 - talkSlow * (0.4 + wob(t * 1.3, 7) * 0.3), 0.15 + talkSlow * 0.45], rFore: -0.15 - talkSlow * (0.8 + wob(t * 1.6, 8) * 0.5),
    shoulder: 0, lLeg: 0, rLeg: 0, bounce: 0,
  };
  for (const g of s.gestures ?? []) {
    const d = g.duration ?? 1.2;
    const w = interpolate(t, [g.time - 0.18, g.time + 0.05, g.time + d - 0.2, g.time + d], [0, 1, 1, 0], { ...clamp, easing: Easing.inOut(Easing.cubic) });
    if (w > 0) {
      pose = mixPose(pose, GESTURE[g.type](t), w);
      const f = FACE[g.type];
      if (f) { brow = lerp(brow, f.brow ?? brow, w); talk = Math.max(talk, (f.mouth ?? 0) * w); }
    }
  }

  // pasok: tumatalon pataas mula sa ibaba
  const enter = spring({ frame: frame - Math.round(s.start * fps), fps, config: { damping: 12, stiffness: 140, mass: 0.7 } });
  const exit = s.exitAt ? interpolate(t, [s.exitAt, s.exitAt + 0.3], [0, 1], clamp) : 0;
  const boxH = s.size * height, boxW = boxH * 0.72;
  const left = s.x * width - boxW / 2, top = s.y * height - boxH;
  return (
    <div style={{ position: "absolute", left, top: top + (1 - enter) * boxH * 0.6 + exit * boxH, width: boxW, height: boxH, opacity: Math.min(1, enter * 1.5) * (1 - exit) }}>
      {/* anino sa ilalim */}
      <div style={{ position: "absolute", left: "22%", right: "22%", bottom: "1.5%", height: "4%", borderRadius: "50%", background: "radial-gradient(ellipse, rgba(0,0,0,0.55), rgba(0,0,0,0))" }} />
      <ThreeCanvas width={Math.round(boxW)} height={Math.round(boxH)} camera={{ fov: 28, position: [0, s.char === "dai" ? 0.72 : 0.55, s.char === "dai" ? 9.0 : 8.4] }} gl={{ antialias: true, alpha: true }}>
        <ambientLight intensity={0.75} />
        <directionalLight position={[2.5, 4, 5]} intensity={2.0} />
        <directionalLight position={[-3, 1, -2]} intensity={1.2} color="#9fd8ff" />
        {s.char === "dai" ? <DaiFigure t={t} talk={talk} blink={blink} brow={brow} pose={pose} /> : <Figure s={s} t={t} talk={talk} blink={blink} brow={brow} pose={pose} mat={mat} geos={geos} />}
      </ThreeCanvas>
    </div>
  );
};
