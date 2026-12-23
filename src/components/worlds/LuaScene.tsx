import './lua.css';

const img = (name: string) => `/worlds/lua-${name}.webp`;

/** The Moon: stars, the Earth's rim, a satellite and the lights of the base. */
export function LuaScene() {
  return (
    <>
      <img src={img('estrelas-1')} alt="" className="fb-lua-stars fb-lua-stars--1" />
      <img src={img('estrelas-2')} alt="" className="fb-lua-stars fb-lua-stars--2" />
      <img src={img('estrelas-3')} alt="" className="fb-lua-stars fb-lua-stars--3" />
      <img src={img('estrelas-4')} alt="" className="fb-lua-stars fb-lua-stars--4" />

      <img src={img('atmosfera')} alt="" className="fb-lua-rim" />
      <i className="fb-lua-satellite" />

      <img src={img('brilhos-1')} alt="" className="fb-lua-dust fb-lua-dust--1" />
      <img src={img('brilhos-2')} alt="" className="fb-lua-dust fb-lua-dust--2" />

      <img src={img('rover')} alt="" className="fb-lua-rover" />
      <img src={img('base')} alt="" className="fb-lua-windows" />
      <i className="fb-lua-light fb-lua-light--lander" />
      <i className="fb-lua-light fb-lua-light--hatch" />
      <i className="fb-lua-light fb-lua-light--base" />
    </>
  );
}
