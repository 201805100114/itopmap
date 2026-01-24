<template>
  <div 
    ref="containerRef" 
    :class="containerClass"
    :style="containerStyle"
  >
    <slot />
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import type { MapComponentProps, MapComponentEmits } from '@/types/map/base'

interface Props extends MapComponentProps {
  width?: string | number
  height?: string | number
  className?: string
}

interface Emits extends MapComponentEmits {
  (e: 'container:ready', element: HTMLElement): void
  (e: 'container:resize', size: { width: number; height: number }): void
}

const props = withDefaults(defineProps<Props>(), {
  width: '100%',
  height: '100%',
  className: '',
  visible: true,
  disabled: false
})

const emit = defineEmits<Emits>()

const containerRef = ref<HTMLElement | null>(null)

const containerClass = computed(() => [
  'map-container',
  props.className,
  {
    'map-container--disabled': props.disabled,
    'map-container--hidden': !props.visible
  }
])

const containerStyle = computed(() => ({
  width: typeof props.width === 'number' ? `${props.width}px` : props.width,
  height: typeof props.height === 'number' ? `${props.height}px` : props.height
}))

let resizeObserver: ResizeObserver | null = null

onMounted(() => {
  if (containerRef.value) {
    emit('container:ready', containerRef.value)
    
    // 监听容器尺寸变化
    resizeObserver = new ResizeObserver((entries) => {
      for (const entry of entries) {
        const { width, height } = entry.contentRect
        emit('container:resize', { width, height })
      }
    })
    resizeObserver.observe(containerRef.value)
  }
})

onUnmounted(() => {
  if (resizeObserver) {
    resizeObserver.disconnect()
  }
})

// 暴露容器元素给父组件
defineExpose({
  containerRef
})
</script>

<style scoped>
.map-container {
  position: relative;
  overflow: hidden;
}

.map-container--disabled {
  pointer-events: none;
  opacity: 0.6;
}

.map-container--hidden {
  display: none;
}
</style>
