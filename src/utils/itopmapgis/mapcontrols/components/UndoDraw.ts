import BaseControl from "./BaseControl";
// types
import type { ControlOptions } from '@/types/map/index';
/**
 *对应主地图左侧的"撤销绘制"按钮 
 */
export default class UndoDraw extends BaseControl {
    constructor(buttonElement: HTMLElement, options: ControlOptions = {}) {
        super(buttonElement, 'undo-drawing', options);
    }
}