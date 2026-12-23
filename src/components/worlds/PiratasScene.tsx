import './piratas.css';

/** The galleon rides at anchor, its lanterns flicker and the sea laps. */
export function PiratasScene() {
  return (
    <>
      <img
        className="fb-piratas-cloud"
        src="/worlds/piratas-nuvens.webp"
        alt=""
      />
      <img
        className="fb-piratas-cloud"
        src="/worlds/piratas-nuvens.webp"
        alt=""
      />

      <i className="fb-piratas-lamps" />

      <div className="fb-piratas-ship">
        <img src="/worlds/piratas-navio.webp" alt="" />
        <i className="fb-piratas-lantern fb-piratas-lantern--1" />
        <i className="fb-piratas-lantern fb-piratas-lantern--2" />
        <i className="fb-piratas-lantern fb-piratas-lantern--3" />
        <i className="fb-piratas-cabin" />
      </div>

      {/* In front of the ship: the sky cut out with it would hide the haze. */}
      <img
        className="fb-piratas-haze"
        src="/worlds/piratas-bruma.webp"
        alt=""
      />
      <img
        className="fb-piratas-haze"
        src="/worlds/piratas-bruma.webp"
        alt=""
      />

      <img
        className="fb-piratas-glitter"
        src="/worlds/piratas-reflexo-1.webp"
        alt=""
      />
      <img
        className="fb-piratas-glitter"
        src="/worlds/piratas-reflexo-2.webp"
        alt=""
      />
      <img
        className="fb-piratas-wave"
        src="/worlds/piratas-espuma.webp"
        alt=""
      />
      <img
        className="fb-piratas-wave"
        src="/worlds/piratas-espuma.webp"
        alt=""
      />
    </>
  );
}
