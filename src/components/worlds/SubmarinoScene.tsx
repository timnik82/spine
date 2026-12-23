import './submarino.css';

const img = (name: string) => `/worlds/submarino-${name}.webp`;

/** The submarine salon: a squid adrift behind the glass, lamps and reflections. */
export function SubmarinoScene() {
  return (
    <>
      <img src={img('mesa')} alt="" className="fb-submarino-table" />

      <div className="fb-submarino-window">
        <div className="fb-submarino-water">
          <img src={img('agua')} alt="" className="fb-submarino-behind" />
          <img src={img('raios-1')} alt="" className="fb-submarino-ray fb-submarino-ray--1" />
          <img src={img('raios-2')} alt="" className="fb-submarino-ray fb-submarino-ray--2" />
          <img src={img('bolhas')} alt="" className="fb-submarino-bubbles fb-submarino-bubbles--2" />
          <div className="fb-submarino-squid">
            <img src={img('tentaculos-3')} alt="" className="fb-submarino-arms--3" />
            <img src={img('tentaculos-2')} alt="" className="fb-submarino-arms--2" />
            <img src={img('tentaculos-1')} alt="" className="fb-submarino-arms--1" />
            <img src={img('corpo')} alt="" className="fb-submarino-body" />
          </div>
          <img src={img('bolhas')} alt="" className="fb-submarino-bubbles fb-submarino-bubbles--1" />
        </div>
      </div>

      <i className="fb-submarino-lamp fb-submarino-lamp--1" />
      <i className="fb-submarino-lamp fb-submarino-lamp--2" />

      <img src={img('reflexo-1')} alt="" className="fb-submarino-glint fb-submarino-glint--1" />
      <img src={img('reflexo-2')} alt="" className="fb-submarino-glint fb-submarino-glint--2" />
      <img src={img('reflexo-3')} alt="" className="fb-submarino-glint fb-submarino-glint--wall" />
    </>
  );
}
