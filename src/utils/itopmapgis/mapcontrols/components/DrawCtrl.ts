import BaseControl from "./BaseControl";
// types
import type { ControlOptions } from '@/types/map/index';
/**
 *对应主地图左侧的"开始绘制"按钮
 */
export default class DrawCtrl extends BaseControl{
    constructor(buttonElement: HTMLElement, options: ControlOptions = {}) {
        super(buttonElement, 'start-drawing', options);
    }
}