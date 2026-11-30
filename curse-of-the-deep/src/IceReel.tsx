import { loadFont } from "@remotion/fonts";
import { fade } from "@remotion/transitions/fade";
import { linearTiming, TransitionSeries } from "@remotion/transitions";
import {
  AbsoluteFill,
  Composition,
  Easing,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

// ICE QUEEN — Reels from three photos: marble from two cat-eye gels (Leaf + Ice).
// Brand rules: black, ivory + gold, serif caps, NO italic.

const cinzel = "Cinzel";
const cormorant = "Cormorant Garamond";
loadFont({ family: cinzel, url: staticFile("fonts/Cinzel.ttf"), weight: "400 900" });
loadFont({ family: cormorant, url: staticFile("fonts/Cormorant.ttf"), weight: "300 700" });

const GOLD = "#c9a36a";
const GOLD_LIGHT = "#e2c48c";
const IVORY = "#f2ece2";
const FPS = 30;
const W = 1080;
const H = 1920;
const FADE = 8;
const ease = Easing.bezier(0.33, 0, 0.2, 1);

const PHOTOS = {
  fan: staticFile("ice/fan.jpg"),
  vertical: staticFile("ice/vertical.jpg"),
  first: staticFile("ice/first.jpg"),
};

type Cam = { s: number; x: number; y: number }; // zoom, focal point (0..1 of photo)

// A 4:5 photo filling the 9:16 frame, with a slow camera move between two framings
const Photo: React.FC<{ src: string; from: Cam; to: Cam }> = ({ src, from, to }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const p = interpolate(frame, [0, durationInFrames], [0, 1], {
    extrapolateRight: "clamp",
    easing: Easing.inOut(Easing.sin),
  });
  const s = interpolate(p, [0, 1], [from.s, to.s]);
  const x = interpolate(p, [0, 1], [from.x, to.x]);
  const y = interpolate(p, [0, 1], [from.y, to.y]);
  const iw = H * 0.8 * s;
  const ih = H * s;
  const left = Math.min(0, Math.max(W - iw, W / 2 - x * iw));
  const top = Math.min(0, Math.max(H - ih, H / 2 - y * ih));
  return (
    <AbsoluteFill style={{ backgroundColor: "black", overflow: "hidden" }}>
      <Img
        src={src}
        style={{ position: "absolute", left, top, width: iw, height: ih }}
      />
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse 95% 80% at 50% 45%, transparent 60%, rgba(0,0,0,0.35) 100%)",
        }}
      />
    </AbsoluteFill>
  );
};

const GoldDivider: React.FC<{ width: number; progress: number }> = ({ width, progress }) => (
  <div style={{ display: "flex", alignItems: "center", gap: 16, width, opacity: progress }}>
    <div
      style={{
        height: 2,
        flex: 1,
        background: `linear-gradient(90deg, transparent, ${GOLD})`,
        transform: `scaleX(${progress})`,
        transformOrigin: "right",
      }}
    />
    <div style={{ width: 12, height: 12, background: GOLD, transform: `rotate(45deg) scale(${progress})` }} />
    <div
      style={{
        height: 2,
        flex: 1,
        background: `linear-gradient(90deg, ${GOLD}, transparent)`,
        transform: `scaleX(${progress})`,
        transformOrigin: "left",
      }}
    />
  </div>
);

const Logo: React.FC<{ opacity: number }> = ({ opacity }) => (
  <div
    style={{
      position: "absolute",
      top: 150,
      left: 0,
      right: 0,
      display: "flex",
      flexDirection: "column",
      alignItems: "center",
      gap: 8,
      opacity,
    }}
  >
    <div style={{ fontFamily: cormorant, fontSize: 92, color: GOLD_LIGHT, lineHeight: 1, display: "flex" }}>
      <span>K</span>
      <span style={{ marginLeft: -12, marginTop: 22 }}>M</span>
    </div>
    <div style={{ fontFamily: cinzel, fontSize: 18, letterSpacing: 5, color: GOLD }}>NAIL ARTIST</div>
    <GoldDivider width={200} progress={1} />
  </div>
);

const useIn = (delay: number, len = 16) => {
  const frame = useCurrentFrame();
  return interpolate(frame, [delay, delay + len], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: ease,
  });
};

