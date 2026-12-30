// "DAI": orihinal na anime-style (chibi) na mascot/narrator ng dailyidols. Teal na spiky na buhok, malalaking mata,
// puting hoodie na may dilaw na trim, itim na headphones sa leeg. Gumagamit ng parehong pose rig ng Stickman.tsx.
import React, { useMemo } from "react";
import * as THREE from "three";

const OUT = new THREE.MeshBasicMaterial({ color: "#101010", side: THREE.BackSide });
const UP = new THREE.Vector3(0, 1, 0);

export type DaiPose = {
  bodyY: number; bodyTurn: number; lean: number; head: [number, number, number];
  lArm: [number, number]; lFore: number; rArm: [number, number]; rFore: number; shoulder: number; lLeg: number; rLeg: number; bounce: number;
};

const P: React.FC<{ g: THREE.BufferGeometry; m: THREE.Material; pos?: [number, number, number]; rot?: [number, number, number]; q?: THREE.Quaternion; sc?: [number, number, number]; out?: number }> =
  ({ g, m, pos = [0, 0, 0], rot, q, sc, out = 1.07 }) => (
    <group position={pos} rotation={rot} quaternion={q} scale={sc}>
      <mesh geometry={g} material={m} />
      {out > 0 ? <mesh geometry={g} material={OUT} scale={[out, out, out]} /> : null}
    </group>
  );

// mga tusok ng buhok: [direksyon mula sa gitna ng ulo, laki]
const SPIKES: [number, number, number, number][] = [
  [0, 1, -0.1, 1.15], [0.45, 0.85, -0.15, 1.0], [-0.45, 0.85, -0.15, 1.0], [0.8, 0.5, -0.2, 0.85], [-0.8, 0.5, -0.2, 0.85],
  [0.25, 0.75, -0.6, 1.0], [-0.25, 0.75, -0.6, 1.0], [0.6, 0.3, -0.75, 0.9], [-0.6, 0.3, -0.75, 0.9], [0, 0.35, -1, 0.95],
  [0.9, 0.05, -0.4, 0.7], [-0.9, 0.05, -0.4, 0.7], [0.2, 0.95, 0.3, 0.9], [-0.25, 0.9, 0.3, 0.85],
];
// bangs sa noo: [x, y, z, ikot-z]
const BANGS: [number, number, number, number][] = [[-0.26, 0.3, 0.36, -0.35], [-0.08, 0.34, 0.4, -0.08], [0.1, 0.34, 0.4, 0.12], [0.27, 0.3, 0.35, 0.4]];

