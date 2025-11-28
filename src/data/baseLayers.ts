// baseLayers.ts
import TileLayer from 'ol/layer/Tile';
import TileArcGISRest from 'ol/source/TileArcGISRest';
import BingMaps from 'ol/source/BingMaps';
import TileJSON from 'ol/source/TileJSON';
import XYZ from 'ol/source/XYZ';
import Stamen from 'ol/source/Stamen';

// types
import type { BaseLayer } from '@/types/map/index';

// 辅助函数，用于创建具有默认设置的 TileLayer
function createTileLayer(source: TileArcGISRest | BingMaps | TileJSON | XYZ | Stamen, isVisible: boolean): BaseLayer {
    return {
        layer: new TileLayer({
            source: source,
            visible: isVisible
        }),
        visible: isVisible
    };
}

// 定义 baseLayers 数组并导出
export const baseLayers = [
        // esri-satellite 底图
        new TileLayer({
            visible: false,
            source: new TileArcGISRest({
                crossOrigin: 'anonymous',
                projection: 'EPSG:4326',
                url: 'https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer'
            })
        }),
        //  BingMaps底图
        new TileLayer({
            source: new BingMaps({
                key: 'Ap6C9v07RcZwF0c2xvFpgd6XPXzy6Azh_xLIGzzC-u7thP3C7vuRKB0-rNNXN_4M',
                imagerySet: 'RoadOnDemand',
                // use maxZoom 19 to see stretched tiles instead of the BingMaps
                // "no photos at this zoom level" tiles
                // maxZoom: 19
            }),
            visible: false,
        }),
        // opensteetmap底图
        new TileLayer({
            source: new TileJSON({
                url: `https://api.maptiler.com/maps/basic-v2/tiles.json?key=Cu3bL37pjXVABGgRSQIg`, // source URL
                tileSize: 512,
            }),
            visible: true,
        }),
        // google 栅格无标注 底图
        new TileLayer({
            visible: false,
            source: new XYZ({
                projection: 'EPSG:4326',
                crossOrigin: 'anonymous',
                url: 'https://mt0.google.com/vt/lyrs=s&hl=en&x={x}&y={y}&z={z}' // 无标注地图
            })
        }),
        // stamen 底图
        new TileLayer({
            visible: false,
            source: new Stamen({
                layer: 'toner'
            })
        }),
];