const BottomShade: React.FC<{ opacity?: number }> = ({ opacity = 1 }) => (
  <AbsoluteFill
    style={{
      background: "linear-gradient(0deg, rgba(0,0,0,0.92) 0%, rgba(0,0,0,0.78) 30%, rgba(0,0,0,0) 58%)",
      opacity,
    }}
  />
);

// Lower-third block, kept above the Instagram UI
const Lower: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 330 }}>
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 24, padding: "0 80px", textShadow: "0 2px 20px rgba(0,0,0,0.85)" }}>
      {children}
    </div>
  </AbsoluteFill>
);

const Hook: React.FC = () => {
  const a = useIn(4, 20);
  const b = useIn(22, 18);
  return (
    <>
      <BottomShade />
      <Logo opacity={a} />
      <Lower>
        <div
          style={{
            fontFamily: cinzel,
            fontSize: 84,
            lineHeight: 1.1,
            color: IVORY,
            letterSpacing: 6 + (1 - a) * 20,
            textAlign: "center",
            opacity: a,
            filter: `blur(${(1 - a) * 8}px)`,
          }}
        >
          ДВА КОТЯЧИХ
          <br />
          ОКА
        </div>
        <GoldDivider width={460} progress={b} />
        <div style={{ fontFamily: cinzel, fontSize: 72, letterSpacing: 8, color: GOLD_LIGHT, opacity: b }}>
          ОДИН МАРМУР
        </div>
      </Lower>
    </>
  );
};

const Duo: React.FC = () => {
  const a = useIn(4);
  const b = useIn(14);
  const dot = (c: string) => (
    <div style={{ width: 22, height: 22, borderRadius: 11, background: c, boxShadow: `0 0 24px ${c}` }} />
  );
  const name = (t: string, sub: string, c: string, p: number) => (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 14, opacity: p }}>
      {dot(c)}
      <div style={{ fontFamily: cinzel, fontSize: 80, letterSpacing: 8, color: IVORY }}>{t}</div>
      <div style={{ fontFamily: cormorant, fontWeight: 600, fontSize: 32, letterSpacing: 8, color: GOLD }}>{sub}</div>
    </div>
  );
  return (
    <>
      <BottomShade />
      <Lower>
        <div style={{ display: "flex", alignItems: "center", gap: 60 }}>
          {name("LEAF", "ЗЕЛЕНЕ", "#3f8f6a", a)}
          <div style={{ fontFamily: cormorant, fontSize: 70, color: GOLD, opacity: b, marginTop: 30 }}>×</div>
          {name("ICE", "СИНЄ", "#2f7fb0", b)}
        </div>
      </Lower>
    </>
  );
};

const Step: React.FC<{ n: string; text: string; sub?: string }> = ({ n, text, sub }) => {
  const a = useIn(4);
  const b = useIn(12);
  return (
    <>
      <BottomShade />
      <Lower>
        <div style={{ fontFamily: cinzel, fontSize: 34, letterSpacing: 10, color: GOLD, opacity: a }}>{n}</div>
        <div
          style={{
            fontFamily: cormorant,
            fontWeight: 600,
            fontSize: 66,
            lineHeight: 1.08,
            letterSpacing: 4,
            color: IVORY,
            textTransform: "uppercase",
            textAlign: "center",
            opacity: a,
            transform: `translateY(${(1 - a) * 24}px)`,
          }}
        >
          {text}
        </div>
        <GoldDivider width={380} progress={b} />
        {sub ? (
          <div
            style={{
              fontFamily: cormorant,
              fontWeight: 600,
              fontSize: 36,
              letterSpacing: 6,
              color: GOLD_LIGHT,
              textTransform: "uppercase",
              textAlign: "center",
              opacity: b,
            }}
          >
            {sub}
          </div>
        ) : null}
      </Lower>
    </>
  );
};

