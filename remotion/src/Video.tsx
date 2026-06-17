import React from "react";
import {
  AbsoluteFill,
  Sequence,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import storyboard from "../../screenplay/scenes.json";

type Scene = (typeof storyboard.scenes)[number];

const INK = "#ebf4ff";
const INK_DIM = "#96b2d6";
const BRAND = "noamayar";
const COURSE_TAG = "BIU · AI-Agents · EX06 · group noamayar";

/** One scene, animated by its local frame. Mirrors src/frames.py. */
const SceneView: React.FC<{ scene: Scene }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();

  const reveal = interpolate(frame, [0, durationInFrames * 0.45], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const isBrand = scene.type === "brand" || scene.type === "cta";

  let dx = 0;
  let dy = 0;
  let opacity = 1;
  let scale = 1;
  if (scene.anim === "slide_in") dx = (1 - reveal) * -0.18 * width;
  if (scene.anim === "fade_up") {
    dy = (1 - reveal) * 0.1 * height;
    opacity = reveal;
  }
  if (scene.anim === "fade_out") {
    opacity = interpolate(
      frame,
      [durationInFrames - fps * 1.2, durationInFrames],
      [1, 0],
      { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
    );
  }
  if (scene.anim === "logo_pop") {
    scale = spring({ frame, fps, config: { damping: 12, mass: 0.6 } });
  }

  const titleSize = Math.round(height * (isBrand ? 0.13 : 0.085));

  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(135deg, ${scene.bg[0]}, ${scene.bg[1]})`,
        fontFamily: "Segoe UI, Arial, sans-serif",
      }}
    >
      {/* accent ring for the brand reveal */}
      {scene.anim === "logo_pop" && (
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div
            style={{
              width: height * 0.44 * reveal,
              height: height * 0.44 * reveal,
              borderRadius: "50%",
              border: `4px solid ${scene.accent}`,
              opacity: 0.5,
            }}
          />
        </AbsoluteFill>
      )}

      <AbsoluteFill
        style={{
          alignItems: "center",
          justifyContent: "center",
          flexDirection: "column",
          opacity,
          transform: `translate(${dx}px, ${dy}px) scale(${scale})`,
          textAlign: "center",
          padding: "0 8%",
        }}
      >
        <div
          style={{
            width: width * 0.1 * reveal,
            height: 5,
            background: scene.accent,
            marginBottom: height * 0.04,
          }}
        />
        <div style={{ color: INK, fontSize: titleSize, fontWeight: 900, lineHeight: 1.1 }}>
          {scene.title}
        </div>
        <div
          style={{
            color: INK_DIM,
            fontSize: Math.round(height * 0.038),
            marginTop: height * 0.03,
            maxWidth: "78%",
          }}
        >
          {scene.subtitle}
        </div>
      </AbsoluteFill>

      {/* persistent brand chrome */}
      <div style={{ position: "absolute", left: "4%", bottom: "8%", color: scene.accent, fontWeight: 700, fontSize: height * 0.03 }}>
        {BRAND}
      </div>
      <div style={{ position: "absolute", right: "4%", bottom: "8.4%", color: INK_DIM, fontSize: height * 0.022 }}>
        {COURSE_TAG}
      </div>
    </AbsoluteFill>
  );
};

/** Global progress bar drawn across the whole timeline. */
const ProgressBar: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames, width } = useVideoConfig();
  const w = interpolate(frame, [0, durationInFrames], [0, width]);
  return (
    <div style={{ position: "absolute", bottom: 0, left: 0, height: 5, width: w, background: "#4da3ff" }} />
  );
};

export const Promo: React.FC = () => {
  const { fps } = useVideoConfig();
  let from = 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#06122e" }}>
      {storyboard.scenes.map((scene) => {
        const dur = Math.round(scene.duration * fps);
        const seq = (
          <Sequence key={scene.id} from={from} durationInFrames={dur} name={scene.id}>
            <SceneView scene={scene} />
          </Sequence>
        );
        from += dur;
        return seq;
      })}
      <ProgressBar />
    </AbsoluteFill>
  );
};