export const DaiFigure: React.FC<{ t: number; talk: number; blink: number; brow: number; pose: DaiPose }> = ({ t, talk, blink, brow, pose }) => {
  const R = 0.5; // radius ng ulo
  const M = useMemo(() => ({
    skin: new THREE.MeshStandardMaterial({ color: "#ffd7b5", roughness: 0.55 }),
    hair: new THREE.MeshStandardMaterial({ color: "#19c2b8", roughness: 0.4, emissive: "#0a4f4b", emissiveIntensity: 0.25 }),
    hoodie: new THREE.MeshStandardMaterial({ color: "#f5f5f7", roughness: 0.6 }),
    yellow: new THREE.MeshStandardMaterial({ color: "#FFD400", roughness: 0.45 }),
    pants: new THREE.MeshStandardMaterial({ color: "#26262e", roughness: 0.6 }),
    shoe: new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 0.4 }),
    black: new THREE.MeshStandardMaterial({ color: "#121214", roughness: 0.35 }),
    white: new THREE.MeshBasicMaterial({ color: "#ffffff" }),
    iris: new THREE.MeshBasicMaterial({ color: "#0e8f8a" }),
    pupil: new THREE.MeshBasicMaterial({ color: "#06201f" }),
    mouth: new THREE.MeshBasicMaterial({ color: "#5a1414" }),
    blush: new THREE.MeshBasicMaterial({ color: "#ff8a9a", transparent: true, opacity: 0.45 }),
    browM: new THREE.MeshBasicMaterial({ color: "#0b5e59" }),
  }), []);
  const G = useMemo(() => ({
    head: new THREE.SphereGeometry(R, 48, 36),
    hairCap: new THREE.SphereGeometry(R * 1.06, 40, 24, 0, Math.PI * 2, 0, Math.PI * 0.55),
    spike: new THREE.ConeGeometry(0.17, 0.5, 14).translate(0, 0.25, 0),
    bang: new THREE.ConeGeometry(0.1, 0.32, 10).rotateX(Math.PI).translate(0, -0.12, 0),
    ear: new THREE.SphereGeometry(0.09, 16, 12),
    eye: new THREE.SphereGeometry(1, 24, 18),
    brow: new THREE.CapsuleGeometry(0.02, 0.11, 4, 8).rotateZ(Math.PI / 2),
    body: new THREE.CapsuleGeometry(0.25, 0.38, 10, 24),
    hood: new THREE.TorusGeometry(0.2, 0.08, 12, 28),
    zip: new THREE.BoxGeometry(0.035, 0.5, 0.02),
    phones: new THREE.TorusGeometry(0.21, 0.04, 10, 28, Math.PI * 1.25),
    cup: new THREE.CylinderGeometry(0.09, 0.09, 0.07, 20).rotateZ(Math.PI / 2),
    sleeve: new THREE.CapsuleGeometry(0.1, 0.3, 8, 16),
    cuff: new THREE.CylinderGeometry(0.105, 0.105, 0.06, 18),
    hand: new THREE.SphereGeometry(0.1, 18, 14),
    leg: new THREE.CapsuleGeometry(0.11, 0.4, 8, 16),
    shoe: new THREE.SphereGeometry(0.13, 18, 12).scale(1, 0.6, 1.55),
    sole: new THREE.CylinderGeometry(0.12, 0.13, 0.04, 18).scale(1, 1, 1.5),
    small: new THREE.SphereGeometry(1, 14, 10),
  }), []);
  const spikes = useMemo(() => SPIKES.map(([x, y, z, k]) => {
    const d = new THREE.Vector3(x, y, z).normalize();
    return { pos: d.clone().multiplyScalar(R * 0.82).toArray() as [number, number, number], q: new THREE.Quaternion().setFromUnitVectors(UP, d), k };
  }), []);

  const L = 0.46;
  const arm = (side: 1 | -1, a: [number, number], fore: number) => (
    <group position={[side * 0.3, 0.5 + pose.shoulder, 0]} rotation={[-a[1], 0, a[0]]}>
      <P g={G.sleeve} m={M.hoodie} pos={[0, -L / 2, 0]} />
      <group position={[0, -L, 0]} rotation={[0, 0, fore]}>
        <P g={G.sleeve} m={M.hoodie} pos={[0, -L / 2 + 0.03, 0]} />
        <P g={G.cuff} m={M.yellow} pos={[0, -L + 0.05, 0]} out={1.05} />
        <P g={G.hand} m={M.skin} pos={[0, -L - 0.06, 0]} />
      </group>
    </group>
  );
  const leg = (side: 1 | -1, r: number) => (
    <group position={[side * 0.13, -0.12, 0]} rotation={[r, 0, side * 0.04]}>
      <P g={G.leg} m={M.pants} pos={[0, -0.3, 0]} />
      <P g={G.shoe} m={M.shoe} pos={[0, -0.62, 0.06]} />
      <P g={G.sole} m={M.yellow} pos={[0, -0.69, 0.06]} out={0} />
    </group>
  );
  // mata: puti + teal na iris + itim na pupil + highlight; kumukurap (scale-y)
  const eye = (k: 1 | -1) => {
    const ey = Math.max(0.06, 1 - blink);
    return (
      <group key={k} position={[k * 0.17, 0.0, 0.452]} rotation={[0, k * 0.36, 0]} scale={[1, ey, 1]}>
        <mesh geometry={G.eye} material={M.white} scale={[0.105, 0.14, 0.04]} />
        <mesh geometry={G.eye} material={M.iris} position={[0, -0.01, 0.025]} scale={[0.075, 0.105, 0.03]} />
        <mesh geometry={G.eye} material={M.pupil} position={[0, -0.015, 0.045]} scale={[0.038, 0.055, 0.02]} />
        <mesh geometry={G.eye} material={M.white} position={[0.025, 0.035, 0.06]} scale={[0.022, 0.026, 0.01]} />
        <mesh geometry={G.eye} material={OUT} scale={[0.118, 0.152, 0.035]} position={[0, 0, -0.008]} />
      </group>
    );
  };
  const mo = 0.16 + talk * 0.95;
  return (
    <group position={[0, pose.bodyY + pose.bounce, 0]} rotation={[pose.lean, pose.bodyTurn, Math.sin(t * 1.3) * 0.02]}>
      {/* hoodie, hood sa likod, zipper, headphones sa leeg */}
      <P g={G.body} m={M.hoodie} pos={[0, 0.25, 0]} />
      <P g={G.zip} m={M.yellow} pos={[0, 0.22, 0.245]} out={0} />
      <P g={G.hood} m={M.hoodie} pos={[0, 0.6, -0.1]} rot={[Math.PI / 2 - 0.5, 0, 0]} />
      <group position={[0, 0.62, 0.02]} rotation={[Math.PI / 2 + 0.25, 0, Math.PI * 0.62]}>
        <P g={G.phones} m={M.black} />
      </group>
      {[-1, 1].map((k) => <P key={`c${k}`} g={G.cup} m={M.yellow} pos={[k * 0.2, 0.6, 0.12]} rot={[0, k * 0.5, 0]} />)}
      {/* ulo */}
      <group position={[0, 1.08 + pose.shoulder * 0.5, 0]} rotation={pose.head}>
        <P g={G.head} m={M.skin} out={1.04} />
        {[-1, 1].map((k) => <P key={`e${k}`} g={G.ear} m={M.skin} pos={[k * R * 0.98, -0.02, -0.02]} out={1.08} />)}
        <P g={G.hairCap} m={M.hair} pos={[0, 0.02, -0.03]} rot={[-0.3, 0, 0]} out={1.04} />
        {spikes.map((s, i) => <P key={i} g={G.spike} m={M.hair} pos={s.pos} q={s.q} sc={[s.k, s.k, s.k]} out={1.08} />)}
        {BANGS.map(([x, y, z, r], i) => <P key={`b${i}`} g={G.bang} m={M.hair} pos={[x, y + 0.04, z - 0.02]} rot={[-0.42, 0, r]} sc={[1.25, 1, 0.55]} out={1.08} />)}
        {eye(-1)}
        {eye(1)}
        {[-1, 1].map((k) => (
          <mesh key={`w${k}`} geometry={G.brow} material={M.browM} position={[k * 0.17, 0.2 + brow + talk * 0.015, 0.44]} rotation={[0, k * 0.36, -k * 0.1 + brow * -k * 2]} />
        ))}
        {[-1, 1].map((k) => <mesh key={`h${k}`} geometry={G.small} material={M.blush} position={[k * 0.27, -0.14, 0.405]} rotation={[0, k * 0.6, 0]} scale={[0.07, 0.035, 0.02]} />)}
        <mesh geometry={G.small} material={M.mouth} position={[0, -0.2, 0.46]} scale={[0.07 + talk * 0.015, 0.035 * mo + 0.008, 0.02]} />
      </group>
      {arm(1, pose.lArm, pose.lFore)}
      {arm(-1, pose.rArm, pose.rFore)}
      {leg(1, pose.lLeg)}
      {leg(-1, pose.rLeg)}
    </group>
  );
};
