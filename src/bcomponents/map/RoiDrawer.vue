<script lang="ts">
/**
 *  本组件实现了一个绘制ROI的功能，用户可以在地图上绘制多边形，绘制完毕后会显示多边形的面积
 *  1. 鼠标下有一个小圆点，鼠标右侧有一个提示框A:点击开始绘制, 随着鼠标的移动，小圆点和提示框A都会跟着移动
 *  2. 鼠标点击一个点保持不动，没有任何变化
 *  3. 鼠标点击一个点向任意方向拖动一段距离，小圆点上方又出现一个提示框B, 此时由于polygon还未形成多边形，提示框B标识0m^2, 提示框A内容变为：点击继续绘制多边形
 *  4. 点下第二点保持不动，没有任何变化
 *  5. 点下第二点向任意方向拖动一段距离，提示框B内容修改此时多边形的面积, 且随鼠标的拖动会动态更新面积数值
 *  6. 点击更多点，依然如5
 *  7. 连接最后一个点或双击鼠标闭合多边形后，提示框A消失，提示框B固定在第一个点处，数值对应此多边形的面积，多边形和提示框B变为静态，随视图的移动而移动，此时禁止再次绘制，除了地图上的ROI和面积外，其余变量都要回收
 */
import {
    ref,
    defineComponent,
    onMounted,
    onUnmounted,
    watch
} from 'vue';
import {
    EditCircleIcon,
    ArrowBackUpIcon,
    TrashIcon,
    ZoomInIcon,
    ZoomOutIcon,
    LayersIntersectIcon,
    BrandBingIcon,
    WorldIcon,
    MapIcon
} from 'vue-tabler-icons';
import { throttle, debounce } from 'lodash-es';

import 'ol/ol.css';
import Draw from 'ol/interaction/Draw';
import { fromLonLat } from 'ol/proj';
import {
    Circle as CircleStyle,
    Fill,
    Stroke,
    Style
} from 'ol/style';
import {
    Polygon
} from 'ol/geom';
import Point from 'ol/geom/Point';

import Overlay from 'ol/Overlay';
import {
    Vector as VectorSource
} from 'ol/source';
import {
    Vector as VectorLayer
} from 'ol/layer';

import {
    useFormatArea
} from '@/utils/composable';

import {
    currentDrawingRoiArea
} from '@/stores/form';

import {
    useEcommerceRoiStore
} from '@/stores/apps/eCommerce/roi';

import {
    baseLayers
} from '@/data/baseLayers';
import { initGlobalMapHub } from '@/utils/mapHub';

import {
    DrawCtrl, //开始绘制
    UndoDraw, //撤销绘制
    ClearDraw, //清除绘制
    ZoomInControl,//放大
    ZoomOutControl,//缩小
    OsmControl,//切换至OpenStreetMap底图
    BingMapsControl,//切换至BingMap底图
    EsriControl//切换至Esri底图
} from '@/utils/itopmapgis/mapcontrols';

// 自己封装的Openlayer底图组件
import OpenlayerMap from "@/bcomponents/map/OpenlayerMap.vue";
// 集成geoserver wfs的调用能力
// import useWfs from '@/utils/geobackend/roiworkspace' // 暂时未使用

import type {
    ButtonValue
} from '@/types/map/index';
import {
    Feature
} from 'ol';

