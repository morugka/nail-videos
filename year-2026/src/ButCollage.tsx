import { loadFont } from "@remotion/fonts";
import {
  AbsoluteFill,
  Easing,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { ButScene, doneFrames } from "./content";
import { Lacquer, LacquerDefs } from "./Lacquer";

const SANS = "Sofia Sans Extra Condensed";
loadFont({
  family: SANS,
  url: staticFile("fonts/SofiaSansExtraCondensed.ttf"),
  weight: "1 1000",
});
loadFont({
  family: "Caveat",
  url: staticFile("fonts/Caveat.ttf"),
  weight: "400 700",
});

const ramp = (
  frame: number,
  from: number,
  length: number,
  easing = Easing.bezier(0.22, 1, 0.36, 1),
) =>
  interpolate(frame, [from, from + length], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing,
  });

// The collage is in colour until «Але» drains it
export const ButCollage: React.FC<{ scene: ButScene }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const turn = doneFrames(scene);
  const drain = ramp(frame, turn, 9);
  const since = frame - turn;
  const kick = since >= 0 ? Math.exp(-since / 4) * Math.cos(since * 1.4) : 0;
  const drift = frame / durationInFrames;
  const done = ramp(frame, 6, 16);
  const rest = ramp(frame, turn + 12, 12);

  return (
    <AbsoluteFill
      lang="uk"
      style={{ backgroundColor: "#0b0a0c", overflow: "hidden" }}
    >
      <LacquerDefs />
      <AbsoluteFill
        style={{
          transform: `scale(${1 + kick * 0.025})`,
          filter: `grayscale(${drain}) contrast(${1 + drain * 0.1}) brightness(${1 - drain * (scene.darkPhotos ? 0 : 0.2)})`,
        }}
      >
        <Img
          src={staticFile(scene.collage)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            transform: `scale(${1 + drift * 0.03})`,
          }}
        />
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          // light while the photos are in colour, darker once «Але» arrives
          opacity: scene.darkPhotos ? 0.2 + drain * 0.2 : 0.42 + drain * 0.5,
          background:
            "linear-gradient(0deg, rgba(11,10,12,0.8) 15%, rgba(11,10,12,0.8) 38%, rgba(11,10,12,0) 58%)",
        }}
      />
      {/* Instagram's own buttons cover the bottom and the right edge */}
      <AbsoluteFill
        style={{
          justifyContent: "flex-end",
          paddingBottom: 330,
          paddingLeft: 84,
          paddingRight: 130,
          fontFamily: SANS,
          // the default letter shapes are Bulgarian; ss01 gives the ones used in Ukrainian
          fontFeatureSettings: '"ss01"',
          color: "white",
        }}
      >
        <div
          style={{
            fontWeight: 800,
            textShadow: "0 2px 6px rgba(0,0,0,0.7), 0 0 36px rgba(0,0,0,0.75)",
            fontSize: 118,
            lineHeight: 1,
            textWrap: "balance",
            opacity: done,
            transform: `translateY(${(1 - done) * 36}px)`,
          }}
        >
          {scene.done}
        </div>
        <div
          style={{
            marginTop: 6,
            transform: "rotate(-4deg)",
            transformOrigin: "left",
          }}
        >
          <Lacquer
            text="Але"
            progress={ramp(frame, turn + 1, 13, Easing.linear)}
            size={240}
          />
        </div>
        <div
          style={{
            fontWeight: 600,
            textShadow: "0 2px 6px rgba(0,0,0,0.7), 0 0 36px rgba(0,0,0,0.75)",
            fontSize: 96,
            lineHeight: 1,
            textWrap: "balance",
            opacity: rest,
            transform: `translateX(${(1 - rest) * -30}px)`,
          }}
        >
          {scene.but}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
