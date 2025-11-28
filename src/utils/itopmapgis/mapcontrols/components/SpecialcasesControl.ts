import BaseControl from "./BaseControl";
// types
import type { ControlOptions } from '@/types/map/index';
/**
 *对应地图Roi卡片中"专题案例"按钮 
 */
export default class SpecialcasesControl extends BaseControl{
    constructor(buttonElement: HTMLElement, options: ControlOptions = {}) {
        super(buttonElement, 'specialcases', options);
    }
}