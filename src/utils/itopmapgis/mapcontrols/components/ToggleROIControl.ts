import BaseControl from "./BaseControl";
// types
import type { ControlOptions } from '@/types/map/index';
/**
 *对应主地图顶部中央的"开启/关闭ROI"按钮
 */
export default class ToggleROIControl extends BaseControl {
    constructor(buttonElement: HTMLElement, options: ControlOptions = {}) {
        super(buttonElement, 'toggle-roi', options);
    }
}