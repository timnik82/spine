import type { ComponentType } from 'react';
import { AuroraScene } from './AuroraScene';
import { DinossaurosScene } from './DinossaurosScene';
import { EstadioScene } from './EstadioScene';
import { LisboaScene } from './LisboaScene';
import { LuaScene } from './LuaScene';
import { NaufragioScene } from './NaufragioScene';
import { PiratasScene } from './PiratasScene';
import { SelvaScene } from './SelvaScene';
import { SubmarinoScene } from './SubmarinoScene';

/**
 * What moves inside a picture. A scene is placed in per cent of the whole
 * picture, whatever part of it the screen happens to show.
 */
export const worldScenes: Readonly<Record<string, ComponentType | undefined>> =
  {
    aurora: AuroraScene,
    dinossauros: DinossaurosScene,
    estadio: EstadioScene,
    lisboa: LisboaScene,
    lua: LuaScene,
    naufragio: NaufragioScene,
    piratas: PiratasScene,
    selva: SelvaScene,
    submarino: SubmarinoScene,
  };
