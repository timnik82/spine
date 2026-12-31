/**
 * The music each football world plays, one loop per world in
 * `public/sounds/music/<world id>.mp3`. A world without an entry is silent.
 *
 * The files come out of `design/football/music_loop.py`, which prints the
 * loop's length. Each file holds the loop with a little of itself repeated
 * before and after it, so that the app can play a window of exactly
 * `loopSeconds` from inside the file: the silence an MP3 decoder adds at either
 * end then never reaches the seam.
 */

/** How much of the loop the files repeat at each end. */
export const MUSIC_FILE_PAD_SECONDS = 0.25;

export interface WorldMusic {
  loopSeconds: number;
}

export const worldMusic: Readonly<Record<string, WorldMusic>> = {
  castelo: { loopSeconds: 48.001451 },
  raman: { loopSeconds: 48 },
  dinossauros: { loopSeconds: 48 },
  selva: { loopSeconds: 48 },
  aurora: { loopSeconds: 48 },
  piratas: { loopSeconds: 48 },
  lua: { loopSeconds: 48 },
  estadio: { loopSeconds: 48 },
  naufragio: { loopSeconds: 48 },
  submarino: { loopSeconds: 48.001451 },
  lisboa: { loopSeconds: 48 },
};
