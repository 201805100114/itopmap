<script lang="ts">
import { computed, defineComponent, onMounted, onUnmounted, ref, watch } from 'vue';
import { Feature } from 'ol';
import Point from 'ol/geom/Point';
import { fromLonLat } from 'ol/proj';
import { Vector as VectorLayer } from 'ol/layer';
import { Vector as VectorSource } from 'ol/source';
import { Circle as CircleStyle, Fill, Stroke, Style } from 'ol/style';
import { ChevronUpIcon, CurrentLocationIcon } from 'vue-tabler-icons';

const uiText = {
    title: '\u7ECF\u7EAC\u5EA6\u5B9A\u4F4D',
    longitude: '\u7ECF\u5EA6',
    latitude: '\u7EAC\u5EA6',
    locateButton: '\u5B9A\u4F4D\u5230\u5750\u6807',
    placeholderLongitude: '\u5982 116.397',
    placeholderLatitude: '\u5982 39.908',
    mapNotReady: '\u5730\u56FE\u5C1A\u672A\u52A0\u8F7D\u5B8C\u6210',
    emptySuffix: '\u4E0D\u80FD\u4E3A\u7A7A',
    invalidNumberSuffix: '\u5FC5\u987B\u662F\u6570\u5B57',
    rangePrefix: '\u8303\u56F4\u5E94\u4E3A',
    toConnector: '\u5230'
};

export default defineComponent({
    name: 'CoordinateLocatePanel',
    components: {
        CurrentLocationIcon,
        ChevronUpIcon
    },
    props: {
        mapInstance: {
            type: Object,
            default: null
        },
        desktopTop: {
            type: String,
            default: '65px'
        },
        mobileTop: {
            type: String,
            default: '72px'
        },
        desktopRight: {
            type: String,
            default: '16px'
        },
        mobileRight: {
            type: String,
            default: '12px'
        },
        desktopWidth: {
            type: String,
            default: '320px'
        },
        mobileWidth: {
            type: String,
            default: '280px'
        },
        narrowMobileWidth: {
            type: String,
            default: '248px'
        }
    },
    setup(props) {
        const locateLongitude = ref('');
        const locateLatitude = ref('');
        const locateError = ref('');
        const locatePanelExpanded = ref(true);
        const activeMap = ref<any | null>(null);

        const locateSource = new VectorSource();
        const locateLayer = new VectorLayer({
            source: locateSource,
            style: new Style({
                image: new CircleStyle({
                    radius: 7,
                    fill: new Fill({
                        color: 'rgba(230, 57, 70, 0.95)'
                    }),
                    stroke: new Stroke({
                        color: '#ffffff',
                        width: 2
                    })
                })
            }),
            zIndex: 30
        });

        const positionVars = computed(() => ({
            '--locate-top-desktop': props.desktopTop,
            '--locate-top-mobile': props.mobileTop,
            '--locate-right-desktop': props.desktopRight,
            '--locate-right-mobile': props.mobileRight,
            '--locate-width-desktop': props.desktopWidth,
            '--locate-width-mobile': props.mobileWidth,
            '--locate-width-mobile-narrow': props.narrowMobileWidth
        }));

        const updateLocatePanelStateForViewport = () => {
            if (typeof window === 'undefined') return;
            locatePanelExpanded.value = window.innerWidth >= 960;
        };

        const toggleLocatePanel = () => {
            locatePanelExpanded.value = !locatePanelExpanded.value;
        };

        const parseCoordinate = (value: string, min: number, max: number, label: string): number | null => {
            const trimmed = value.trim();
            if (!trimmed) {
                locateError.value = `${label}${uiText.emptySuffix}`;
                return null;
            }
            const parsed = Number(trimmed);
            if (!Number.isFinite(parsed)) {
                locateError.value = `${label}${uiText.invalidNumberSuffix}`;
                return null;
            }
            if (parsed < min || parsed > max) {
                locateError.value = `${label}${uiText.rangePrefix} ${min} ${uiText.toConnector} ${max}`;
                return null;
            }
            return parsed;
        };

        const locateToCoordinate = () => {
            const map = activeMap.value;
            if (!map) {
                locateError.value = uiText.mapNotReady;
                return;
            }

            const lon = parseCoordinate(locateLongitude.value, -180, 180, uiText.longitude);
            if (lon === null) return;
            const lat = parseCoordinate(locateLatitude.value, -90, 90, uiText.latitude);
            if (lat === null) return;

            locateError.value = '';
            const coordinate = fromLonLat([lon, lat]);
            locateSource.clear();
            locateSource.addFeature(new Feature({
                geometry: new Point(coordinate)
            }));

            const view = map.getView?.();
            const currentZoom = view?.getZoom?.() ?? 8;
            view?.animate({
                center: coordinate,
                zoom: Math.max(currentZoom, 12),
                duration: 500
            });
        };

        const detachLayerFromMap = (map: any | null) => {
            if (!map?.removeLayer) return;
            try {
                map.removeLayer(locateLayer);
            } catch (_error) {
                // ignore removal errors when map is already disposed
            }
        };

        const attachLayerToMap = (map: any | null) => {
            if (activeMap.value === map) return;
            detachLayerFromMap(activeMap.value);
            activeMap.value = map;
            if (!map?.addLayer) return;
            const layers = map.getLayers?.()?.getArray?.() ?? [];
            if (!layers.includes(locateLayer)) {
                map.addLayer(locateLayer);
            }
        };

        watch(
            () => props.mapInstance,
            (map) => {
                attachLayerToMap(map ?? null);
            },
            { immediate: true }
        );

        onMounted(() => {
            updateLocatePanelStateForViewport();
            window.addEventListener('resize', updateLocatePanelStateForViewport);
        });

        onUnmounted(() => {
            window.removeEventListener('resize', updateLocatePanelStateForViewport);
            detachLayerFromMap(activeMap.value);
            activeMap.value = null;
        });

        return {
            locateLongitude,
            locateLatitude,
            locateError,
            locatePanelExpanded,
            toggleLocatePanel,
            locateToCoordinate,
            positionVars,
            uiText
        };
    }
});
</script>

