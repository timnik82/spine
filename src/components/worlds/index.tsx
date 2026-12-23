import type { ComponentType } from 'react';

/**
 * What moves inside a picture. A scene is placed in per cent of the whole
 * picture, whatever part of it the screen happens to show.
 */
export const worldScenes: Readonly<Record<string, ComponentType | undefined>> =
  {};
