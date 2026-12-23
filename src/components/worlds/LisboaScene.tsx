import './lisboa.css';

const src = (name: string) => `/worlds/lisboa-${name}.webp`;

/**
 * Dusk on the hill: two still layers turn the street lamp's wall and the wet
 * stones down, and the moving ones let the light come and go on them.
 */
export function LisboaScene() {
  return (
    <>
      <span className="fb-lisboa-layer fb-lisboa-birds">
        <img alt="" src="/worlds/lisboa-aves.svg" className="fb-lisboa-wings" />
      </span>

      <img alt="" src={src('parede')} className="fb-lisboa-layer fb-lisboa-wall" />
      <img alt="" src={src('candeeiro')} className="fb-lisboa-layer fb-lisboa-wall fb-lisboa-lamp" />
      <img alt="" src={src('fundo')} className="fb-lisboa-layer fb-lisboa-far" />
      <img alt="" src={src('nevoa')} className="fb-lisboa-layer fb-lisboa-mist" />

      <img alt="" src={src('janela-a')} className="fb-lisboa-layer fb-lisboa-window-a" />
      <img alt="" src={src('janela-b')} className="fb-lisboa-layer fb-lisboa-window-b" />
      <img alt="" src={src('janela-c')} className="fb-lisboa-layer fb-lisboa-window-c" />

      <img alt="" src={src('cabine')} className="fb-lisboa-layer fb-lisboa-cabin" />
      <img alt="" src={src('farol')} className="fb-lisboa-layer fb-lisboa-headlight" />

      <img alt="" src={src('calcada')} className="fb-lisboa-layer fb-lisboa-stones" />
      <img alt="" src={src('brilho-longe-1')} className="fb-lisboa-layer fb-lisboa-glint-far fb-lisboa-glint-1" />
      <img alt="" src={src('brilho-longe-2')} className="fb-lisboa-layer fb-lisboa-glint-far fb-lisboa-glint-2" />
      <img alt="" src={src('brilho-perto-1')} className="fb-lisboa-layer fb-lisboa-glint-near fb-lisboa-glint-3" />
      <img alt="" src={src('brilho-perto-2')} className="fb-lisboa-layer fb-lisboa-glint-near fb-lisboa-glint-4" />
    </>
  );
}
