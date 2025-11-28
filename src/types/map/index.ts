export interface ControlOptions {
    target ? : HTMLElement;
}
export interface ButtonValue {
    $el: HTMLElement;
}
// 定义底图图层类型
export interface BaseLayer {
    layer: any;
    visible: boolean;  // 这是必需的属性
    source?: any;  // 可选属性
}
// 定义底图图层的状态结构
export interface BaseLayerState {
    baseLayers: BaseLayer[];
}
export interface Params {
    VERSION: string;
    LAYER: string;
    STYLE: string;
    TILEMATRIX: string[];
    TILEMATRIXSET: string;
    SERVICE: string;
    FORMAT: string;
    [key: string]: string | string[];
}
export interface Feature {
    type: string;
    properties: object;
    geometry: {
      type: string;
      coordinates: number[][][];
      realcoordinates: string;
    };
}
export interface GeoJSONState {
    testGeojsonArray: Feature[];
}