export default defineComponent({
    setup(props, context) {
        const mapHub = initGlobalMapHub();

        const handleScroll = throttle(() => {
            console.log('Scroll event triggered!');
        }, 1000);
        window.addEventListener('scroll', handleScroll);

        const map = ref<any | null>(null); //在当前组件中使用的openlayer map对象
        // 以下函数用于获取子组件OpenlayerMap.vue中的map对象
        const handleMapInitialized = (childMap: any) => {
            const mapInstance = childMap?.value ?? childMap ?? null;
            map.value = mapInstance;
        }

        // 用于监听绘制过程中的变化
        let listener: any;
        const drawStartHandler = function (evt: any) {
            sketch = evt.feature;
            let tooltipCoord = evt.coordinate;
            listener = sketch.getGeometry().on('change', function (evt: any) {
                const geom = evt.target;

                const cloneGeom = geom.clone();
                let output = formatArea(cloneGeom);
                if (geom instanceof Polygon) {
                    output = formatArea(geom);
                    formStore.updateUserSubmittedOrderRoiArea(output);
                    tooltipCoord = geom.getInteriorPoint().getCoordinates();
                }
                // 将面积信息显示在面积提示框中，并将提示框的位置设置为多边形的内部点
                measureTooltipElement.innerHTML = output as string;
                measureTooltip.setPosition(tooltipCoord);
            });
        }

        const drawEndHandler = function () {
            if (!sketch || !sketch.getGeometry || !sketch.getGeometry()) {
                return;
            }
            // map.value.removeInteraction(draw)在此处经测试不能移除绘制交互，以下代码为修改后版本用于移除绘制交互
            let drawInteraction;
            map.value.getInteractions().forEach(function (interaction: Draw) {
                if (interaction instanceof Draw) {
                    drawInteraction = interaction;
                }
            });
            if (draw) {
                draw.setActive(false);
                draw.abortDrawing();
            }
            // 从地图上移除该交互。
            if (drawInteraction) {
                map.value.removeInteraction(drawInteraction);
            }
            // 清理可能残留的拖拽状态
            const viewport = map.value?.getViewport?.();
            if (viewport) {
                viewport.classList.remove('ol-dragging');
            }
            // 用户已经绘制完一个ROI, 将ROI对应的feature同步到Vuex中
            const clonedFeature = new Feature(sketch.getGeometry().clone());
            if (sketch?.getStyle()) {
                clonedFeature.setStyle(sketch?.getStyle().clone());
            }
            ecommerceRoiStore.setFeature(clonedFeature);
            // 将绘制的多边形要素添加到矢量图层中 *绘制上传后端并不完善，暂时不添加到矢量图层中
            /*                 let addEvent= new useWfs(sketch);
                            addEvent.wfsAdd(); */

            sketch = null; 
            map.value.un('pointermove', pointerMoveHandler);
            measureTooltipElement.className = 'ol-tooltip ol-tooltip-static';
            measureTooltip.setOffset([0, -7]);
            createHelpTooltip();
        }

        // 以下Button与template中的vue组件绑定
        const startDrawButton = ref<ButtonValue | null>(null); // 开始绘制
        const undoDrawButton = ref<ButtonValue | null>(null); // 撤销绘制
        const clearDrawButton = ref<ButtonValue | null>(null); // 清除绘制
        const zoomInButton = ref<ButtonValue | null>(null); // 放大
        const zoomOutButton = ref<ButtonValue | null>(null); // 缩小
        const osmButton = ref<ButtonValue | null>(null); // openstreetmap图层选项
        const bingmapsButton = ref<ButtonValue | null>(null); // bingmap图层选项
        const esriButton = ref<ButtonValue | null>(null); // ESRI图层选项
        const toggleLayerButton = ref<ButtonValue | null>(null); // 图层按钮

        const leftSheet = ref<ButtonValue | null>(null);
        const bottomToggle = ref<ButtonValue | null>(null);

        // 用户点击"开始绘制"按钮后的矢量图层源(source)
        const drawingSource = new VectorSource();
        const locateSource = new VectorSource();

        // 加载记录用户绘制roi后的面积存储
        const formStore = currentDrawingRoiArea();

        // 用于存储当前选择的底图图层索引的响应式属性,当用户切换不同的底图时，会用到此变量
        const selectedBaseLayerIndex = ref(0);

        // 左下角的图层按钮，点击弹开图层选项
        const layerToggleShown = ref(false);
        const locateLongitude = ref('');
        const locateLatitude = ref('');
        const locateError = ref('');

        const parseCoordinate = (value: string, min: number, max: number, label: string): number | null => {
            const trimmed = value.trim();
            if (!trimmed) {
                locateError.value = `${label}不能为空`;
                return null;
            }
            const parsed = Number(trimmed);
            if (!Number.isFinite(parsed)) {
                locateError.value = `${label}必须是数字`;
                return null;
            }
            if (parsed < min || parsed > max) {
                locateError.value = `${label}范围应为 ${min} 到 ${max}`;
                return null;
            }
            return parsed;
        };

        const locateToCoordinate = () => {
            if (!map.value) {
                locateError.value = '地图尚未加载完成';
                return;
            }
            const lon = parseCoordinate(locateLongitude.value, -180, 180, '经度');
            if (lon === null) return;
            const lat = parseCoordinate(locateLatitude.value, -90, 90, '纬度');
            if (lat === null) return;
            locateError.value = '';

            const coordinate = fromLonLat([lon, lat]);
            locateSource.clear();
            locateSource.addFeature(new Feature({
                geometry: new Point(coordinate)
            }));

            const view = map.value.getView?.();
            const currentZoom = view?.getZoom?.() ?? defaultZoom;
            view?.animate({
                center: coordinate,
                zoom: Math.max(currentZoom, 12),
                duration: 500
            });
        };

        const toggleLayer = (layerIndex: number) => {
            selectedBaseLayerIndex.value = layerIndex;
            baseLayers.forEach((layer, index) => {
                layer.setVisible(index === layerIndex);
            });
        };

        let helpTooltipElement: HTMLElement; // 当用户点击"开始绘制"按钮后鼠标移至地图的提示信息的html元素
        let helpTooltip: Overlay; // 当用户点击"开始绘制"按钮后鼠标移至地图的提示信息
        let measureTooltipElement: HTMLElement; // 当用户点击开始绘制后随绘制出现的面积信息的html元素
        let measureTooltip: Overlay; // 当用户点击开始绘制后随绘制出现的面积信息
        let draw: Draw; // openlayers画笔对象，用于处理用户在地图上的绘制
        /**
         * 当前绘制的feature. 
         * @type {import("../src/ol/Feature.js").default}
         */
        let sketch: any;
        // 用户移动鼠标时会通过对应的处理函数
        const pointerMoveHandler = throttle((evt: any) => {
            if (evt.dragging) {
                return;
            }
            let helpMsg = '点击鼠标左键开始绘制';
            let continuePolygonMsg = '拖动鼠标选择下一个控制点';

            // 当skech存在时，获取当前绘制的几何形状,并更新用户帮助信息,否则不更新
            if (sketch) {
                const geom = sketch.getGeometry();
                // 当用户绘制了第一个点后，更新用户帮助信息
                if (geom instanceof Polygon) {
                    helpMsg = continuePolygonMsg;
                }
            }
            if (helpTooltipElement) {
                helpTooltipElement.innerHTML = helpMsg;
                helpTooltip.setPosition(evt.coordinate);
                helpTooltipElement.classList.remove('hidden');
            }
        }, 100); // 100ms 节流时间

        //计算绘制面积的函数
        const {
            formatArea
        } = useFormatArea();

        const ecommerceRoiStore = useEcommerceRoiStore(); // 用于存储用户绘制的roi的store

        /**
         * 创建帮助工具提示函数
         * 该函数用于在地图上创建一个新的帮助工具提示元素。
         *
         * 如果已存在帮助工具提示元素，则首先将其从其父节点中移除，以避免重复显示。
         * 然后创建一个新的div元素作为帮助工具提示，并为其添加相应的类名。
         * 接着创建一个Overlay对象，将新创建的帮助工具提示元素作为其内容，并设置偏移量、定位方式等属性。
         */
        function createHelpTooltip() {
            // 当用户绘制完一个roi后，开始绘制另一个roi，重新创建帮助信息, 需要清除前一个帮助信息，否则会重复显示帮助信息
            if (helpTooltipElement) {
                helpTooltipElement.parentNode!.removeChild(helpTooltipElement);
            }
            helpTooltipElement = document.createElement('div');
            helpTooltipElement.className = 'ol-tooltip hidden';
            helpTooltip = new Overlay({
                element: helpTooltipElement,
                offset: [15, 0],
                positioning: 'center-left',
            });
            map.value.addOverlay(helpTooltip);
        }

        /**
         * 创建测量工具提示函数
         * 该函数用于在地图上创建一个新的测量工具提示元素。
         *
         * 如果已存在测量工具提示元素，则首先将其从其父节点中移除。
         * 然后创建一个新的div元素作为测量工具提示，并为其添加相应的类名。
         * 接着创建一个Overlay对象，将新创建的测量工具提示元素作为其内容，并设置偏移量、定位方式等属性。
         */
        function createMeasureTooltip() {
            if (measureTooltipElement) {
                measureTooltipElement.parentNode!.removeChild(measureTooltipElement);
            }
            measureTooltipElement = document.createElement('div');
            measureTooltipElement.className = 'ol-tooltip ol-tooltip-measure';
            measureTooltip = new Overlay({
                element: measureTooltipElement,
                offset: [0, -15],
                positioning: 'bottom-center',
                stopEvent: false,
                insertFirst: false,
            });
            map.value.addOverlay(measureTooltip);
        };

        // 以下函数为实现ROI绘制逻辑核心函数
        function startDrawing() {
            // 与openlayers官网examples measure教学案例不同，这里是点击开始绘制按钮才添加监听，example是一加载页面就开始监听
            map.value.on('pointermove', pointerMoveHandler);
            draw = new Draw({
                source: drawingSource,
                type: 'Polygon',
                style: new Style({
                    fill: new Fill({
                        color: 'rgba(255, 255, 255, 0.2)',
                    }),
                    stroke: new Stroke({
                        color: 'rgba(255, 179, 0, 0.5)',
                        lineDash: [10, 10],
                        width: 2,
                    }),
                    image: new CircleStyle({
                        radius: 5,
                        stroke: new Stroke({
                            color: 'rgba(0, 0, 0, 0.7)',
                        }),
                        fill: new Fill({
                            color: 'rgba(255, 255, 255, 0.2)',
                        }),
                    }),
                })
            });
            map.value.addInteraction(draw);

            // 创建面积信息
            createMeasureTooltip();
            // 创建帮助信息
            createHelpTooltip();

            // 开始绘制多边形第一个点的处理函数
            draw.on('drawstart', drawStartHandler);

            // 绘制完多边形最后一个点的处理函数
            draw.on('drawend', drawEndHandler);
        }

        //用户点击"撤销绘制"按钮的处理函数
        function undoDrawing() {
            draw.removeLastPoint();
        }

        function clearDrawing() {
            // 清除矢量源中的所有要素
            if (drawingSource) {
                const originalFeatures = drawingSource.getFeatures();
                const featuresCopy = originalFeatures.slice();

                const deepFeatures = originalFeatures.map(featuure => {
                    return new Feature(featuure.getGeometry().clone());
                })
                drawingSource.clear();
                // deepFeatures.forEach(f => drawingSource.addFeature(f));
            }
            // 移除当前绘制的几何形状
            if (sketch && sketch.getGeometry()) {
                sketch.setGeometry(null);
            ecommerceRoiStore.clearFeature();
            formStore.updateUserSubmittedOrderRoiArea(null);
            }
            //draw.abortDrawing();// 取消绘图
            map.value.un('pointermove', pointerMoveHandler);
            createHelpTooltip(); // 重新创建帮助提示框可以清除前一个帮助提示框
            createMeasureTooltip() // 重新创建测量提示框可以清除前一个测量提示框
        }

        const handleDrawStartBus = () => {
            if (!map?.value) return;
            startDrawing();
        };

        const handleDrawUndoBus = () => {
            if (!map?.value) return;
            undoDrawing();
        };

        const handleDrawClearBus = () => {
            if (!map?.value) return;
            clearDrawing();
        };

        const mapReady = ref(false);
        const initMapBindings = async () => {
            if (!map.value || mapReady.value) return;
            mapReady.value = true;
            // 判断一下userEcommerceRoiStore中是否有feature，如果有，就将feature添加到地图中
            if (ecommerceRoiStore.feature) {
                drawingSource.addFeature(ecommerceRoiStore.feature as Feature);
            }
            let startDrawControl: any;
            let undoDrawControl: any;
            let clearDrawControl: any;
            let zoomInControl: any;
            let zoomOutControl: any;
            let osmControl: any;
            let bingmapsControl: any;
            let esriControl: any;

            // 为给控件添加具体内容，关键是指定target
            let leftSheetElement;
            if (leftSheet.value !== null) {
                leftSheetElement = leftSheet.value.$el;
            }
            let bottomToggleElement;
            if (bottomToggle.value !== null) {
                bottomToggleElement = bottomToggle.value.$el;
            }
            if (osmButton.value !== null) {
                osmControl = new OsmControl(osmButton.value.$el as HTMLElement, {
                    target: bottomToggleElement as HTMLElement
                });
                // ...
            } else {
                // handle the case where osmButton.value is null
            }
            if (bingmapsButton.value !== null) {
                bingmapsControl = new BingMapsControl(bingmapsButton.value.$el as HTMLElement, {
                    target: bottomToggleElement as HTMLElement
                });
                // ...
            } else {
                // handle the case where bingmapsButton.value is null
            }
            if (esriButton.value !== null) {
                esriControl = new EsriControl(esriButton.value.$el as HTMLElement, {
                    target: bottomToggleElement as HTMLElement
                });
                // ...
            } else {
                // handle the case where esriButton.value is null
            }

            // 实例化控件, openlayer通过target字段确定将control插入到哪个html元素中
            if (startDrawButton.value !== null) {
                startDrawControl = new DrawCtrl(startDrawButton.value.$el as HTMLElement, {
                    target: leftSheetElement as HTMLElement
                });
                // ...
            } else { }
            if (undoDrawButton.value !== null) {
                undoDrawControl = new UndoDraw(undoDrawButton.value.$el as HTMLElement, {
                    target: leftSheetElement as HTMLElement
                });
                // ...
            } else { }
            if (clearDrawButton.value !== null) {
                clearDrawControl = new ClearDraw(clearDrawButton.value.$el as HTMLElement, {
                    target: leftSheetElement as HTMLElement
                });
                // ...
            } else { }
            if (zoomInButton.value !== null) {
                zoomInControl = new ZoomInControl(zoomInButton.value.$el as HTMLElement, {
                    target: leftSheetElement as HTMLElement
                });
                // ...
            } else { }
            if (zoomOutButton.value !== null) {
                zoomOutControl = new ZoomOutControl(zoomOutButton.value.$el as HTMLElement, {
                    target: leftSheetElement as HTMLElement
                });
                // ...
            } else { }

            // 将控件添加到地图中
            if (startDrawControl !== undefined) {
                map.value.addControl(startDrawControl);
            }
            if (undoDrawControl !== undefined) {
                map.value.addControl(undoDrawControl);
            }
            if (clearDrawControl !== undefined) {
                map.value.addControl(clearDrawControl);
            }
            if (zoomInControl !== undefined) {
                map.value.addControl(zoomInControl);
            }
            if (zoomOutControl !== undefined) {
                map.value.addControl(zoomOutControl);
            }

            // 将控件添加到地图中
            if (map.value !== null) {
                if (osmControl) {
                    map.value.addControl(osmControl);
                }
                if (bingmapsControl) {
                    map.value.addControl(bingmapsControl);
                }
                if (esriControl) {
                    map.value.addControl(esriControl);
                }
            } else {
                // handle the case where map is null
            }

            // 用户点击"开始绘制"按钮后的矢量图层, 这个图层让ROI绘制完最后一个点能够在地图上展示
            const drawingLayer = new VectorLayer({
                source: drawingSource,
                style: new Style({
                    fill: new Fill({
                        color: 'rgba(255, 179, 0, 0.2)',
                    }),
                    stroke: new Stroke({
                        color: 'rgba(255, 179, 0, 0.5)',
                        lineDash: [10, 10],
                        width: 2,
                    }),
                    image: new CircleStyle({
                        radius: 5,
                        stroke: new Stroke({
                            color: 'rgba(255, 179, 0, 0.7)',
                        }),
                        fill: new Fill({
                            color: 'rgba(255, 255, 255, 0.2)',
                        }),
                    }),
                }),
            });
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
            map.value.addLayer(drawingLayer);
            map.value.addLayer(locateLayer);

            // 缩放由 BaseControl -> mapHub 统一处理，避免重复触发造成双倍缩放

            //开始绘制按钮逻辑
            if (startDrawControl !== undefined) {
                startDrawControl.element.addEventListener('start-drawing', () => {
                    startDrawing();
                });
            }

            // 撤销绘制按钮逻辑
            if (undoDrawControl !== undefined) {
                undoDrawControl.element.addEventListener('undo-drawing', () => {
                    undoDrawing();
                });
            }

            // 清除绘制按钮逻辑-
            if (clearDrawControl !== undefined) {
                clearDrawControl.element.addEventListener('clear-drawing', () => {
                    clearDrawing();
                });
            }
            context.emit('mapInitialized', map);
            mapHub.on('绘制:开始', handleDrawStartBus);
            mapHub.on('绘制:撤销', handleDrawUndoBus);
            mapHub.on('绘制:清除', handleDrawClearBus);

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
            if (map && map.value) {
                map.value.un('pointermove', pointerMoveHandler);
            }
            if (draw) {
                draw.un('drawstart', drawStartHandler); // 需要先保存事件处理函数引用
                draw.un('drawend', drawEndHandler);
            }
            mapHub.off('绘制:开始', handleDrawStartBus);
            mapHub.off('绘制:撤销', handleDrawUndoBus);
            mapHub.off('绘制:清除', handleDrawClearBus);
        });
        return {
            map,
            handleMapInitialized,
            startDrawing,
            undoDrawing,
            clearDrawing,
            startDrawButton,
            undoDrawButton,
            clearDrawButton,
            zoomInButton,
            zoomOutButton,
            leftSheet,
            selectedBaseLayerIndex,
            bottomToggle,
            toggleLayer,
            toggleLayerButton,
            layerToggleShown,
            osmButton,
            bingmapsButton,
            esriButton,
            locateLongitude,
            locateLatitude,
            locateError,
            locateToCoordinate
        };
    },
    components: {
        OpenlayerMap,
        EditCircleIcon,
        ArrowBackUpIcon,
        TrashIcon,
        ZoomInIcon,
        ZoomOutIcon,
        LayersIntersectIcon,
        BrandBingIcon,
        WorldIcon,
        MapIcon
    },
    emits: ['mapInitialized'],
});
</script>

