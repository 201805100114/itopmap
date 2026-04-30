<script lang="ts">
import {
    defineComponent,
    onMounted,
    onUnmounted,
    ref,
    watch
} from "vue";
import {
    Map,
    View
} from "ol";
import TileLayer from "ol/layer/Tile";
import {
    getRenderPixel
} from "ol/render";
import {
    fromLonLat,
} from "ol/proj";
import {
    defaults as defaultControls
} from "ol/control";
import * as olProj from 'ol/proj';
import 'ol/ol.css';
// 导入所有专题案例geoserver连接的配置
import {
    allUnitMapSourceInfo
} from "./swipMapConfig";
import { mapApi } from '@/api';
// 加载影像的逻辑
import {
    setSource
} from './SwipMapOperation'

import type {
    ButtonValue
} from '@/types/map/index';
import {
    debounce
} from 'lodash-es';
import { useMapLayout } from '@/utils/mapLayout';
import { ZoomInIcon, ZoomOutIcon } from 'vue-tabler-icons';
import CoordinateLocatePanel from '@/bcomponents/map/CoordinateLocatePanel.vue';

export default defineComponent({
    name: "SwipMap",
    props: {
        mapIdentifiers: {
            type: String,
            required: true,
        },
    },
    setup(props) {
        const mapContainer = ref<HTMLDivElement | null>(null);
        const mapContain = ref<ButtonValue | null>(null);
        const locateMap = ref<any | null>(null);
        const { clientHeight, watchLayout } = useMapLayout();

        const debouncedRender = debounce(() => {
            locateMap.value?.render?.();
        }, 50);

        let swipeRaf = 0;
        const scheduleSwipeRender = () => {
            if (swipeRaf) return;
            swipeRaf = requestAnimationFrame(() => {
                swipeRaf = 0;
                locateMap.value?.render?.();
            });
        };

        const swipeValue = ref(50);
        const swipeListener = () => {
            requestAnimationFrame(() => {
                debouncedRender();
            });
        };
        const handleSwipeChange = (value: number) => {
            swipeValue.value = value;
            scheduleSwipeRender();
        };

        // 添加节流式更新
        let lastUpdate = 0;
        const optimizedSwipeListener = () => {
            const now = Date.now();
            if (now - lastUpdate > 30) { // 限制30ms更新一次
                lastUpdate = now;
                locateMap.value?.render?.();
            }
            debouncedRender(); // 确保最后一次更新
        };

        const handleZoomIn = () => {
            const view = locateMap.value?.getView?.();
            const currentZoom = view?.getZoom?.();
            if (currentZoom !== undefined) {
                view?.animate({ zoom: currentZoom + 1, duration: 300 });
            }
        };

        const handleZoomOut = () => {
            const view = locateMap.value?.getView?.();
            const currentZoom = view?.getZoom?.();
            if (currentZoom !== undefined) {
                view?.animate({ zoom: currentZoom - 1, duration: 300 });
            }
        };

        const mapSources = ref<Record<string, any> | null>(null);

        const loadMapSources = async () => {
            if (mapSources.value) return mapSources.value;
            try {
                const res: any = await mapApi.getMapSources();
                if (res?.data) {
                    mapSources.value = res.data;
                } else {
                    mapSources.value = res || null;
                }
            } catch (error) {
                console.warn('Failed to load map sources from backend, fallback to local config.', error);
                mapSources.value = allUnitMapSourceInfo;
            }
            return mapSources.value;
        };


        let map: any;
        // 根据路由获取对应专题地图的配置
        const getMapInfo = async (mapId: string) => {
            if (!mapId) {
                console.error('Invalid route, map identifier not found.');
                return;
            }
            const sources = await loadMapSources();
            const mapInfo = sources ? sources[mapId] : undefined;
            if (!mapInfo) {
                console.error('Invalid map identifier, map information not found.');
                return;
            }
            return {
                leftLayerSourceName: mapInfo.leftLayerSourceName,
                rightLayerSourceName: mapInfo.rightLayerSourceName,
                displayExtent: mapInfo.displayExtent,
            };
        };
        // 添加重试状态管理
        const retryCount = ref(0);
        const MAX_RETRIES = 5;
        const setMap = async () => {
            // 当用户在案例间切换需要清空上一个map对象
            if (map) {
                map.getLayers().forEach(layer => layer.dispose());
                map.setTarget(null);
                map.dispose();
                map = null;
                locateMap.value = null;
            }
            try {
                const mapInfo = await getMapInfo(props.mapIdentifiers);
                if (mapInfo) {
                    const zoom = 4;
                    const maxZoom = 22;
                    // 同时加载左右图层
                    const [leftLayerSource, rightLayerSource] = await Promise.all([
                        setSource(mapInfo.leftLayerSourceName),
                        setSource(mapInfo.rightLayerSourceName)
                    ]);
                    // 创建滑块左右图层
                    const leftLayer = new TileLayer({
                        source: leftLayerSource
                    });
                    const rightLayer = new TileLayer({
                        source: rightLayerSource,
                    });
                    const handleLayerError = () => {
                        if (retryCount.value < MAX_RETRIES) {
                            retryCount.value++;
                            setTimeout(setMap, 2000 * retryCount.value);
                        } else {
                            console.error('Maximum retries reached');
                        }
                    };

                    leftLayerSource.on('error', handleLayerError);
                    rightLayerSource.on('error', handleLayerError);
                    let extent = mapInfo.displayExtent
                    let center = [(extent[0] + extent[2]) / 2, (extent[1] + extent[3]) / 2]
                    let mapContainElement;
                    if (mapContain.value !== null) {
                        mapContainElement = mapContain.value.$el;
                    }
                    map = new Map({
                        target: mapContainElement,
                        controls: defaultControls({
                            attribution: false,
                            zoom: false,
                            rotate: false
                        }),
                        layers: [leftLayer, rightLayer],
                        view: new View({
                            center: fromLonLat(center),
                            extent: olProj.transformExtent(extent, "EPSG:4326", "EPSG:3857"),
                            zoom: zoom,
                            maxZoom: maxZoom,
                        }),
                    });
                    locateMap.value = map;
                    // 实现滑块滑动地图更新的效果
                    rightLayer.on("prerender", (event) => {
                        const ctx: any = event.context;
                        const mapSize: any = map!.getSize();
                        const width = mapSize[0] * (swipeValue.value / 100);
                        const tl = getRenderPixel(event, [width, 0]);
                        const tr = getRenderPixel(event, [mapSize[0], 0]);
                        const bl = getRenderPixel(event, [width, mapSize[1]]);
                        const br = getRenderPixel(event, mapSize);

                        ctx.save();
                        ctx.beginPath();
                        ctx.moveTo(tl[0], tl[1]);
                        ctx.lineTo(bl[0], bl[1]);
                        ctx.lineTo(br[0], br[1]);
                        ctx.lineTo(tr[0], tr[1]);
                        ctx.closePath();
                        ctx.clip();
                    });

                    rightLayer.on("postrender", (event) => {
                        const ctx: any = event.context;
                        ctx.restore();
                    });
                    map!.render()
                }
            } catch (error) {
                console.error('Error occurred while setting map:', error);
            }

        };
        let stopLayoutWatch: (() => void) | null = null;
        onMounted(async () => {
            await setMap();
            stopLayoutWatch = watchLayout(() => {
                if (locateMap.value) {
                    locateMap.value.updateSize();
                    debouncedRender();
                }
            });
        });
        onUnmounted(() => {
            if (map) {
                map.setTarget(null);
                map.dispose();
                map = null;
            }
            locateMap.value = null;
            if (stopLayoutWatch) {
                stopLayoutWatch();
                stopLayoutWatch = null;
            }
        });
        watch(() => props.mapIdentifiers, () => {
            setMap();
        });
        // layout changes are handled by useMapLayout

        const renderMap = () => {
            locateMap.value?.render?.();
        }
        return {
            mapContainer,
            swipeValue,
            mapContain,
            locateMap,
            swipeListener: optimizedSwipeListener,
            handleSwipeChange,
            clientHeight,
            renderMap,
            handleZoomIn,
            handleZoomOut
        };
    },
    components: {
        CoordinateLocatePanel,
        ZoomInIcon,
        ZoomOutIcon
    }
});
</script>

