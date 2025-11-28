import {
    Control,
} from 'ol/control';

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
        });

        this.buttonElement = buttonElement;
    }

    public getElement(): HTMLElement {
        return this.buttonElement;
    }
}  