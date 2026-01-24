<template>
  <MapContainer
    ref="containerRef"
    :width="width"
    :height="height"
    :className="containerClass"
    :visible="visible"
    :disabled="disabled"
    @container:ready="handleContainerReady"
    @container:resize="handleContainerResize"
  >
    <!-- 地图图层 -->
    <MapLayer
      v-for="layer in layers"
      :key="layer.id"
      :layer-id="layer.id"
      :layer-type="layer.type"
      :source="layer.source"
      :opacity="layer.opacity"
      :z-index="layer.zIndex"
      :visible="layer.visible"
      :style="layer.style"
      :selectable="layer.selectable"
      :hoverable="layer.hoverable"
      @layer:ready="handleLayerReady"
      @layer:click="handleLayerClick"
      @layer:hover="handleLayerHover"
      @layer:select="handleLayerSelect"
    />
    
    <!-- 地图工具栏 -->
    <MapToolbar
      v-if="toolbarControls.length > 0"
      :controls="toolbarControls"
      :position="toolbarPosition"
      :orientation="toolbarOrientation"
      :visible="toolbarVisible"
      :disabled="toolbarDisabled"
      @toolbar:control-click="handleToolbarControlClick"
      @toolbar:control-activate="handleToolbarControlActivate"
      @toolbar:control-deactivate="handleToolbarControlDeactivate"
    />
    
    <!-- 自定义内容插槽 -->
    <slot :map="map" :view="view" />
  </MapContainer>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { Map, View } from 'ol'
import { defaults as defaultControls } from 'ol/control'
import MapContainer from '../atoms/MapContainer.vue'
import MapLayer from '../atoms/MapLayer.vue'
import MapToolbar from '../molecules/MapToolbar.vue'
import { useMapStore } from '@/stores/map'
import type { MapComponentProps, MapComponentEmits, BaseLayer, MapLayerConfig, ToolbarControl } from '@/types/map/base'

// MapLayerConfig 类型已从 base.ts 导入

interface Props extends MapComponentProps {
  // 地图尺寸
  width?: string | number
  height?: string | number
  
  // 地图配置
  center?: [number, number]
  zoom?: number
  projection?: string
  maxZoom?: number
  minZoom?: number
  
  // 图层配置
  layers?: MapLayerConfig[]
  
  // 工具栏配置
  toolbarControls?: any[]
  toolbarPosition?: 'top' | 'bottom' | 'left' | 'right'
  toolbarOrientation?: 'horizontal' | 'vertical'
  toolbarVisible?: boolean
  toolbarDisabled?: boolean
  
  // 控制配置
  showControls?: boolean
  controls?: any[]
  
  // 样式配置
  className?: string
}

interface Emits extends MapComponentEmits {
  (e: 'map:ready', map: Map): void
  (e: 'map:resize', size: { width: number; height: number }): void
  (e: 'view:change', view: View): void
}

const props = withDefaults(defineProps<Props>(), {
  visible: true,
  disabled: false,
  width: '100%',
  height: '100%',
  center: [0, 0],
  zoom: 2,
  projection: 'EPSG:3857',
  maxZoom: 18,
  minZoom: 1,
  layers: () => [],
  toolbarControls: () => [],
  toolbarPosition: 'top',
  toolbarOrientation: 'horizontal',
  toolbarVisible: true,
  toolbarDisabled: false,
  showControls: true,
  controls: () => [],
  className: ''
})

const emit = defineEmits<Emits>()

const mapStore = useMapStore()
const containerRef = ref<HTMLElement | null>(null)
const map = ref<Map | null>(null)
const view = ref<View | null>(null)

const containerClass = computed(() => [
  'base-map',
  props.className,
  {
    'base-map--disabled': props.disabled,
    'base-map--hidden': !props.visible
  }
])

// 初始化地图
const initializeMap = (container: HTMLElement) => {
  if (map.value) {
    map.value.dispose()
  }

  // 创建视图
  view.value = new View({
    center: props.center,
    zoom: props.zoom,
    projection: props.projection,
    maxZoom: props.maxZoom,
    minZoom: props.minZoom
  })

  // 创建地图
  map.value = new Map({
    target: container,
    view: view.value,
    controls: props.showControls ? defaultControls({
      attribution: false,
      zoom: true,
      rotate: false
    }) : [],
    layers: []
  })

  // 更新store
  mapStore.setMap(map.value)
  mapStore.setView(view.value)

  emit('map:ready', map.value)
  emit('update:map', map.value)
}

// 处理容器准备就绪
const handleContainerReady = (element: HTMLElement) => {
  initializeMap(element)
}

// 处理容器尺寸变化
const handleContainerResize = (size: { width: number; height: number }) => {
  if (map.value) {
    map.value.updateSize()
    emit('map:resize', size)
  }
}

// 处理图层准备就绪
const handleLayerReady = (layer: any) => {
  if (map.value) {
    map.value.addLayer(layer)
  }
}

// 处理图层点击
const handleLayerClick = (event: any) => {
  emit('layer:click', event)
}

// 处理图层悬停
const handleLayerHover = (event: any) => {
  emit('layer:hover', event)
}

// 处理图层选择
const handleLayerSelect = (features: any[]) => {
  emit('layer:select', features)
}

// 处理工具栏控制点击
const handleToolbarControlClick = (controlId: string, event: MouseEvent) => {
  emit('toolbar:control-click', controlId, event)
}

// 处理工具栏控制激活
const handleToolbarControlActivate = (controlId: string) => {
  emit('toolbar:control-activate', controlId)
}

// 处理工具栏控制停用
const handleToolbarControlDeactivate = (controlId: string) => {
  emit('toolbar:control-deactivate', controlId)
}

// 监听视图变化
watch(() => props.center, (newCenter) => {
  if (view.value) {
    view.value.setCenter(newCenter)
  }
})

watch(() => props.zoom, (newZoom) => {
  if (view.value) {
    view.value.setZoom(newZoom)
  }
})

onMounted(() => {
  // 组件挂载后的初始化逻辑
})

onUnmounted(() => {
  if (map.value) {
    map.value.dispose()
    map.value = null
  }
  if (view.value) {
    view.value = null
  }
})

// 暴露地图实例给父组件
defineExpose({
  map,
  view,
  containerRef,
  addLayer: (layer: any) => {
    if (map.value) {
      map.value.addLayer(layer)
    }
  },
  removeLayer: (layer: any) => {
    if (map.value) {
      map.value.removeLayer(layer)
    }
  },
  fitView: (extent: number[]) => {
    if (view.value) {
      view.value.fit(extent)
    }
  }
})
</script>

<style scoped>
.base-map {
  position: relative;
  width: 100%;
  height: 100%;
}

.base-map--disabled {
  pointer-events: none;
  opacity: 0.6;
}

.base-map--hidden {
  display: none;
}
</style>
