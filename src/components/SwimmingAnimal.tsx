export interface SwimFrames {
  /** Frames in one beat of the tail, stacked in a column. */
  count: number;
  /** Width over height of one frame. */
  aspect: number;
  /** Seconds for one beat. */
  beat: number;
}

/**
 * An animal that bends its whole body. The frames are drawn beforehand
 * (`design/football/swim_frames.py`); the column just steps past a window.
 */
export function SwimmingAnimal({
  image,
  count,
  aspect,
  beat,
}: SwimFrames & { image: string }) {
  return (
    <div className="fb-swim" style={{ paddingBottom: `${100 / aspect}%` }}>
      <img
        src={image}
        alt=""
        style={{
          animationDuration: `${beat}s`,
          animationTimingFunction: `steps(${count})`,
        }}
      />
    </div>
  );
}
