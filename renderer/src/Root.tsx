import React from "react";
import { Composition } from "remotion";
import { Main } from "./Main";
import type { EditPlan } from "./types";

const EMPTY: EditPlan = {
  name: "preview",
  video: "",
  width: 1080,
  height: 1920,
  fps: 30,
  duration: 5,
  watermark: "@DAILYIDOLS",
  colors: {},
  captions: [],
  emojis: [],
  flashes: [],
  arrows: [],
  circles: [],
  ellipses: [],
  nameTags: [],
  titleCards: [],
  zooms: [],
  ending: null,
};

export const Root: React.FC = () => (
  <Composition
    id="Main"
    component={Main as unknown as React.FC<Record<string, unknown>>}
    defaultProps={{ plan: EMPTY }}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={150}
    calculateMetadata={({ props }) => {
      const plan = (props as { plan: EditPlan }).plan;
      return {
        width: plan.width,
        height: plan.height,
        fps: plan.fps,
        durationInFrames: Math.max(1, Math.floor(plan.duration * plan.fps)),
      };
    }}
  />
);
