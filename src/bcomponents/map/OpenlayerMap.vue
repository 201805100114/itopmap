<script lang="ts">
import {
    ref,
    defineComponent,
    onMounted,
    watch,
    onUnmounted,
    nextTick,
} from 'vue';
import { debounce } from 'lodash-es';

import 'ol/ol.css';
import {
    Map,
    View
} from 'ol';

import {
    defaults as defaultControls
} from 'ol/control';
import {
    useCustomizerStore
} from '@/stores/customizer';

import {
    baseLayers
} from '@/data/baseLayers';

import type { ButtonValue } from '@/types/map/index';

export default defineComponent({
    setup(props, context) {
        const customizer = useCustomizerStore();

        const mapContain = ref < ButtonValue | null > (null);

        let clientHeight = 0;
        const updateClientHeight = () => {
            const headerHeight = 64;
            const footerHeight = 48;
            // 添加 2px 的误差补偿
            clientHeight = window.innerHeight - headerHeight - footerHeight - 2; 
        };

        window.onresize = () => {
            updateClientHeight();
        };
        updateClientHeight();
        //

        // openlayers地图对象
        const map = ref<Map | null>(null);

        const sidebarDebounce = debounce(() => {
            nextTick(() => {
                map.value?.updateSize();
                map.value?.render();
            });
        }, 200);

        watch(() => customizer.mini_sidebar, () => {
            sidebarDebounce();
        });

        onMounted(() => {
            if (mapContain.value !== null) {
                map.value = new Map({
                    target: mapContain.value.$el as HTMLElement,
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
            sidebarDebounce.cancel();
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
<v-card ref="mapContain" width="100%" :height="clientHeight" class="openlayermap">
</v-card>
</template>
<style lang="scss" scoped>
.openlayermap {
    position: absolute;
    top: 0;        // 确保贴顶
    bottom: 0;     // 确保贴底
    height:  calc(100vh - 110px) !important; // 强制高度
}
</style>