<template>
    <v-row>
        <v-col cols="12">
            <v-slider
                class="swipe-slider"
                :model-value="swipeValue"
                min="0"
                max="100"
                step="1"
                hide-details
                density="compact"
                @update:modelValue="handleSwipeChange"
                @end="renderMap"
            ></v-slider>
        </v-col>
    </v-row>
    <div class="example-map-wrapper" :style="{ height: `${clientHeight}px` }">
        <v-card ref="mapContain" width="100%" :height="clientHeight" class="example-map"></v-card>
        <CoordinateLocatePanel :map-instance="locateMap" desktop-top="16px" mobile-top="16px" />
        <v-sheet class="example-zoom-controls d-flex flex-column gap-2" color="rgba(0,0,0,0)">
            <v-btn class="text-secondary" color="lightsecondary" rounded="sm" variant="flat" size="middle"
                @click="handleZoomIn">
                <v-tooltip activator="parent" text="放大" location="right" />
                <ZoomInIcon size="30" />
            </v-btn>
            <v-btn class="text-secondary" color="lightsecondary" rounded="sm" variant="flat" size="middle"
                @click="handleZoomOut">
                <v-tooltip activator="parent" text="缩小" location="right" />
                <ZoomOutIcon size="30" />
            </v-btn>
        </v-sheet>
    </div>
</template>

<style scoped>
.example-map {
    position: relative;
    top: 0;
    bottom: 0;
    height: calc(100vh - 135px) !important;
}

.example-map-wrapper {
    position: relative;
    width: 100%;
}

.swipe-slider {
    position: relative;
    z-index: 20;
}

.example-zoom-controls {
    position: absolute;
    top: 16px;
    left: 16px;
    z-index: 10;
}

.container {
    height: calc(100vh - 120px);
    display: flex;
    flex-direction: column;
}

.example-loader {
    position: absolute;
    inset: 0;
    z-index: 30;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(246, 248, 251, 0.92);
    backdrop-filter: blur(2px);
}

.example-loader__card {
    width: min(420px, calc(100% - 48px));
    padding: 18px 20px;
    border-radius: 12px;
    background: #ffffff;
    box-shadow: 0 12px 32px rgba(35, 56, 88, 0.15);
}

.example-loader__title {
    margin: 0 0 10px;
    color: #233858;
    font-size: 14px;
    font-weight: 600;
}

.example-loader__track {
    width: 100%;
    height: 8px;
    border-radius: 999px;
    background: #e6edf8;
    overflow: hidden;
}

.example-loader__bar {
    height: 100%;
    width: 0;
    border-radius: 999px;
    background: linear-gradient(90deg, #2c7be5 0%, #1ea7fd 100%);
    transition: width 0.18s ease;
}

.example-loader__meta {
    margin-top: 8px;
    text-align: right;
    color: #4f6482;
    font-size: 12px;
}

.example-loader-fade-enter-active,
.example-loader-fade-leave-active {
    transition: opacity 0.35s ease;
}

.example-loader-fade-enter-from,
.example-loader-fade-leave-to {
    opacity: 0;
}
</style>

