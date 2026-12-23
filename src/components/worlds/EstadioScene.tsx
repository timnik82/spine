import './estadio.css';

const src = (name: string) => `/worlds/estadio-${name}.webp`;

/**
 * A match night: the still layers switch off part of the crowd's phones and
 * wipe the net off the picture; the moving ones bring both back alive.
 */
export function EstadioScene() {
  return (
    <>
      <img alt="" src={src('apagado')} className="fb-estadio-layer fb-estadio-stands" />
      <img alt="" src={src('luzes-1')} className="fb-estadio-layer fb-estadio-stands fb-estadio-phones-1" />
      <img alt="" src={src('luzes-2')} className="fb-estadio-layer fb-estadio-stands fb-estadio-phones-2" />
      <img alt="" src={src('luzes-3')} className="fb-estadio-layer fb-estadio-stands fb-estadio-phones-3" />

      <i className="fb-estadio-layer fb-estadio-flash fb-estadio-flash-1" />
      <i className="fb-estadio-layer fb-estadio-flash fb-estadio-flash-2" />
      <i className="fb-estadio-layer fb-estadio-flash fb-estadio-flash-3" />

      <img alt="" src={src('farol-1')} className="fb-estadio-layer fb-estadio-lights-1" />
      <img alt="" src={src('farol-2')} className="fb-estadio-layer fb-estadio-lights-2" />
      <img alt="" src={src('nevoa')} className="fb-estadio-layer fb-estadio-mist-1" />
      <img alt="" src={src('nevoa')} className="fb-estadio-layer fb-estadio-mist-2" />

      <img alt="" src={src('rede-fundo')} className="fb-estadio-layer fb-estadio-net" />
      <img alt="" src={src('rede-1')} className="fb-estadio-layer fb-estadio-net fb-estadio-net-1" />
      <img alt="" src={src('rede-2')} className="fb-estadio-layer fb-estadio-net fb-estadio-net-2" />

      <img alt="" src={src('chuvisco')} className="fb-estadio-layer fb-estadio-rain fb-estadio-rain-1" />
      <img alt="" src={src('chuvisco')} className="fb-estadio-layer fb-estadio-rain fb-estadio-rain-2" />
    </>
  );
}
