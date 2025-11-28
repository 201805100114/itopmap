import BaseControl from "./BaseControl";
// types
import type { ControlOptions } from '@/types/map/index';
/**
 *对应主地图顶部中央的"提交订单"按钮
 */
export default class SubmitOrderControl extends BaseControl{
    constructor(buttonElement: HTMLElement, options: ControlOptions = {}) {
        super(buttonElement, 'submit-order', options);
    }
}