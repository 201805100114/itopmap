import TileLayer from 'ol/layer/Tile';
import TileArcGISRest from 'ol/source/TileArcGISRest';
import BingMaps from 'ol/source/BingMaps';
import TileJSON from 'ol/source/TileJSON';
import XYZ from 'ol/source/XYZ';
import { getMaptilerKey, getBingKey } from '@/utils/mapApiKeys';

import type { BaseLayer } from '@/types/map/index';

function createTileLayer(source: TileArcGISRest | BingMaps | TileJSON | XYZ, isVisible: boolean): BaseLayer {
    return {
        layer: new TileLayer({
            source: source,
            visible: isVisible
        }),
        visible: isVisible
    };
}

export const baseLayers = [
        new TileLayer({
            visible: false,
            source: new TileArcGISRest({
                crossOrigin: 'anonymous',
                projection: 'EPSG:4326',
                url: 'https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer'
            })
        }),
        new TileLayer({
            source: new BingMaps({
                key: getBingKey(),
                imagerySet: 'RoadOnDemand',
            }),
            visible: false,
        }),
        new TileLayer({
            source: new TileJSON({
                url: `https://api.maptiler.com/maps/basic-v2/tiles.json?key=${getMaptilerKey()}`,
                tileSize: 512,
            }),
            visible: true,
        }),
        new TileLayer({
            visible: false,
            source: new XYZ({
                projection: 'EPSG:4326',
                crossOrigin: 'anonymous',
                url: 'https://mt0.google.com/vt/lyrs=s&hl=en&x={x}&y={y}&z={z}'
            })
        }),
];
