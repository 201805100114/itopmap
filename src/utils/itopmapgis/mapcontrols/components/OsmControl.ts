import BaseControl from "./BaseControl";
// types
import type { ControlOptions } from '@/types/map/index';
/**
 *对应主地图底部左侧的"osm图层选择"按钮
 */
export default class OsmControl extends BaseControl {
    constructor(buttonElement: HTMLElement, options: ControlOptions = {}) {
        super(buttonElement, 'osm', options);
    }
}