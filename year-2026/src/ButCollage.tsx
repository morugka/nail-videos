import {
  AbsoluteFill,
  Img,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { GOLD, GoldDivider, IVORY, ramp, SERIF } from "./brand";
import { ButScene, doneFrames } from "./content";

const shade = (alpha: number) => `rgba(0,0,0,${alpha})`;
const SHADOW = "0 2px 5px rgba(0,0,0,0.9), 0 0 30px rgba(0,0,0,0.8)";

const at = (top?: number): React.CSSProperties => ({
  display: "flex",
  flexDirection: "column",
  alignItems: "center",
  ...(top === undefined
    ? {}
    : { position: "absolute", top, left: 76, right: 76 }),
});

// Strictly one after another: colour photos, the achievement, colour drains away, «Але»
export const ButCollage: React.FC<{ scene: ButScene }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const turn = doneFrames(scene);
  const drain = ramp(frame, turn, 20);
  const done = ramp(frame, 15, 16);
  const but = ramp(frame, turn + 19, 16);
  const rest = ramp(frame, turn + 31, 16);
  const { split, darkPhotos } = scene;

  return (
    <AbsoluteFill
      lang="uk"
      style={{ backgroundColor: "black", overflow: "hidden" }}
    >
      <AbsoluteFill
        style={{
          filter: `grayscale(${drain}) brightness(${1 - drain * (darkPhotos ? 0 : 0.15)})`,
        }}
      >
        <Img
          src={staticFile(scene.collage)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            transform: `scale(${1 + (frame / durationInFrames) * 0.03})`,
          }}
        />
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          // light while the photos are in colour, darker once «Але» arrives
          opacity: darkPhotos ? 0.45 + drain * 0.15 : 0.66 + drain * 0.26,
          background: split
            ? `linear-gradient(180deg, ${shade(0)} ${split.done - 150}px, ${shade(0.8)} ${split.done + 20}px, ${shade(0.8)} ${split.done + 280}px, ${shade(0)} ${split.done + 420}px, ${shade(0)} ${split.but - 90}px, ${shade(0.85 * drain)} ${split.but + 90}px, ${shade(0.85 * drain)} 1920px)`
            : `linear-gradient(0deg, ${shade(0.85)} 15%, ${shade(0.8)} 40%, ${shade(0)} 58%)`,
        }}
      />
      {/* Instagram's own buttons cover the bottom of the frame */}
      <AbsoluteFill
        style={{
          justifyContent: "flex-end",
          padding: "0 76px 340px",
          fontFamily: SERIF,
          color: IVORY,
          textAlign: "center",
          textWrap: "balance",
          textShadow: SHADOW,
        }}
      >
        <div style={at(split?.done)}>
          <div
            style={{
              fontWeight: 600,
              fontSize: scene.done.length > 45 ? 64 : 76,
              lineHeight: 1.1,
              letterSpacing: 3,
              fontVariantNumeric: "lining-nums",
              textTransform: "uppercase",
              opacity: done,
              transform: `translateY(${(1 - done) * 30}px)`,
            }}
          >
            {scene.done}
          </div>
        </div>
        <div style={at(split?.but)}>
          <div style={{ marginTop: split ? 0 : 34 }}>
            <GoldDivider width={520} progress={but} />
          </div>
          <div
            style={{
              fontStyle: "italic",
              fontWeight: 600,
              fontSize: 168,
              lineHeight: 1,
              color: GOLD,
              opacity: but,
              filter: `blur(${(1 - but) * 10}px)`,
            }}
          >
            Але
          </div>
          <div
            style={{
              marginTop: 14,
              fontWeight: 600,
              fontSize: 78,
              lineHeight: 1.05,
              opacity: rest,
              transform: `translateY(${(1 - rest) * 24}px)`,
            }}
          >
            {scene.but}
          </div>
        </div>
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          backgroundColor: GOLD,
          opacity: 0.18 * (1 - Math.min(1, frame / 4)),
        }}
      />
    </AbsoluteFill>
  );
};
