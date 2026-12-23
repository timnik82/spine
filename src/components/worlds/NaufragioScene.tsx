import './naufragio.css';

const img = (name: string) => `/worlds/naufragio-${name}.webp`;

/** Left, top and width in per cent of the shoal, seconds per beat of the tail. */
type Fish = readonly [number, number, number, number];

/**
 * Small groups at speeds of their own, so that the shoal keeps changing shape
 * and every fish always swims forward. The last two are far away.
 */
const shoals: readonly (readonly Fish[])[] = [
  [[62, 8, 34, 0.62], [20, 38, 30, 0.7], [54, 66, 38, 0.58]],
  [[60, 40, 36, 0.66], [28, 6, 30, 0.6], [8, 62, 33, 0.74]],
  [[66, 20, 30, 0.6], [34, 52, 34, 0.68], [2, 12, 28, 0.64]],
  [[64, 30, 30, 0.7], [36, 4, 28, 0.76], [30, 60, 30, 0.66], [0, 34, 27, 0.72]],
  [[62, 10, 30, 0.68], [34, 46, 28, 0.74], [4, 20, 30, 0.7]],
];

/** The sunken ship: light from the surface, fish, bubbles and drifting specks. */
export function NaufragioScene() {
  return (
    <>
      {/* Still: the water behind the fish, so that they leave no double. */}
      <img src={img('agua')} alt="" className="fb-naufragio-water" />
      <img src={img('raios-1')} alt="" className="fb-naufragio-ray fb-naufragio-ray--1" />
      <img src={img('raios-2')} alt="" className="fb-naufragio-ray fb-naufragio-ray--2" />
      <img src={img('luz-1')} alt="" className="fb-naufragio-light fb-naufragio-light--1" />
      <img src={img('luz-2')} alt="" className="fb-naufragio-light fb-naufragio-light--2" />

      {shoals.map((shoal, index) => (
        <div
          key={index}
          className={`fb-naufragio-shoal fb-naufragio-shoal--${index + 1}`}
        >
          {shoal.map(([left, top, size, beat]) => (
            <i
              key={left}
              style={{ left: `${left}%`, top: `${top}%`, width: `${size}%` }}
            >
              <img
                src={img('peixe')}
                alt=""
                style={{
                  animationDuration: `${beat}s`,
                  // Out of step with each other from the first moment.
                  animationDelay: `${-left / 40}s`,
                }}
              />
            </i>
          ))}
        </div>
      ))}

      <img src={img('poeira')} alt="" className="fb-naufragio-specks" />
      <img src={img('poeira')} alt="" className="fb-naufragio-specks fb-naufragio-specks--2" />

      <img src={img('bolhas-1')} alt="" className="fb-naufragio-bubbles fb-naufragio-bubbles--1" />
      <img src={img('bolhas-2')} alt="" className="fb-naufragio-bubbles fb-naufragio-bubbles--2" />
      <img src={img('bolhas-1')} alt="" className="fb-naufragio-bubbles fb-naufragio-bubbles--3" />
    </>
  );
}