const End: React.FC = () => {
  const a = useIn(6, 20);
  const b = useIn(22, 18);
  const c = useIn(36, 18);
  return (
    <>
      <AbsoluteFill style={{ backgroundColor: `rgba(0,0,0,${0.45 * a})` }} />
      <BottomShade />
      <Logo opacity={a} />
      <Lower>
        <div
          style={{
            fontFamily: cinzel,
            fontSize: 120,
            lineHeight: 1.05,
            letterSpacing: 10,
            textAlign: "center",
            opacity: a,
            filter: `blur(${(1 - a) * 8}px)`,
          }}
        >
          <span style={{ color: IVORY }}>ICE</span>
          <br />
          <span style={{ color: GOLD_LIGHT }}>QUEEN</span>
        </div>
        <GoldDivider width={460} progress={b} />
        <div
          style={{
            fontFamily: cormorant,
            fontWeight: 600,
            fontSize: 40,
            letterSpacing: 6,
            color: IVORY,
            opacity: b,
          }}
        >
          ПИШІТЬ «ICE» У ДИРЕКТ
        </div>
        <div style={{ fontFamily: cormorant, fontWeight: 600, fontSize: 30, letterSpacing: 8, color: GOLD, opacity: c }}>
          ДНІПРО · НАРОЩУВАННЯ
        </div>
      </Lower>
    </>
  );
};

type Scene = { name: string; frames: number; src: string; from: Cam; to: Cam; overlay: React.ReactNode };

const SCENES: Scene[] = [
  { name: "Гачок", frames: 84, src: PHOTOS.fan, from: { s: 1.0, x: 0.55, y: 0.42 }, to: { s: 1.1, x: 0.52, y: 0.4 }, overlay: <Hook /> },
  { name: "Leaf × Ice", frames: 72, src: PHOTOS.fan, from: { s: 2.3, x: 0.36, y: 0.28 }, to: { s: 2.1, x: 0.4, y: 0.4 }, overlay: <Duo /> },
  { name: "01 База", frames: 66, src: PHOTOS.vertical, from: { s: 1.15, x: 0.5, y: 0.7 }, to: { s: 1.25, x: 0.5, y: 0.4 }, overlay: <Step n="01" text="База для розтікання" sub="без підложки" /> },
  { name: "02 Пензлик", frames: 66, src: PHOTOS.vertical, from: { s: 2.0, x: 0.46, y: 0.52 }, to: { s: 2.2, x: 0.5, y: 0.42 }, overlay: <Step n="02" text="Два кольори на одному пензлику" /> },
  { name: "03 Хвилі", frames: 66, src: PHOTOS.first, from: { s: 1.0, x: 0.5, y: 0.45 }, to: { s: 1.12, x: 0.48, y: 0.42 }, overlay: <Step n="03" text="Хвилі · мазки · точки" /> },
  { name: "04 Тонкий пензлик", frames: 66, src: PHOTOS.fan, from: { s: 2.0, x: 0.34, y: 0.42 }, to: { s: 2.2, x: 0.38, y: 0.36 }, overlay: <Step n="04" text="Тонкий пензлик" sub="прожилки й межі" /> },
  { name: "05 Магніт", frames: 66, src: PHOTOS.vertical, from: { s: 1.6, x: 0.5, y: 0.32 }, to: { s: 1.8, x: 0.52, y: 0.28 }, overlay: <Step n="05" text="Магніт" sub="відблиск оживає" /> },
  { name: "06 Топ", frames: 66, src: PHOTOS.first, from: { s: 1.5, x: 0.45, y: 0.42 }, to: { s: 1.65, x: 0.5, y: 0.38 }, overlay: <Step n="06" text="Сушка і топ" /> },
  { name: "Фінал", frames: 120, src: PHOTOS.fan, from: { s: 1.12, x: 0.52, y: 0.4 }, to: { s: 1.0, x: 0.55, y: 0.42 }, overlay: <End /> },
];

export const IceReel: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "black" }}>
    <TransitionSeries>
      {SCENES.flatMap((sc, i) => {
        const seq = (
          <TransitionSeries.Sequence key={sc.name} name={sc.name} durationInFrames={sc.frames}>
            <Photo src={sc.src} from={sc.from} to={sc.to} />
            {sc.overlay}
          </TransitionSeries.Sequence>
        );
        return i === 0
          ? [seq]
          : [
              <TransitionSeries.Transition key={sc.name + "-t"} presentation={fade()} timing={linearTiming({ durationInFrames: FADE })} />,
              seq,
            ];
      })}
    </TransitionSeries>
  </AbsoluteFill>
);

export const IceReelComposition = () => (
  <Composition
    id="IceReel"
    component={IceReel}
    durationInFrames={SCENES.reduce((a, s) => a + s.frames, 0) - FADE * (SCENES.length - 1)}
    fps={FPS}
    width={W}
    height={H}
  />
);
