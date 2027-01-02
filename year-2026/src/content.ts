export const FPS = 30;

export type ButScene = {
  id: string;
  collage: string; // ready 1080×1920 collage
  darkPhotos?: boolean; // shot on black: needs almost no extra shading under the text
  done: string;
  but: string; // without «Але», which is painted separately
};

export const BUT_SCENES: ButScene[] = [
  {
    id: "01",
    collage: "photos/01/collage.jpg",
    done: "Спіймала першого в житті коропа",
    but: "випадково.",
  },
  {
    id: "04",
    collage: "photos/04/collage.webp",
    darkPhotos: true,
    done: "Посіла перше місце на чемпіонаті з\u00a0нігтьового сервісу",
    but: "знецінила власну перемогу.",
  },
  {
    id: "07",
    collage: "photos/07/collage.webp",
    darkPhotos: true,
    done: "Прокачала навички фотозйомки",
    but: "майже ними не користуюся.",
  },
  {
    id: "08",
    collage: "photos/08/collage.webp",
    darkPhotos: true,
    done: "Навчилася працювати швидше",
    but: "все одно вважаю себе повільною.",
  },
  {
    id: "10",
    collage: "photos/10/collage.webp",
    done: "Майже тиждень жила у Львові",
    but: "більшу частину часу провела в готелі.",
  },
];

const words = (s: string) => s.split(/\s+/).length;
export const doneFrames = (s: ButScene) =>
  Math.round(Math.max(2.6, 0.9 + 0.26 * words(s.done)) * FPS);
export const butFrames = (s: ButScene) =>
  Math.round((1.7 + 0.26 * words(s.but)) * FPS);
export const sceneFrames = (s: ButScene) => doneFrames(s) + butFrames(s);
