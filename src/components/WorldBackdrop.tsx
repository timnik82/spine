import type { CSSProperties } from 'react';
import { cn } from '@/lib/utils';
import type { World } from '@/data/worlds';
import { worldScenes } from '@/components/worlds';

/** The scenery behind the football player. Purely decorative. */
export function WorldBackdrop({ world }: { world: World }) {
  const crop = { objectPosition: `${world.focusX}% ${world.focusY ?? 100}%` };

  const Scene = worldScenes[world.id];

  return (
    <div
      className={cn('fb-world', world.floor && 'fb-world--floor')}
      data-world={world.id}
      aria-hidden="true"
    >
      <div className="fb-scenery">
        <img src={world.image} alt="" className="fb-cover" style={crop} />
        {world.layers?.map((layer) => (
          <img
            key={layer.src}
            src={layer.src}
            alt=""
            className={cn('fb-cover', layer.motion)}
            style={crop}
          />
        ))}
        {Scene && (
          // The same box the cropped picture fills, so that a scene can place
          // things in per cent of the picture.
          <div
            className="fb-picture"
            style={{ '--fb-focus-x': world.focusX / 100 } as CSSProperties}
          >
            <Scene />
          </div>
        )}
        {world.fog && (
          <>
            <i className="fb-fog" />
            <i className="fb-fog fb-fog--low" />
          </>
        )}
        {world.birds && (
          <svg className="fb-birds" viewBox="0 0 120 50">
            <path d="M10,20 q6,-8 11,0 q5,-8 11,-1 M46,10 q5,-7 9,0 q4,-7 9,-1 M74,28 q6,-8 11,0 q5,-8 11,-1 M40,38 q4,-6 8,0 q4,-6 8,-1" />
          </svg>
        )}
      </div>
      {world.floor && (
        <div
          className="fb-floor"
          style={{ backgroundImage: `url(${world.floor})` }}
        />
      )}
    </div>
  );
}
