import { Composition } from "remotion";
import { ButCollage } from "./ButCollage";
import { BUT_SCENES, FPS, sceneFrames } from "./content";

export const RemotionRoot: React.FC = () => (
  <>
    {BUT_SCENES.map((scene) => (
      <Composition
        key={scene.id}
        id={`Scene${scene.id}`}
        component={ButCollage}
        defaultProps={{ scene }}
        durationInFrames={sceneFrames(scene)}
        fps={FPS}
        width={1080}
        height={1920}
      />
    ))}
  </>
);
