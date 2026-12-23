import './selva.css';

/** The waterfall falls, the light shifts, a vine sways and leaves come down. */
export function SelvaScene() {
  return (
    <>
      <i className="fb-selva-ray fb-selva-ray--1">
        <img src="/worlds/selva-raios.webp" alt="" />
      </i>
      <i className="fb-selva-ray fb-selva-ray--2">
        <img src="/worlds/selva-raios.webp" alt="" />
      </i>

      {/* Still water without the vine, the falling water, then the banks and
          ledges it has to stay behind. */}
      <img className="fb-selva-bank" src="/worlds/selva-queda.webp" alt="" />
      <div className="fb-selva-fall">
        <img src="/worlds/selva-agua-1.webp" alt="" />
        <img src="/worlds/selva-agua-2.webp" alt="" />
      </div>
      <img className="fb-selva-bank" src="/worlds/selva-margem.webp" alt="" />

      <img className="fb-selva-mist" src="/worlds/selva-nevoa.webp" alt="" />
      <img className="fb-selva-mist" src="/worlds/selva-nevoa.webp" alt="" />
      <img className="fb-selva-mist" src="/worlds/selva-nevoa.webp" alt="" />
      <img className="fb-selva-vine" src="/worlds/selva-liana.webp" alt="" />

      <i className="fb-selva-dust fb-selva-dust--1" />
      <i className="fb-selva-dust fb-selva-dust--2" />

      <img className="fb-selva-leaf" src="/worlds/selva-folha.webp" alt="" />
      <img className="fb-selva-leaf" src="/worlds/selva-folha.webp" alt="" />
      <img className="fb-selva-leaf" src="/worlds/selva-folha.webp" alt="" />
    </>
  );
}
