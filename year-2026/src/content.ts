export const FPS = 30;

export type ButScene = {
  id: string;
  collage: string; // ready 1080×1920 collage
  darkPhotos?: boolean; // shot on black: needs almost no extra shading under the text
  // vertical centre of the achievement and top of «Але», when the defaults would cover a face
  textAt?: { done: number; but: number; shadeFrom?: number };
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
    id: "03",
    collage: "photos/03/collage.jpg",
    darkPhotos: true,
    textAt: { done: 915, but: 1335, shadeFrom: 1040 },
    done: "Запустила\nдва офлайн\u2011курси:\nбазовий та\u00a0підвищення\nкваліфікації",
    but: "мені досі страшно.",
  },
  {
    id: "04",
    collage: "photos/04/collage.webp",
    darkPhotos: true,
    done: "Посіла перше місце на чемпіонаті з\u00a0нігтьового сервісу",
    but: "знецінила власну перемогу.",
  },
  {
    id: "06",
    collage: "photos/06/collage.webp",
    textAt: { done: 912, but: 1262 },
    done: "Гучно, шумно та\u00a0весело відсвяткувала 40\u2011річчя в\u00a0рок\u2011стилі",
    but: "вечірка закінчилася викликом швидкої.",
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
  Math.round(Math.max(2.8, 1.2 + 0.26 * words(s.done)) * FPS);
export const butFrames = (s: ButScene) =>
  Math.round((2.3 + 0.26 * words(s.but)) * FPS);
export const sceneFrames = (s: ButScene) => doneFrames(s) + butFrames(s);
