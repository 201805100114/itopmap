import { ref, computed, onMounted, onUnmounted } from 'vue'
import { Map, View } from 'ol'
import { defaults as defaultControls } from 'ol/control'
import { useMapStore } from '@/stores/map'
import type { MapLayerConfig } from '@/types/map/base'

// 临时定义 MapConfig 类型
interface MapConfig {
  center: [number, number]
  zoom: number
  projection: string
  maxZoom: number
  minZoom: number
  controls: {
    attribution: boolean
    zoom: boolean
    rotate: boolean
  }
}

export function useMap(config: Partial<MapConfig> = {}) {
  const mapStore = useMapStore()
  
  // 默认配置
  const defaultConfig: MapConfig = {
    center: [0, 0],
    zoom: 2,
    projection: 'EPSG:3857',
    maxZoom: 18,
    minZoom: 1,
    controls: {
      attribution: false,
      zoom: true,
      rotate: false
    }
  }

  const mapConfig = computed(() => ({ ...defaultConfig, ...config }))
  
  // 创建地图实例
  const createMap = (container: HTMLElement) => {
    if (mapStore.map) {
      mapStore.dispose()
    }

    // 创建视图
    const view = new View({
      center: mapConfig.value.center,
      zoom: mapConfig.value.zoom,
      projection: mapConfig.value.projection,
      maxZoom: mapConfig.value.maxZoom,
      minZoom: mapConfig.value.minZoom
    })

    // 创建地图
    const map = new Map({
      target: container,
      view,
      controls: defaultControls(mapConfig.value.controls),
      layers: []
    })

    // 更新store
    mapStore.setMap(map)
    mapStore.setView(view)

    return { map, view }
  }

  // 地图操作方法
  const addLayer = (layerConfig: MapLayerConfig) => {
    mapStore.addLayer(layerConfig)
  }

  const removeLayer = (layerId: string) => {
    mapStore.removeLayer(layerId)
  }

  const updateLayer = (layerId: string, updates: Partial<MapLayerConfig>) => {
    mapStore.updateLayer(layerId, updates)
  }

  const getLayer = (layerId: string) => {
    return mapStore.getLayer(layerId)
  }

  const showLayer = (layerId: string) => {
    mapStore.showLayer(layerId)
  }

  const hideLayer = (layerId: string) => {
    mapStore.hideLayer(layerId)
  }

  const toggleLayer = (layerId: string) => {
    mapStore.toggleLayer(layerId)
  }

  // 视图操作方法
  const setCenter = (center: [number, number]) => {
    mapStore.setCenter(center)
  }

  const setZoom = (zoom: number) => {
    mapStore.setZoom(zoom)
  }

  const fitView = (extent: number[]) => {
    mapStore.fitView(extent)
  }

  const panTo = (center: [number, number], duration: number = 1000) => {
    mapStore.panTo(center, duration)
  }

  const zoomTo = (zoom: number, duration: number = 1000) => {
    mapStore.zoomTo(zoom, duration)
  }

  // 地图操作方法
  const updateSize = () => {
    mapStore.updateSize()
  }

  const render = () => {
    mapStore.render()
  }

  // 清理方法
  const dispose = () => {
    mapStore.dispose()
  }

  return {
    // 状态
    map: computed(() => mapStore.map),
    view: computed(() => mapStore.view),
    layers: computed(() => mapStore.layers),
    ready: computed(() => mapStore.ready),
    
    // 方法
    createMap,
    addLayer,
    removeLayer,
    updateLayer,
    getLayer,
    showLayer,
    hideLayer,
    toggleLayer,
    setCenter,
    setZoom,
    fitView,
    panTo,
    zoomTo,
    updateSize,
    render,
    dispose
  }
}
