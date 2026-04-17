<script lang="ts">
import {
    ref,
    defineComponent,
    onMounted,
    onUnmounted,
    watch,
} from 'vue';
import {
    useRouter,
} from 'vue-router';
import {
    EditCircleIcon,
    ArrowBackUpIcon,
    TrashIcon,
    ZoomInIcon,
    ZoomOutIcon,
    LayersIntersectIcon,
    BrandBingIcon,
    WorldIcon,
    ToggleLeftIcon,
    ToggleRightIcon,
    ShoppingCartIcon
} from 'vue-tabler-icons';

import 'ol/ol.css';
import { View } from 'ol';
import { fromLonLat } from 'ol/proj';
import {
    Vector as VectorSource
} from 'ol/source';
import {
    Vector as VectorLayer
} from 'ol/layer';

import {
    baseLayers
} from '@/data/baseLayers';

// 导入自己封装的ROI绘制组件
import RoiDrawer from '@/bcomponents/map/RoiDrawer.vue';

import {
    useI18n
} from 'vue-i18n';

// 导入自己编写的geoserver交互代码
import SearchWfs from '@/utils/geobackend/dataSearch';

import {
    ToggleROIControl,// 开启/关闭ROI的实现
    SubmitOrderControl,// 提交订单的实现
    SpecialcasesControl// 点击跳转至专题案例的实现
} from '@/utils/itopmapgis/mapcontrols';
import { initGlobalMapHub } from '@/utils/mapHub';

import { useFormatArea } from '@/utils/composable';

import type {
    ButtonValue
} from '@/types/map/index';
import { Feature } from 'ol';
import { Polygon } from 'ol/geom';
import { currentDrawingRoiArea } from '@/stores/form';
import { useEcommerceRoiStore } from '@/stores/apps/eCommerce/roi';

export default defineComponent({
    setup() {
        const mapHub = initGlobalMapHub();
        const formStore = currentDrawingRoiArea();
        const ecommerceRoiStore = useEcommerceRoiStore();
        const { formatArea } = useFormatArea();
        const map = ref<any | null>(null);
        const showCard = ref(false); //点击地图上的矢量，roi信息卡片是否展示
        const roiCardTitle = ref(''); //点击地图上的矢量，弹出卡片的标题
        const roiCardContent = ref('');//点击地图上的矢量，弹出卡片的内容
        const roiCardRouter = ref(''); //点击地图上的矢量，跳转到对应的专题案例页面
        const roicard = ref<ButtonValue | null>(null);
        const toggleState = ref(false); // 控制ROI开启/关闭图标切换        
        // 成都的经纬度坐标（EPSG:4326）
        const chengduCoord = fromLonLat([104.065, 30.657]);
        // 默认缩放级别
        const defaultZoom = 8;

        const handleMapInitialized = (childMap: any) => {
            const mapInstance = childMap?.value ?? childMap ?? null;
            map.value = mapInstance;
            if (!map.value) return;
            // 设置初始视图
            map.value.setView(new View({
                center: chengduCoord,
                zoom: defaultZoom,
                projection: 'EPSG:3857'
            }));
        }
        const {
            t
        } = useI18n();

        const submitOrderButton = ref<ButtonValue | null>(null); //提交订单
        const toggleRoiButton = ref<ButtonValue | null>(null); // 开启/关闭ROI
        const specialcasesButton = ref<ButtonValue | null>(null);//专题案例

        const topCenterToggle = ref<ButtonValue | null>(null);

        const router = useRouter();

        const vectorLayerVisible = ref(true); // 实现roi图层的显示与否逻辑部分

        const roiSource = new VectorSource({});
        const roiLayer = new VectorLayer({
            source: roiSource
        });

        // 当用户点击了"开启/关闭roi"按钮，调用此函数，将roi图层显示或者关闭
        function toggleVectorLayer() {
            vectorLayerVisible.value = !vectorLayerVisible.value;
            toggleState.value = !toggleState.value; // 切换状态
            roiLayer.setVisible(vectorLayerVisible.value);
            showCard.value = false;
        }

        const handleToggleRoiBus = () => {
            toggleVectorLayer();
        };

        const handleSubmitOrderBus = () => {
            router.push('/ecommerce/product/detail/1');
        };

        const handleSpecialcasesBus = () => {
            if (!roiCardRouter.value) return;
            router.push(roiCardRouter.value);
        };

        const mapReady = ref(false);
        const initMapBindings = async () => {
            if (!map.value || mapReady.value) return;
            mapReady.value = true;

            const filter = null;

            // 专题案例ROI数据
            let thematicCaseROIfeatures: Feature[];

            const search = new SearchWfs(filter);

            // 处理特征数据
            function handleFeatures(features: Feature[]) {
                thematicCaseROIfeatures = features
                roiSource.addFeatures(thematicCaseROIfeatures);
                roiLayer.set('name', 'examplesRoiLayer');
                map.value.addLayer(roiLayer);
            }

            search.requestData(handleFeatures);

            // 外围元素
            let topCenterToggleElement;
            if (topCenterToggle.value !== null) {
                topCenterToggleElement = topCenterToggle.value.$el;
            }
            let roicardElement;
            if (roicard.value !== null) {
                roicardElement = roicard.value.$el;
            }

            if (submitOrderButton.value !== null) {
                new SubmitOrderControl(submitOrderButton.value.$el as HTMLElement, {
                    target: topCenterToggleElement as HTMLElement
                });
            }
            if (toggleRoiButton.value !== null) {
                new ToggleROIControl(toggleRoiButton.value.$el as HTMLElement, {
                    target: topCenterToggleElement as HTMLElement
                });
            }
            if (specialcasesButton.value !== null) {
                new SpecialcasesControl(specialcasesButton.value.$el as HTMLElement, {
                    target: roicardElement as HTMLElement
                });
            }

            map.value.on('click', (e: any) => {
                let clickedROI = null;
                map.value.forEachFeatureAtPixel(e.pixel, (feature: any, layer: any) => {
                    if (layer === null) return;
                    if (layer.get('name') == 'examplesRoiLayer') {
                        clickedROI = feature;
                    }
                });

                if (clickedROI) {
                    const roiProperties = (clickedROI as any).getProperties();
                    if (roiProperties.feat_type == "roi") {
                        // 使用解析得到的信息更新你的 Vuetify 卡片的内容
                        showCard.value = true;
                        roiCardTitle.value = roiProperties.title || "Default Title";
                        roiCardContent.value = roiProperties.desc_ || "Default Content";
                        roiCardRouter.value = roiProperties.router
                        const clickedGeometry = (clickedROI as any).getGeometry?.();
                        if (clickedGeometry) {
                            const clonedFeature = new Feature(clickedGeometry.clone());
                            ecommerceRoiStore.setFeature(clonedFeature);
                            if (clickedGeometry instanceof Polygon) {
                                formStore.updateUserSubmittedOrderRoiArea(formatArea(clickedGeometry));
                            }
                        }
                        // 移动地图的中心点到点击位置
                        map.value.getView().animate({
                            center: e.coordinate,
                            duration: 1000
                        });
                    }
                } else {
                    showCard.value = false
                }
            });

            mapHub.on('ROI:切换', handleToggleRoiBus);
            mapHub.on('订单:提交', handleSubmitOrderBus);
            mapHub.on('专题:切换', handleSpecialcasesBus);
        };

        onMounted(() => {
            if (map.value) {
                initMapBindings();
                return;
            }
            let stop: (() => void) | undefined;
            stop = watch(
                () => map.value,
                (val) => {
                    if (!val) return;
                    initMapBindings();
                    if (stop) stop();
                }
            );
        });

        onUnmounted(() => {
            mapHub.off('ROI:切换', handleToggleRoiBus);
            mapHub.off('订单:提交', handleSubmitOrderBus);
            mapHub.off('专题:切换', handleSpecialcasesBus);
        });

        return {
            map,
            handleMapInitialized,
            baseLayers,
            vectorLayerVisible,
            submitOrderButton,
            toggleRoiButton,
            topCenterToggle,
            showCard,
            roiCardTitle,
            roiCardContent,
            roiCardRouter,
            roicard,
            specialcasesButton,
            toggleState,
        };
    },
    components: {
        RoiDrawer,
        ToggleLeftIcon,
        ToggleRightIcon,
        ShoppingCartIcon
    },
});
</script>

