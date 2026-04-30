import { defineStore } from 'pinia';
import TileLayer from 'ol/layer/Tile';
import TileArcGISRest from 'ol/source/TileArcGISRest';
import BingMaps from 'ol/source/BingMaps';
import TileJSON from 'ol/source/TileJSON';
import XYZ from 'ol/source/XYZ';
import Stamen from 'ol/source/Stamen';
import { getMaptilerKey, getBingKey } from '@/utils/mapApiKeys';

import type { BaseLayer,BaseLayerState } from '@/types/map/index';

export const baseLayerStore = defineStore({
    id: 'baselayer',

    state: (): BaseLayerState => ({
        baseLayers: [
            {
                layer: new TileLayer({
                    source: new TileArcGISRest({
                        crossOrigin: 'anonymous',
                        projection: 'EPSG:4326',
                        url: 'https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer'
                    })
                }),
                visible: false,
            },
            {
                layer: new TileLayer({
                    source: new BingMaps({
                        key: getBingKey(),
                        imagerySet: 'RoadOnDemand',
                    }),
                }),
                visible: false,
            },
            {
                layer: new TileLayer({
                    source: new TileJSON({
                        url: `https://api.maptiler.com/maps/basic-v2/tiles.json?key=${getMaptilerKey()}`,
                        tileSize: 512,
                    }),
                }),
                visible: true,
            },
            {
                layer: new TileLayer({
                    source: new XYZ({
                        projection: 'EPSG:4326',
                        crossOrigin: 'anonymous',
                        url: 'https://mt0.google.com/vt/lyrs=s&hl=en&x={x}&y={y}&z={z}'
                    })
                }),
                visible: false,
            },
            {
                layer: new TileLayer({
                    source: new Stamen({
                        layer: 'toner'
                    })
                }),
                visible: false,
            },
        ],
    }),

    getters: {
        getBaseLayers: (state: BaseLayerState) => state.baseLayers,
    },

    actions: {
        updateBaseLayers(updatedLayers: BaseLayer[]) {
            this.baseLayers = updatedLayers;
        },
    },
});
