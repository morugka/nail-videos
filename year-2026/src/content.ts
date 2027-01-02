export const FPS = 30;

// One photo laid on top of the background; position and size in pixels of the 1080×1920 frame
export type Print = {
  src: string;
  x: number;
  y: number;
  w: number;
  h: number;
  tilt: number;
};

export type ButScene = {
  id: string;
  background: string;
  prints: Print[];
  done: string;
  but: string; // without «Але», which is painted separately
};

export const BUT_SCENES: ButScene[] = [
  {
    id: "01",
    background: "photos/01/a-bg.jpg",
    prints: [
      { src: "photos/01/c-net.jpg", x: 640, y: 170, w: 390, h: 400, tilt: 3 },
      {
        src: "photos/01/d-fire.jpg",
        x: 630,
        y: 560,
        w: 390,
        h: 400,
        tilt: -2.5,
      },
      {
        src: "photos/01/b-hero.jpg",
        x: 50,
        y: 150,
        w: 610,
        h: 830,
        tilt: -1.5,
      },
    ],
    done: "Спіймала першого в житті коропа",
    but: "випадково.",
  },
];

const words = (s: string) => s.split(/\s+/).length;
export const doneFrames = (s: ButScene) =>
  Math.round(Math.max(2.6, 0.9 + 0.26 * words(s.done)) * FPS);
export const butFrames = (s: ButScene) =>
  Math.round((1.7 + 0.26 * words(s.but)) * FPS);
export const sceneFrames = (s: ButScene) => doneFrames(s) + butFrames(s);