<template>
    <div style="position: relative">
        <RoiDrawer @mapInitialized="handleMapInitialized"></RoiDrawer>
        <v-card v-show="showCard" class="roi-info-card">
            <div class="d-flex justify-center">
                <v-card-title>
                    {{ $t(roiCardTitle) }}
                </v-card-title>
                <v-btn-toggle divided group ref="roicard" variant="plain">
                    <v-btn ref="specialcasesButton" v-if="typeof roiCardRouter !== 'undefined'">
                        {{ $t('Special Case') }}
                    </v-btn>
                </v-btn-toggle>
            </div>
            <v-divider></v-divider>
            <v-card-text>{{ $t(roiCardContent) }}</v-card-text>
        </v-card>
        <!-- 提交订单及开启关闭ROI操作区 -->
        <v-btn-toggle divided group ref="topCenterToggle" class="top-func-area">
            <!-- 提交订单按钮 -->
            <v-btn class="profileBtn text-primary" ref="submitOrderButton" color="lightprimary" variant="flat"
                rounded="pill" size="150">
                {{ $t('Submit Order') }}
                <ShoppingCartIcon size="30" />
            </v-btn>
            <!-- 开启/关闭roi按钮 -->
            <v-btn class="profileBtn text-primary" ref="toggleRoiButton" color="lightprimary" variant="flat"
                rounded="pill" size="150">
                {{ $t('Enable/Disable ROI') }}
                <ToggleLeftIcon v-if="!toggleState" size="30" />
                <ToggleRightIcon v-else size="30" />
            </v-btn>
        </v-btn-toggle>
    </div>
</template>

<style lang="scss" scoped>
.roi-info-card {
    max-width: 500px;
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
    z-index: 1000;
    bottom: 5%;
}

.container {
    height: calc(100vh - 110px);
    display: flex;
    flex-direction: column;

    .map-wrapper {
        flex: 1;
        position: relative;
        overflow: hidden;
    }
}

.top-func-area {
    position: absolute;
    top: 10px;
    left: 50%;
    transform: translateX(-50%);
}

.beian-footer-container {
    position: absolute;
    bottom: 0;
    width: 100%;
    text-align: center;
    background-color: transparent !important;

    .beian-content {
        display: flex;
        align-items: right;
        margin-right: 50px;

        .beian-link {
            color: #000;
            font-size: 14px;
        }
    }
}
</style>



