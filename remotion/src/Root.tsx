import { Composition } from "remotion";
import { Promo } from "./Video";
import storyboard from "../../screenplay/scenes.json";

// durationInFrames is derived from the SAME scenes.json the Python pipeline
// uses, so the two renderers always agree on length.
const fps = storyboard.meta.fps;
const totalFrames = storyboard.scenes.reduce(
  (acc, s) => acc + Math.round(s.duration * fps),
  0
);

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="noamayar-promo"
      component={Promo}
      durationInFrames={totalFrames}
      fps={fps}
      width={storyboard.meta.width}
      height={storyboard.meta.height}
    />
  );
};
