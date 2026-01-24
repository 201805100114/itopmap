/// <reference types="vite/client" />

declare interface Window {
  __eventBus?: {
    on<T = unknown>(event: string, handler: (payload: T) => void): void;
    once<T = unknown>(event: string, handler: (payload: T) => void): void;
    off<T = unknown>(event: string, handler: (payload: T) => void): void;
    emit<T = unknown>(event: string, payload?: T): void;
  };
  __itopmap__?: {
    setMap(map: import('ol').Map | null): void;
    getMap(): import('ol').Map | null;
    on<T = unknown>(event: string, handler: (payload: T) => void): void;
    once<T = unknown>(event: string, handler: (payload: T) => void): void;
    off<T = unknown>(event: string, handler: (payload: T) => void): void;
    emit<T = unknown>(event: string, payload?: T): void;
  };
}
