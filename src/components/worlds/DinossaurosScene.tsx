import type { CSSProperties, ReactNode } from 'react';
import { cabeca, pescoco, type Joint } from './dinossaurosNecks';
import './dinossauros.css';

/**
 * A neck in short pieces, each hanging from the one before. The browser turns
 * them, so the movement is as smooth as the screen, and every piece follows a
 * moment later than the last.
 */
function Neck({ image, joints }: { image: string; joints: Joint[] }) {
  return joints.reduceRight<ReactNode>(
    (rest, { origin, share, clip }, index) => (
      <i
        className="fb-dinossauros-joint"
        style={
          {
            transformOrigin: origin,
            animationDelay: `${(index - joints.length) * 0.045}s`,
            '--share': share,
          } as CSSProperties
        }
      >
        <img
          src={image}
          alt=""
          style={{ clipPath: clip, WebkitClipPath: clip }}
        />
        {rest}
      </i>
    ),
    null,
  );
}

/** Smoke rises, the light turns, the water glints and the herd stirs. */
export function DinossaurosScene() {
  return (
    <>
      <img
        className="fb-dinossauros-plume"
        src="/worlds/dinossauros-fumo.webp"
        alt=""
      />
      <img
        className="fb-dinossauros-plume"
        src="/worlds/dinossauros-fumo.webp"
        alt=""
      />
      <img
        className="fb-dinossauros-puff"
        src="/worlds/dinossauros-puff.webp"
        alt=""
      />
      <img
        className="fb-dinossauros-puff"
        src="/worlds/dinossauros-puff.webp"
        alt=""
      />

      <img
        className="fb-dinossauros-ray"
        src="/worlds/dinossauros-raios.webp"
        alt=""
      />
      <img
        className="fb-dinossauros-ray"
        src="/worlds/dinossauros-raios.webp"
        alt=""
      />

      <img
        className="fb-dinossauros-glint"
        src="/worlds/dinossauros-brilho-1.webp"
        alt=""
      />
      <img
        className="fb-dinossauros-glint"
        src="/worlds/dinossauros-brilho-2.webp"
        alt=""
      />

      <img
        className="fb-dinossauros-behind"
        src="/worlds/dinossauros-limpo.webp"
        alt=""
      />
      <i className="fb-dinossauros-neck">
        <Neck image="/worlds/dinossauros-pescoco.webp" joints={pescoco} />
      </i>
      <i className="fb-dinossauros-head">
        <Neck image="/worlds/dinossauros-cabeca.webp" joints={cabeca} />
      </i>

      <img
        className="fb-dinossauros-mist"
        src="/worlds/dinossauros-nevoa.webp"
        alt=""
      />
      <img
        className="fb-dinossauros-mist"
        src="/worlds/dinossauros-nevoa.webp"
        alt=""
      />
      <i className="fb-dinossauros-dust fb-dinossauros-dust--1" />
      <i className="fb-dinossauros-dust fb-dinossauros-dust--2" />
    </>
  );
}
