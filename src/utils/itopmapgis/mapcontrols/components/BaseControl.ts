import {
    Control,
} from 'ol/control';
import { initGlobalMapHub } from '@/utils/mapHub';

// types
import type { ControlOptions } from '@/types/map/index';

// 参考：https://openlayers.org/en/latest/examples/custom-controls.html
/**
 *对应主地图右上角的基础控制按钮类
 */
export default class BaseControl extends Control{
    public buttonElement: HTMLElement;

    constructor(buttonElement: HTMLElement, event: string, options: ControlOptions = {}) {
        super({
            element: buttonElement,
            target: options.target,
        });

        buttonElement.addEventListener('click', () => {
            buttonElement.dispatchEvent(new CustomEvent(event));
            const busEvent = BUS_EVENT_MAP[event];
            if (busEvent) {
                const hub = initGlobalMapHub();
                const payload = busEvent.payload ? busEvent.payload() : undefined;
                hub.emit(busEvent.name, payload);
            }
        });

        this.buttonElement = buttonElement;
    }

    public getElement(): HTMLElement {
        return this.buttonElement;
    }
}  

const BUS_EVENT_MAP: Record<string, { name: string; payload?: () => unknown }> = {
    'zoom-in': { name: '地图:放大' },
    'zoom-out': { name: '地图:缩小' },
    'start-drawing': { name: '绘制:开始' },
    'undo-drawing': { name: '绘制:撤销' },
    'clear-drawing': { name: '绘制:清除' },
    'osm': { name: '底图:切换', payload: () => ({ source: 'osm' }) },
    'bingmaps': { name: '底图:切换', payload: () => ({ source: 'bingmaps' }) },
    'esri': { name: '底图:切换', payload: () => ({ source: 'esri' }) },
    'toggle-roi': { name: 'ROI:切换' },
    'submit-order': { name: '订单:提交' },
    'specialcases': { name: '专题:切换' },
};