<template>
    <div style="position: relative;" class="full-height-container">
        <OpenlayerMap @mapInitialized="handleMapInitialized"></OpenlayerMap>
        <!-- 地图绘制操作区 -->
        <v-sheet ref="leftSheet" color="rgba(0,0,0,0)"
            class="mapoperation d-flex flex-column justify-space-between gap-3 h-10">
            <!-- 开始绘制按钮 -->
            <v-btn class="text-secondary" ref="startDrawButton" color="lightsecondary" rounded="sm" variant="flat"
                size="middle">
                <v-tooltip activator="parent" text="开始绘制" location="right" />
                <EditCircleIcon size="30" />
            </v-btn>
            <!-- 撤销绘制按钮 -->
            <v-btn class="text-secondary" ref="undoDrawButton" color="lightsecondary" rounded="sm" variant="flat"
                size="middle">
                <v-tooltip activator="parent" text="撤销绘制" location="right" />
                <ArrowBackUpIcon size="30" />
            </v-btn>
            <!-- 清除绘制按钮 -->
            <v-btn class="text-secondary" ref="clearDrawButton" color="lightsecondary" rounded="sm" variant="flat"
                size="middle">
                <v-tooltip activator="parent" text="清除绘制" location="right" />
                <TrashIcon size="30" />
            </v-btn>
            <!-- 放大按钮 -->
            <v-btn class="text-secondary" ref="zoomInButton" color="lightsecondary" rounded="sm" variant="flat"
                size="middle">
                <v-tooltip activator="parent" text="放大" location="right" />
                <ZoomInIcon size="30" />
            </v-btn>
            <!-- 缩小按钮 -->
            <v-btn class="text-secondary" ref="zoomOutButton" color="lightsecondary" rounded="sm" variant="flat"
                size="middle">
                <v-tooltip activator="parent" text="缩小" location="right" />
                <ZoomOutIcon size="30" />
            </v-btn>
        </v-sheet>

        <!-- 底图源切换操作区 -->
        <v-btn-toggle ref="bottomToggle" class="d-flex gap-3 layerswitch h-10">
            <!-- 图层切换按钮 -->
            <v-btn class="text-secondary layer-switch-toggle" @click="layerToggleShown = !layerToggleShown" rounded="sm"
                variant="flat" size="middle">
                <v-tooltip activator="parent" text="底图切换" location="top" />
                <LayersIntersectIcon size="30" />
            </v-btn>
            <!-- esri-satellite -->
            <v-btn class="text-secondary layersource" v-show="layerToggleShown" @click="toggleLayer(0)" ref="esriButton"
                rounded="sm" variant="flat" size="middle">
                <v-tooltip activator="parent" text="ESRI 底图" location="top" />
                <BrandBingIcon size="30" />
            </v-btn>
            <!-- BingMaps -->
            <!-- <v-btn class="text-secondary layersource" v-show="layerToggleShown" @click="toggleLayer(1)"
                ref="bingmapsButton" rounded="sm" variant="flat" size="middle">
                <WorldIcon size="30" />
            </v-btn> -->
            <!-- OSM -->
            <v-btn class="text-secondary layersource" v-show="layerToggleShown" @click="toggleLayer(2)" ref="osmButton"
                rounded="sm" variant="flat" size="middle">
                <v-tooltip activator="parent" text="OSM 底图" location="top" />
                <MapIcon size="30" />
            </v-btn>
        </v-btn-toggle>
        <v-card class="coordinate-locate-panel pa-3">
            <div class="text-subtitle-2 mb-2">经纬度定位</div>
            <v-text-field
                v-model="locateLongitude"
                density="compact"
                variant="outlined"
                label="经度"
                placeholder="如 116.397"
                hide-details
                @keyup.enter="locateToCoordinate"
            />
            <v-text-field
                v-model="locateLatitude"
                density="compact"
                variant="outlined"
                label="纬度"
                placeholder="如 39.908"
                hide-details
                class="mt-2"
                @keyup.enter="locateToCoordinate"
            />
            <div v-if="locateError" class="text-error text-caption mt-2">
                {{ locateError }}
            </div>
            <v-btn class="mt-3" color="primary" block @click="locateToCoordinate">定位到坐标</v-btn>
        </v-card>
    </div>
</template>

<style lang="scss" scoped>
.google-map-container {
    position: relative;
}

::v-deep .mapoperation {
    position: absolute;
    top: 65px;
    left: 16px;
}

.layerswitch {
    position: absolute;
    bottom: 65px;
    left: 16px;
    z-index: 1000; // 增加层级
    background: rgba(255, 255, 255, 0.8); // 添加背景
    padding: 8px;
    border-radius: 4px;

    .layer-switch-toggle {
        position: relative;
        height: 30px !important;
    }

    .layersource {
        position: relative;
        height: 30px !important;
    }
}

.full-height-container {
    height: calc(100vh - 110px);
    position: relative;
    overflow: visible; // 确保子元素可见
}

.coordinate-locate-panel {
    position: absolute;
    top: 65px;
    right: 16px;
    z-index: 1000;
    width: min(280px, calc(100% - 32px));
}
</style>

