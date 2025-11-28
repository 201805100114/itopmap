import { defineStore } from 'pinia';
import TileLayer from 'ol/layer/Tile';
import TileArcGISRest from 'ol/source/TileArcGISRest';
import BingMaps from 'ol/source/BingMaps';
import TileJSON from 'ol/source/TileJSON';
import XYZ from 'ol/source/XYZ';
import Stamen from 'ol/source/Stamen';

// types
import type { BaseLayer,BaseLayerState } from '@/types/map/index';

// 创建 Pinia store
export const baseLayerStore = defineStore({
    id: 'baselayer',

    state: (): BaseLayerState => ({
        baseLayers: [
            // esri-satellite 底图
            {
                layer: new TileLayer({
                    source: new TileArcGISRest({
                        crossOrigin: 'anonymous',
                        projection: 'EPSG:4326',
                        url: 'https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer'
                    })
                }),
                visible: false,  // 显式声明 visible 属性
            },
            // BingMaps底图
            {
                layer: new TileLayer({
                    source: new BingMaps({
                        key: 'Ap6C9v07RcZwF0c2xvFpgd6XPXzy6Azh_xLIGzzC-u7thP3C7vuRKB0-rNNXN_4M',
                        imagerySet: 'RoadOnDemand',
                    }),
                }),
                visible: false,  // 显式声明 visible 属性
            },
            // opensteetmap底图
            {
                layer: new TileLayer({
                    source: new TileJSON({
                        url: `https://api.maptiler.com/maps/basic-v2/tiles.json?key=Cu3bL37pjXVABGgRSQIg`, // source URL
                        tileSize: 512,
                    }),
                }),
                visible: true,  // 显式声明 visible 属性
            },
            // google 栅格无标注 底图
            {
                layer: new TileLayer({
                    source: new XYZ({
                        projection: 'EPSG:4326',
                        crossOrigin: 'anonymous',
                        url: 'https://mt0.google.com/vt/lyrs=s&hl=en&x={x}&y={y}&z={z}' // 无标注地图
                    })
                }),
                visible: false,  // 显式声明 visible 属性
            },
            // stamen 底图
            {
                layer: new TileLayer({
                    source: new Stamen({
                        layer: 'toner'
                    })
                }),
                visible: false,  // 显式声明 visible 属性
            },
        ],
    }),

    getters: {
        getBaseLayers: (state: BaseLayerState) => state.baseLayers,
    },

    actions: {
        // 更新底图图层数组的方法
        updateBaseLayers(updatedLayers: BaseLayer[]) {
            this.baseLayers = updatedLayers;
        },
    },
});
