<template>
  <!-- 地图图层组件，通常不渲染可见内容 -->
  <div v-if="false" ref="layerRef" />
</template>

<script setup lang="ts">
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { Tile as TileLayer, Vector as VectorLayer } from 'ol/layer'
import type { MapComponentProps, MapComponentEmits, BaseLayer } from '@/types/map/base'

interface Props extends MapComponentProps {
  // 图层属性
  layerId: string
  layerType: 'tile' | 'vector' | 'image' | 'wms' | 'wmts'
  source: any
  opacity?: number
  zIndex?: number
  
  // 样式属性
  style?: any
  visible?: boolean
  
  // 交互属性
  selectable?: boolean
  hoverable?: boolean
}

interface Emits extends MapComponentEmits {
  (e: 'layer:ready', layer: any): void
  (e: 'layer:click', event: any): void
  (e: 'layer:hover', event: any): void
  (e: 'layer:select', features: any[]): void
}

const props = withDefaults(defineProps<Props>(), {
  visible: true,
  disabled: false,
  opacity: 1,
  zIndex: 0,
  selectable: false,
  hoverable: false
})

const emit = defineEmits<Emits>()

const layerRef = ref<HTMLElement | null>(null)
const layer = ref<any>(null)

const layerConfig = computed(() => ({
  source: props.source,
  opacity: props.opacity,
  zIndex: props.zIndex,
  visible: props.visible && !props.disabled,
  style: props.style
}))

// 创建图层
const createLayer = () => {
  if (!props.source) return null

  let newLayer: any

  switch (props.layerType) {
    case 'tile':
      newLayer = new TileLayer(layerConfig.value)
      break
    case 'vector':
      newLayer = new VectorLayer(layerConfig.value)
      break
    default:
      console.warn(`Unsupported layer type: ${props.layerType}`)
      return null
  }

  // 添加图层ID用于管理
  newLayer.set('id', props.layerId)
  
  return newLayer
}

// 监听配置变化
watch(layerConfig, (newConfig) => {
  if (layer.value) {
    Object.keys(newConfig).forEach(key => {
      if (key === 'source') {
        layer.value.setSource(newConfig[key])
      } else {
        layer.value.set(key, newConfig[key])
      }
    })
  }
}, { deep: true })

// 监听可见性变化
watch(() => props.visible, (visible) => {
  if (layer.value) {
    layer.value.setVisible(visible && !props.disabled)
  }
})

// 监听禁用状态变化
watch(() => props.disabled, (disabled) => {
  if (layer.value) {
    layer.value.setVisible(props.visible && !disabled)
  }
})

onMounted(() => {
  const newLayer = createLayer()
  if (newLayer) {
    layer.value = newLayer
    emit('layer:ready', newLayer)
  }
})

onUnmounted(() => {
  if (layer.value) {
    layer.value.dispose?.()
    layer.value = null
  }
})

// 暴露图层实例给父组件
defineExpose({
  layer,
  layerId: props.layerId,
  show: () => {
    if (layer.value) {
      layer.value.setVisible(true)
    }
  },
  hide: () => {
    if (layer.value) {
      layer.value.setVisible(false)
    }
  },
  toggle: () => {
    if (layer.value) {
      layer.value.setVisible(!layer.value.getVisible())
    }
  }
})
</script>
