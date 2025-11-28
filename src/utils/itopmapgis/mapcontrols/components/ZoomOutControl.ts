import BaseControl from "./BaseControl";
// types
import type { ControlOptions } from '@/types/map/index';
/**
 *对应主地图左侧的缩小按钮
 */
export default class ZoomOutControl extends BaseControl {
    constructor(buttonElement: HTMLElement, options: ControlOptions = {}) {
        super(buttonElement, 'zoom-out', options);
    }
}