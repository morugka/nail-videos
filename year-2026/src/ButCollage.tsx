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

// The achievement sits on the seam between the two rows of photos
const DEFAULT_TEXT: NonNullable<ButScene["textAt"]> = { done: 960, but: 1230 };
const block: React.CSSProperties = {
  position: "absolute",
  left: 76,
  right: 76,
  display: "flex",
  flexDirection: "column",
  alignItems: "center",
};

// Strictly one after another: colour photos, the achievement, colour drains away, «Але»
export const ButCollage: React.FC<{ scene: ButScene }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const turn = doneFrames(scene);
  const drain = ramp(frame, turn, 20);
  const done = ramp(frame, 15, 16);
  const but = ramp(frame, turn + 19, 16);
  const rest = ramp(frame, turn + 31, 16);
  const { darkPhotos, textAt = DEFAULT_TEXT } = scene;

  // where the darkening under «Але» starts
  const shadeFrom = textAt.shadeFrom ?? textAt.but - 110;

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
          opacity: darkPhotos ? 0.75 : 1,
          background: [
            `linear-gradient(180deg, ${shade(0)} ${textAt.done - 260}px, ${shade(0.62)} ${textAt.done - 90}px, ${shade(0.62)} ${textAt.done + 90}px, ${shade(0)} ${textAt.done + 260}px)`,
            `linear-gradient(180deg, ${shade(0)} ${shadeFrom}px, ${shade(0.72 * drain)} ${shadeFrom + (textAt.shadeFrom ? 40 : 200)}px, ${shade(0.72 * drain)} 1920px)`,
          ].join(", "),
        }}
      />
      {/* Instagram's own buttons cover the bottom of the frame */}
      <AbsoluteFill
        style={{
          fontFamily: SERIF,
          color: IVORY,
          textAlign: "center",
          textWrap: "balance",
          textShadow: SHADOW,
        }}
      >
        <div
          style={{ ...block, top: textAt.done, transform: "translateY(-50%)" }}
        >
          <div
            style={{
              fontWeight: 600,
              fontSize:
                scene.done.length > 58 ? 56 : scene.done.length > 45 ? 64 : 76,
              lineHeight: 1.1,
              letterSpacing: 3,
              fontVariantNumeric: "lining-nums",
              whiteSpace: "pre-line",
              textTransform: "uppercase",
              opacity: done,
              transform: `translateY(${(1 - done) * 30}px)`,
            }}
          >
            {scene.done}
          </div>
        </div>
        <div style={{ ...block, top: textAt.but }}>
          <GoldDivider width={520} progress={but} />
          <div
            style={{
              fontWeight: 600,
              fontSize: 138,
              lineHeight: 1,
              marginTop: 26,
              letterSpacing: 14,
              marginRight: -14,
              textTransform: "uppercase",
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
