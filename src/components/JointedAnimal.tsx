import type { CSSProperties, ReactNode } from 'react';

/** One piece of a body, hanging from the piece before it. */
interface Piece {
  /** The point it turns about. */
  origin: string;
  /** How far it turns to either side, in degrees. */
  turn: number;
  /** Where in the beat it starts, from -1 to 0. */
  start: number;
  clip: string;
}

export interface JointedBody {
  /** Width over height of the picture. */
  aspect: number;
  /** How far the chest rises and sinks, in per cent of the height. */
  rise: number;
  riseStart: number;
  root: Piece;
  tail: Piece[];
  head: Piece[];
}

/**
 * An animal cut into pieces that the browser turns, so that a slow beat stays
 * as smooth as the screen. The pieces are made beforehand
 * (`design/football/swim_joints.py`).
 */
export function JointedAnimal({
  image,
  beat,
  body,
}: {
  image: string;
  /** Seconds for one beat. */
  beat: number;
  body: JointedBody;
}) {
  // Each way takes half a beat.
  const timing = (start: number) => ({
    animationDuration: `${beat / 2}s`,
    animationDelay: `${start * beat}s`,
  });
  const piece = (
    { origin, turn, start, clip }: Piece,
    rest: ReactNode
  ) => (
    <i
      className="fb-joint"
      style={
        {
          ...timing(start),
          transformOrigin: origin,
          '--turn': `${turn}deg`,
        } as CSSProperties
      }
    >
      <img src={image} alt="" style={{ clipPath: clip, WebkitClipPath: clip }} />
      {rest}
    </i>
  );
  const chain = (pieces: Piece[]) =>
    pieces.reduceRight<ReactNode>((rest, next) => piece(next, rest), null);

  return (
    <div
      className="fb-jointed"
      style={{ paddingBottom: `${100 / body.aspect}%` }}
    >
      <i
        className="fb-joint fb-joint--rise"
        style={
          {
            ...timing(body.riseStart),
            '--rise': `${body.rise}%`,
          } as CSSProperties
        }
      >
        {piece(
          body.root,
          <>
            {chain(body.head)}
            {chain(body.tail)}
          </>
        )}
      </i>
    </div>
  );
}
