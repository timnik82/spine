import './aurora.css';

const src = (name: string) => `/worlds/aurora-${name}.webp`;

/**
 * The still layers take the light of the aurora and of the lanterns out of the
 * picture; the moving ones put it back, brighter and never quite the same.
 */
export function AuroraScene() {
  return (
    <>
      <img alt="" src={src('ceu')} className="fb-aurora-layer fb-aurora-sky" />
      <img alt="" src={src('cortina-1')} className="fb-aurora-layer fb-aurora-curtain fb-aurora-left-1" />
      <img alt="" src={src('cortina-2')} className="fb-aurora-layer fb-aurora-curtain fb-aurora-left-2" />
      <img alt="" src={src('cortina-3')} className="fb-aurora-layer fb-aurora-curtain fb-aurora-right-1" />
      <img alt="" src={src('cortina-4')} className="fb-aurora-layer fb-aurora-curtain fb-aurora-right-2" />
      <img alt="" src={src('cordame')} className="fb-aurora-layer fb-aurora-rigging" />
      <img alt="" src={src('estrelas-1')} className="fb-aurora-layer fb-aurora-stars" />
      <img alt="" src={src('estrelas-2')} className="fb-aurora-layer fb-aurora-stars fb-aurora-stars-2" />

      <img alt="" src={src('navio')} className="fb-aurora-layer fb-aurora-ship" />
      <img alt="" src={src('luz-neve')} className="fb-aurora-layer fb-aurora-snowlight" />
      <img alt="" src={src('luz-a')} className="fb-aurora-layer fb-aurora-lamp-a" />
      <img alt="" src={src('luz-b')} className="fb-aurora-layer fb-aurora-lamp-b" />
      <img alt="" src={src('luz-c')} className="fb-aurora-layer fb-aurora-lamp-c" />

      {['far-1', 'far-2', 'near-1', 'near-2'].map((flakes) => (
        <img
          key={flakes}
          alt=""
          src={src('neve')}
          className={`fb-aurora-layer fb-aurora-flakes fb-aurora-${flakes}`}
        />
      ))}
    </>
  );
}
