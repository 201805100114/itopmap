import type { Map, View } from 'ol'
import type { BaseLayer } from './index'

// 基础地图组件属性接口
export interface MapComponentProps {
  map?: Map | null
  visible?: boolean
  disabled?: boolean
}

// 基础地图组件事件接口
export interface MapComponentEmits {
  (e: 'update:map', map: Map): void
  (e: 'layer:add', layer: BaseLayer): void
  (e: 'layer:remove', layerId: string): void
  (e: 'layer:click', event: any): void
  (e: 'layer:hover', event: any): void
  (e: 'layer:select', features: any[]): void
}

// 地图容器组件属性
export interface MapContainerProps extends MapComponentProps {
  width?: string | number
  height?: string | number
  className?: string
}

// 地图容器组件事件
export interface MapContainerEmits extends MapComponentEmits {
  (e: 'container:ready', element: HTMLElement): void
  (e: 'container:resize', size: { width: number; height: number }): void
}

// 地图控制组件属性
export interface MapControlProps extends MapComponentProps {
  icon?: string
  label?: string
  color?: string
  variant?: 'flat' | 'text' | 'elevated' | 'tonal' | 'outlined' | 'plain'
  size?: 'x-small' | 'small' | 'default' | 'large' | 'x-large'
  loading?: boolean
  eventName?: string
  eventPayload?: unknown
  position?: 'top-left' | 'top-right' | 'bottom-left' | 'bottom-right' | 'top-center' | 'bottom-center'
  className?: string
  zIndex?: number
}

// 地图控制组件事件
export interface MapControlEmits extends MapComponentEmits {
  (e: 'control:click', event: MouseEvent): void
  (e: 'control:activate'): void
  (e: 'control:deactivate'): void
}

// 地图图层组件属性
export interface MapLayerProps extends MapComponentProps {
  layerId: string
  layerType: 'tile' | 'vector' | 'image' | 'wms' | 'wmts'
  source: any
  opacity?: number
  zIndex?: number
  style?: any
  selectable?: boolean
  hoverable?: boolean
}

// 地图图层组件事件
export interface MapLayerEmits extends MapComponentEmits {
  (e: 'layer:ready', layer: any): void
  (e: 'layer:click', event: any): void
  (e: 'layer:hover', event: any): void
  (e: 'layer:select', features: any[]): void
}

// 地图工具栏控制项
export interface ToolbarControl {
  id: string
  position: 'top-left' | 'top-right' | 'bottom-left' | 'bottom-right' | 'top-center' | 'bottom-center'
  props: Record<string, any>
  component?: any
  componentProps?: Record<string, any>
  slot?: string
  active?: boolean
}

// 地图工具栏组件属性
export interface MapToolbarProps extends MapComponentProps {
  controls: ToolbarControl[]
  position?: 'top' | 'bottom' | 'left' | 'right'
  orientation?: 'horizontal' | 'vertical'
  className?: string
  spacing?: number
}

// 地图工具栏组件事件
export interface MapToolbarEmits extends MapComponentEmits {
  (e: 'toolbar:control-click', controlId: string, event: MouseEvent): void
  (e: 'toolbar:control-activate', controlId: string): void
  (e: 'toolbar:control-deactivate', controlId: string): void
}

// 基础地图组件属性
export interface BaseMapProps extends MapComponentProps {
  width?: string | number
  height?: string | number
  center?: [number, number]
  zoom?: number
  projection?: string
  maxZoom?: number
  minZoom?: number
  layers?: MapLayerConfig[]
  toolbarControls?: ToolbarControl[]
  toolbarPosition?: 'top' | 'bottom' | 'left' | 'right'
  toolbarOrientation?: 'horizontal' | 'vertical'
  toolbarVisible?: boolean
  toolbarDisabled?: boolean
  showControls?: boolean
  controls?: any[]
  className?: string
}

// 基础地图组件事件
export interface BaseMapEmits extends MapComponentEmits {
  (e: 'map:ready', map: Map): void
  (e: 'map:resize', size: { width: number; height: number }): void
  (e: 'view:change', view: View): void
  (e: 'toolbar:control-click', controlId: string, event: MouseEvent): void
  (e: 'toolbar:control-activate', controlId: string): void
  (e: 'toolbar:control-deactivate', controlId: string): void
}

// 地图图层配置
export interface MapLayerConfig extends BaseLayer {
  id: string
  type: 'tile' | 'vector' | 'image' | 'wms' | 'wmts'
  selectable?: boolean
  hoverable?: boolean
}

// 地图状态接口
export interface MapState {
  map: Map | null
  view: View | null
  layers: MapLayerConfig[]
  controls: any[]
  ready: boolean
}

// 地图配置接口
export interface MapConfig {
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
