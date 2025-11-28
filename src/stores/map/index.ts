import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { Map, View } from 'ol'
import type { MapLayerConfig } from '@/types/map/base'

// 临时定义其他类型
interface MapState {
  map: any
  view: any
  layers: MapLayerConfig[]
  controls: any[]
  ready: boolean
}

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

export const useMapStore = defineStore('map', () => {
  // 状态
  const map = ref<Map | null>(null)
  const view = ref<View | null>(null)
  const layers = ref<MapLayerConfig[]>([])
  const controls = ref<any[]>([])
  const ready = ref(false)

  // 计算属性
  const mapState = computed<MapState>(() => ({
    map: map.value,
    view: view.value,
    layers: layers.value,
    controls: controls.value,
    ready: ready.value
  }))

  const hasMap = computed(() => map.value !== null)
  const hasView = computed(() => view.value !== null)
  const layerCount = computed(() => layers.value.length)
  const controlCount = computed(() => controls.value.length)

  // 地图操作方法
  const setMap = (newMap: Map | null) => {
    map.value = newMap
    ready.value = newMap !== null
  }

  const setView = (newView: View | null) => {
    view.value = newView
  }

  const addLayer = (layerConfig: MapLayerConfig) => {
    const existingIndex = layers.value.findIndex(layer => layer.id === layerConfig.id)
    if (existingIndex >= 0) {
      layers.value[existingIndex] = layerConfig
    } else {
      layers.value.push(layerConfig)
    }
    
    // 如果地图已初始化，立即添加图层
    if (map.value && layerConfig.layer) {
      map.value.addLayer(layerConfig.layer)
    }
  }

  const removeLayer = (layerId: string) => {
    const index = layers.value.findIndex(layer => layer.id === layerId)
    if (index >= 0) {
      const layerConfig = layers.value[index]
      layers.value.splice(index, 1)
      
      // 如果地图已初始化，立即移除图层
      if (map.value && layerConfig.layer) {
        map.value.removeLayer(layerConfig.layer)
      }
    }
  }

  const updateLayer = (layerId: string, updates: Partial<MapLayerConfig>) => {
    const layer = layers.value.find(l => l.id === layerId)
    if (layer) {
      Object.assign(layer, updates)
      
      // 如果地图已初始化，更新图层
      if (map.value && layer.layer) {
        Object.keys(updates).forEach(key => {
          if (key === 'visible' && typeof updates.visible === 'boolean') {
            layer.layer.setVisible(updates.visible)
          } else if (key === 'opacity' && typeof updates.opacity === 'number') {
            layer.layer.setOpacity(updates.opacity)
          } else if (key === 'zIndex' && typeof updates.zIndex === 'number') {
            layer.layer.setZIndex(updates.zIndex)
          }
        })
      }
    }
  }

  const getLayer = (layerId: string) => {
    return layers.value.find(layer => layer.id === layerId)
  }

  const showLayer = (layerId: string) => {
    updateLayer(layerId, { visible: true })
  }

  const hideLayer = (layerId: string) => {
    updateLayer(layerId, { visible: false })
  }

  const toggleLayer = (layerId: string) => {
    const layer = getLayer(layerId)
    if (layer) {
      updateLayer(layerId, { visible: !layer.visible })
    }
  }

  // 控制操作方法
  const addControl = (control: any) => {
    controls.value.push(control)
    if (map.value) {
      map.value.addControl(control)
    }
  }

  const removeControl = (control: any) => {
    const index = controls.value.indexOf(control)
    if (index >= 0) {
      controls.value.splice(index, 1)
      if (map.value) {
        map.value.removeControl(control)
      }
    }
  }

  // 视图操作方法
  const setCenter = (center: [number, number]) => {
    if (view.value) {
      view.value.setCenter(center)
    }
  }

  const setZoom = (zoom: number) => {
    if (view.value) {
      view.value.setZoom(zoom)
    }
  }

  const fitView = (extent: number[]) => {
    if (view.value) {
      view.value.fit(extent)
    }
  }

  const panTo = (center: [number, number], duration: number = 1000) => {
    if (view.value) {
      view.value.animate({
        center,
        duration
      })
    }
  }

  const zoomTo = (zoom: number, duration: number = 1000) => {
    if (view.value) {
      view.value.animate({
        zoom,
        duration
      })
    }
  }

  // 地图操作方法
  const updateSize = () => {
    if (map.value) {
      map.value.updateSize()
    }
  }

  const render = () => {
    if (map.value) {
      map.value.render()
    }
  }

  const dispose = () => {
    if (map.value) {
      map.value.dispose()
      map.value = null
    }
    if (view.value) {
      view.value = null
    }
    layers.value = []
    controls.value = []
    ready.value = false
  }

  // 重置状态
  const reset = () => {
    dispose()
  }

  return {
    // 状态
    map,
    view,
    layers,
    controls,
    ready,
    
    // 计算属性
    mapState,
    hasMap,
    hasView,
    layerCount,
    controlCount,
    
    // 地图方法
    setMap,
    setView,
    addLayer,
    removeLayer,
    updateLayer,
    getLayer,
    showLayer,
    hideLayer,
    toggleLayer,
    
    // 控制方法
    addControl,
    removeControl,
    
    // 视图方法
    setCenter,
    setZoom,
    fitView,
    panTo,
    zoomTo,
    
    // 地图操作
    updateSize,
    render,
    dispose,
    reset
  }
})
