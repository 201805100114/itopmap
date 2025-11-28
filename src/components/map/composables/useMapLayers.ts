import { ref, computed } from 'vue'
import { Tile as TileLayer, Vector as VectorLayer } from 'ol/layer'
import { TileArcGISRest, BingMaps, TileJSON, XYZ, Stamen } from 'ol/source'
import { Vector as VectorSource } from 'ol/source'
import { useMapStore } from '@/stores/map'
import type { MapLayerConfig } from '@/types/map/base'

// 底图配置
const baseLayerConfigs = {
  osm: {
    id: 'osm',
    type: 'tile' as const,
    source: new TileJSON({
      url: 'https://api.maptiler.com/maps/basic-v2/tiles.json?key=Cu3bL37pjXVABGgRSQIg',
      tileSize: 512,
    }),
    visible: true,
    zIndex: 0
  },
  esri: {
    id: 'esri',
    type: 'tile' as const,
    source: new TileArcGISRest({
      crossOrigin: 'anonymous',
      projection: 'EPSG:4326',
      url: 'https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer'
    }),
    visible: false,
    zIndex: 0
  },
  bing: {
    id: 'bing',
    type: 'tile' as const,
    source: new BingMaps({
      key: 'Ap6C9v07RcZwF0c2xvFpgd6XPXzy6Azh_xLIGzzC-u7thP3C7vuRKB0-rNNXN_4M',
      imagerySet: 'RoadOnDemand',
    }),
    visible: false,
    zIndex: 0
  },
  google: {
    id: 'google',
    type: 'tile' as const,
    source: new XYZ({
      projection: 'EPSG:4326',
      crossOrigin: 'anonymous',
      url: 'https://mt0.google.com/vt/lyrs=s&hl=en&x={x}&y={y}&z={z}'
    }),
    visible: false,
    zIndex: 0
  },
  stamen: {
    id: 'stamen',
    type: 'tile' as const,
    source: new Stamen({
      layer: 'toner'
    }),
    visible: false,
    zIndex: 0
  }
}

export function useMapLayers() {
  const mapStore = useMapStore()
  
  // 创建底图图层
  const createBaseLayer = (layerType: keyof typeof baseLayerConfigs): MapLayerConfig => {
    const config = baseLayerConfigs[layerType]
    const layer = new TileLayer({
      source: config.source,
      visible: config.visible,
      zIndex: config.zIndex
    })
    
    return {
      ...config,
      layer
    }
  }

  // 创建矢量图层
  const createVectorLayer = (config: {
    id: string
    source?: VectorSource
    style?: any
    visible?: boolean
    zIndex?: number
    selectable?: boolean
    hoverable?: boolean
  }): MapLayerConfig => {
    const source = config.source || new VectorSource()
    const layer = new VectorLayer({
      source,
      style: config.style,
      visible: config.visible ?? true,
      zIndex: config.zIndex ?? 1
    })
    
    return {
      id: config.id,
      type: 'vector',
      layer,
      visible: config.visible ?? true,
      zIndex: config.zIndex ?? 1,
      selectable: config.selectable ?? false,
      hoverable: config.hoverable ?? false
    }
  }

  // 添加底图
  const addBaseLayer = (layerType: keyof typeof baseLayerConfigs) => {
    const layerConfig = createBaseLayer(layerType)
    mapStore.addLayer(layerConfig)
    return layerConfig
  }

  // 添加矢量图层
  const addVectorLayer = (config: Parameters<typeof createVectorLayer>[0]) => {
    const layerConfig = createVectorLayer(config)
    mapStore.addLayer(layerConfig)
    return layerConfig
  }

  // 切换底图
  const switchBaseLayer = (layerType: keyof typeof baseLayerConfigs) => {
    // 隐藏所有底图
    Object.keys(baseLayerConfigs).forEach(key => {
      const layer = mapStore.getLayer(key)
      if (layer) {
        mapStore.hideLayer(key)
      }
    })
    
    // 显示选中的底图
    const layer = mapStore.getLayer(layerType)
    if (layer) {
      mapStore.showLayer(layerType)
    } else {
      addBaseLayer(layerType)
    }
  }

  // 获取当前可见的底图
  const getVisibleBaseLayer = () => {
    return mapStore.layers.find(layer => 
      Object.keys(baseLayerConfigs).includes(layer.id) && layer.visible
    )
  }

  // 初始化默认底图
  const initializeDefaultLayers = () => {
    // 添加OSM作为默认底图
    addBaseLayer('osm')
  }

  // 图层管理方法
  const showLayer = (layerId: string) => {
    mapStore.showLayer(layerId)
  }

  const hideLayer = (layerId: string) => {
    mapStore.hideLayer(layerId)
  }

  const toggleLayer = (layerId: string) => {
    mapStore.toggleLayer(layerId)
  }

  const removeLayer = (layerId: string) => {
    mapStore.removeLayer(layerId)
  }

  const updateLayerOpacity = (layerId: string, opacity: number) => {
    mapStore.updateLayer(layerId, { opacity })
  }

  const updateLayerZIndex = (layerId: string, zIndex: number) => {
    mapStore.updateLayer(layerId, { zIndex })
  }

  // 计算属性
  const layers = computed(() => mapStore.layers)
  const visibleLayers = computed(() => 
    mapStore.layers.filter(layer => layer.visible)
  )
  const baseLayers = computed(() => 
    mapStore.layers.filter(layer => 
      Object.keys(baseLayerConfigs).includes(layer.id)
    )
  )
  const vectorLayers = computed(() => 
    mapStore.layers.filter(layer => layer.type === 'vector')
  )

  return {
    // 状态
    layers,
    visibleLayers,
    baseLayers,
    vectorLayers,
    
    // 创建方法
    createBaseLayer,
    createVectorLayer,
    
    // 添加方法
    addBaseLayer,
    addVectorLayer,
    
    // 管理方法
    switchBaseLayer,
    getVisibleBaseLayer,
    initializeDefaultLayers,
    showLayer,
    hideLayer,
    toggleLayer,
    removeLayer,
    updateLayerOpacity,
    updateLayerZIndex
  }
}
