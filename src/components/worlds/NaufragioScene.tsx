import './naufragio.css';

const img = (name: string) => `/worlds/naufragio-${name}.webp`;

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

      <img src={img('cardume')} alt="" className="fb-naufragio-school fb-naufragio-school--far" />
      <img src={img('peixes-3')} alt="" className="fb-naufragio-fish fb-naufragio-fish--3" />
      <img src={img('peixes-2')} alt="" className="fb-naufragio-fish fb-naufragio-fish--2" />
      <img src={img('peixes-1')} alt="" className="fb-naufragio-fish fb-naufragio-fish--1" />
      <img src={img('cardume')} alt="" className="fb-naufragio-school" />

      <img src={img('poeira')} alt="" className="fb-naufragio-specks" />
      <img src={img('poeira')} alt="" className="fb-naufragio-specks fb-naufragio-specks--2" />

      <img src={img('bolhas-1')} alt="" className="fb-naufragio-bubbles fb-naufragio-bubbles--1" />
      <img src={img('bolhas-2')} alt="" className="fb-naufragio-bubbles fb-naufragio-bubbles--2" />
      <img src={img('bolhas-1')} alt="" className="fb-naufragio-bubbles fb-naufragio-bubbles--3" />
    </>
  );
}
