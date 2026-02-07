<script lang="ts">
import {
    ref,
    defineComponent,
    onMounted,
    onUnmounted
} from 'vue';
import { useMapLayout } from '@/utils/mapLayout';

import 'ol/ol.css';
import {
    Map,
    View
} from 'ol';

import {
    defaults as defaultControls
} from 'ol/control';

import {
    baseLayers
} from '@/data/baseLayers';
import { initGlobalMapHub } from '@/utils/mapHub';


export default defineComponent({
    setup(props, context) {
        const mapHub = initGlobalMapHub();

        const mapContain = ref<HTMLElement | null>(null);
        const { clientHeight, watchLayout } = useMapLayout();

        // openlayers地图对象
        const map = ref<Map | null>(null);

        const handleZoomIn = () => {
            const view = map.value?.getView();
            const currentZoom = view?.getZoom();
            if (currentZoom !== undefined) {
                view?.animate({
                    zoom: currentZoom + 1,
                    duration: 300
                });
            }
        };

        const handleZoomOut = () => {
            const view = map.value?.getView();
            const currentZoom = view?.getZoom();
            if (currentZoom !== undefined) {
                view?.animate({
                    zoom: currentZoom - 1,
                    duration: 300
                });
            }
        };

        const handleBaseLayerToggle = (payload?: { index?: number; source?: string }) => {
            if (!payload) return;

            let targetIndex = payload.index;
            if (typeof targetIndex !== 'number' && payload.source) {
                const sourceIndexMap: Record<string, number> = {
                    esri: 0,
                    bingmaps: 1,
                    osm: 2
                };
                targetIndex = sourceIndexMap[payload.source];
            }

            if (typeof targetIndex !== 'number') return;

            baseLayers.forEach((layer, index) => {
                layer.setVisible(index === targetIndex);
            });
        };

        let stopLayoutWatch: (() => void) | null = null;

        onMounted(() => {
            if (mapContain.value !== null) {
                map.value = new Map({
                    target: mapContain.value,
                    controls: defaultControls({
                        attribution: false,
                        zoom: false,
                        rotate: false
                    }),
                    layers: [...baseLayers],
                    view: new View({
                        center: [0, 0],
                        zoom: 2,
                    }),
                });
                mapHub.setMap(map.value);
                mapHub.emit('地图:初始化', map.value);
                mapHub.on('地图:放大', handleZoomIn);
                mapHub.on('地图:缩小', handleZoomOut);
                mapHub.on('底图:切换', handleBaseLayerToggle);
                stopLayoutWatch = watchLayout(() => {
                    map.value?.updateSize();
                    map.value?.render();
                });
            } else {
                // handle the case where mapContainer.value is null
            }
            context.emit('mapInitialized', map);
        });
        
        onUnmounted(() => {
            if (map.value) {
                map.value.dispose();
                map.value = null;
            }
            mapHub.off('地图:放大', handleZoomIn);
            mapHub.off('地图:缩小', handleZoomOut);
            mapHub.off('底图:切换', handleBaseLayerToggle);
            mapHub.setMap(null);
            if (stopLayoutWatch) {
                stopLayoutWatch();
                stopLayoutWatch = null;
            }
        });

        return {
            baseLayers,
            mapContain,
            clientHeight,
            map
        };
    },
    emits: ['mapInitialized'],
});
</script>

<template>
<div ref="mapContain" class="openlayermap" :style="{ width: '100%', height: `${clientHeight}px` }"></div>
</template>
<style lang="scss" scoped>
.openlayermap {
    position: absolute;
    top: 0;        // 确保贴顶
    bottom: 0;     // 确保贴底
    height:  calc(100vh - 110px) !important; // 强制高度
    border-radius: var(--v-border-radius-root);
    overflow: hidden;
}

.openlayermap :deep(.ol-viewport),
.openlayermap :deep(.ol-viewport canvas) {
    border-radius: inherit;
}
</style>