<template>
    <v-btn
        v-if="!locatePanelExpanded"
        class="coordinate-locate-trigger"
        color="lightsecondary"
        variant="flat"
        rounded="lg"
        icon
        :style="positionVars"
        @click="toggleLocatePanel"
    >
        <CurrentLocationIcon size="20" />
        <v-tooltip activator="parent" :text="uiText.title" location="left" />
    </v-btn>

    <v-card v-else class="coordinate-locate-panel" rounded="lg" :style="positionVars">
        <button class="coordinate-locate-panel__header" type="button" @click="toggleLocatePanel">
            <span class="text-subtitle-2">{{ uiText.title }}</span>
            <ChevronUpIcon size="18" />
        </button>
        <div class="coordinate-locate-panel__body pa-3 pt-0">
            <v-text-field
                v-model="locateLongitude"
                density="compact"
                variant="outlined"
                :label="uiText.longitude"
                :placeholder="uiText.placeholderLongitude"
                hide-details
                @keyup.enter="locateToCoordinate"
            />
            <v-text-field
                v-model="locateLatitude"
                density="compact"
                variant="outlined"
                :label="uiText.latitude"
                :placeholder="uiText.placeholderLatitude"
                hide-details
                class="mt-2"
                @keyup.enter="locateToCoordinate"
            />
            <div v-if="locateError" class="text-error text-caption mt-2">
                {{ locateError }}
            </div>
            <v-btn class="mt-3" color="primary" block @click="locateToCoordinate">
                {{ uiText.locateButton }}
            </v-btn>
        </div>
    </v-card>
</template>

<style scoped>
.coordinate-locate-trigger {
    position: absolute;
    top: var(--locate-top-desktop);
    right: var(--locate-right-desktop);
    z-index: 1000;
    width: 44px !important;
    min-width: 44px !important;
    height: 44px !important;
    padding: 0 !important;
    backdrop-filter: blur(8px);
    background: rgba(255, 255, 255, 0.94);
}

.coordinate-locate-panel {
    position: absolute;
    top: var(--locate-top-desktop);
    right: var(--locate-right-desktop);
    z-index: 1000;
    width: min(var(--locate-width-desktop), calc(100% - 32px));
    overflow: hidden;
    backdrop-filter: blur(8px);
    background: rgba(255, 255, 255, 0.94);
}

.coordinate-locate-panel__header {
    width: 100%;
    min-height: 48px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 12px 14px;
    border: 0;
    background: transparent;
    cursor: pointer;
    color: inherit;
    text-align: left;
}

.coordinate-locate-panel__body {
    display: flex;
    flex-direction: column;
}

@media (max-width: 959px) {
    .coordinate-locate-panel {
        top: var(--locate-top-mobile);
        right: var(--locate-right-mobile);
        width: min(var(--locate-width-mobile), calc(100% - 24px));
        max-width: calc(100% - 24px);
    }

    .coordinate-locate-trigger {
        top: var(--locate-top-mobile);
        right: var(--locate-right-mobile);
    }

    .coordinate-locate-panel__header {
        min-height: 44px;
        padding: 10px 12px;
    }
}

@media (max-width: 599px) {
    .coordinate-locate-panel {
        width: min(var(--locate-width-mobile-narrow), calc(100% - 24px));
    }
}
</style>
