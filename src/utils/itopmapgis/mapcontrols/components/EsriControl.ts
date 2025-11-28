import BaseControl from "./BaseControl";
// types
import type { ControlOptions } from '@/types/map/index';
/**
 * 对应主地图底部左侧的"esri图层选择"按钮
 */
export default class EsriControl extends BaseControl {
    constructor(buttonElement: HTMLElement, options: ControlOptions = {}) {
        super(buttonElement, 'esri', options);
    }
}