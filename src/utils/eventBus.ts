export type EventBusHandler<T = unknown> = (payload: T) => void;

export interface EventBus {
  on<T = unknown>(event: string, handler: EventBusHandler<T>): void;
  once<T = unknown>(event: string, handler: EventBusHandler<T>): void;
  off<T = unknown>(event: string, handler: EventBusHandler<T>): void;
  emit<T = unknown>(event: string, payload?: T): void;
}

export const createEventBus = (): EventBus => {
  const target = new EventTarget();
  const handlerMap = new Map<string, Map<EventBusHandler, EventListener>>();

  const on: EventBus['on'] = (event, handler) => {
    const listener: EventListener = (e) => {
      handler((e as CustomEvent).detail);
    };

    let eventHandlers = handlerMap.get(event);
    if (!eventHandlers) {
      eventHandlers = new Map();
      handlerMap.set(event, eventHandlers);
    }

    eventHandlers.set(handler, listener);
    target.addEventListener(event, listener);
  };

  const off: EventBus['off'] = (event, handler) => {
    const eventHandlers = handlerMap.get(event);
    if (!eventHandlers) return;

    const listener = eventHandlers.get(handler);
    if (!listener) return;

    target.removeEventListener(event, listener);
    eventHandlers.delete(handler);

    if (eventHandlers.size === 0) {
      handlerMap.delete(event);
    }
  };

  const once: EventBus['once'] = (event, handler) => {
    const onceHandler: EventBusHandler = (payload) => {
      off(event, onceHandler);
      handler(payload);
    };
    on(event, onceHandler);
  };

  const emit: EventBus['emit'] = (event, payload) => {
    target.dispatchEvent(new CustomEvent(event, { detail: payload }));
  };

  return { on, once, off, emit };
};

export const initGlobalEventBus = (): EventBus => {
  if (typeof window === 'undefined') {
    return createEventBus();
  }

  if (!window.__eventBus) {
    window.__eventBus = createEventBus();
  }

  return window.__eventBus;
};
