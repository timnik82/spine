import {
  SWIM_STRIPS,
  swimAnimation,
  swimBeat,
  swimKeyframes,
  type SwimStyle,
} from '@/lib/swimming';

interface SwimmingAnimalProps {
  /** A picture that faces right. */
  image: string;
  /** Width over height of the picture. */
  aspect: number;
  style: SwimStyle;
}

const STRIP = 100 / SWIM_STRIPS;
/** Strips reach a little under their neighbour, so that no gap can show. */
const OVERLAP = 1.12;

export function SwimmingAnimal({ image, aspect, style }: SwimmingAnimalProps) {
  return (
    <div className="fb-swim" style={{ paddingBottom: `${100 / aspect}%` }}>
      <style>{swimKeyframes(style, aspect)}</style>
      {Array.from({ length: SWIM_STRIPS }, (_, strip) => (
        <i
          key={strip}
          style={{
            left: `${strip * STRIP}%`,
            width: `${STRIP}%`,
            animationName: swimAnimation(style, strip),
            animationDuration: `${swimBeat(style)}s`,
          }}
        >
          <b
            style={{
              width: strip === SWIM_STRIPS - 1 ? '100%' : `${OVERLAP * 100}%`,
            }}
          >
            <img
              src={image}
              alt=""
              style={{
                left: 0,
                width: `${(SWIM_STRIPS * 100) / (strip === SWIM_STRIPS - 1 ? 1 : OVERLAP)}%`,
                transform: `translateX(${-strip * STRIP}%)`,
              }}
            />
          </b>
        </i>
      ))}
    </div>
  );
}
