export interface FrameLoop {
  /** Frames in one beat of the tail or the wings, stacked in a column. */
  count: number;
  /** Width over height of one frame. */
  aspect: number;
  /** Seconds for one beat. */
  beat: number;
}

/**
 * An animal that swims or flaps. The frames are made beforehand
 * (`design/football/swim_frames.py`, `flap_frames.py`); the column just steps
 * past a window.
 */
export function MovingAnimal({
  image,
  count,
  aspect,
  beat,
}: FrameLoop & { image: string }) {
  return (
    <div className="fb-frames" style={{ paddingBottom: `${100 / aspect}%` }}>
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
