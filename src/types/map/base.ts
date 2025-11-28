// 基础地图类型定义，避免循环依赖

export interface MapComponentProps {
  map?: any
  visible?: boolean
  disabled?: boolean
}

export interface MapComponentEmits {
  (e: 'update:map', map: any): void
  (e: 'layer:add', layer: any): void
  (e: 'layer:remove', layerId: string): void
  (e: 'layer:click', event: any): void
  (e: 'layer:hover', event: any): void
  (e: 'layer:select', features: any[]): void
}

export interface BaseLayer {
  layer: any
  visible: boolean
  source?: any
}

export interface MapLayerConfig extends BaseLayer {
  id: string
  type: 'tile' | 'vector' | 'image' | 'wms' | 'wmts'
  selectable?: boolean
  hoverable?: boolean
  opacity?: number
  zIndex?: number
  style?: any
}

export interface ToolbarControl {
  id: string
  position: 'top-left' | 'top-right' | 'bottom-left' | 'bottom-right' | 'top-center' | 'bottom-center'
  props: Record<string, any>
  component?: any
  componentProps?: Record<string, any>
  slot?: string
  active?: boolean
}
