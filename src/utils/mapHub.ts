import type { Map } from 'ol';
import { initGlobalEventBus } from './eventBus';

export interface MapHub {
  setMap(map: Map | null): void;
  getMap(): Map | null;
  on<T = unknown>(event: string, handler: (payload: T) => void): void;
  once<T = unknown>(event: string, handler: (payload: T) => void): void;
  off<T = unknown>(event: string, handler: (payload: T) => void): void;
  emit<T = unknown>(event: string, payload?: T): void;
}

const createMapHub = (): MapHub => {
  const bus = initGlobalEventBus();
  let mapRef: Map | null = null;

  return {
    setMap: (map) => {
      mapRef = map ?? null;
    },
    getMap: () => mapRef,
    on: bus.on,
    once: bus.once,
    off: bus.off,
    emit: bus.emit,
  };
};

export const initGlobalMapHub = (): MapHub => {
  if (typeof window === 'undefined') {
    return createMapHub();
  }

  if (!window.__itopmap__) {
    window.__itopmap__ = createMapHub();
  }

  return window.__itopmap__;
};
