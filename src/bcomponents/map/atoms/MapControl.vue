<template>
  <div 
    ref="controlRef"
    :class="controlClass"
    :style="controlStyle"
    @click="handleClick"
  >
    <slot>
      <v-btn
        :icon="icon"
        :color="color"
        :variant="variant"
        :size="size"
        :disabled="disabled"
        :loading="loading"
      >
        <v-icon v-if="icon">{{ icon }}</v-icon>
        <span v-if="label">{{ label }}</span>
      </v-btn>
    </slot>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import type { MapComponentProps, MapComponentEmits } from '@/types/map/base'
import { initGlobalMapHub } from '@/utils/mapHub'

interface Props extends MapComponentProps {
  // 控制按钮属性
  icon?: string
  label?: string
  color?: string
  variant?: 'flat' | 'text' | 'elevated' | 'tonal' | 'outlined' | 'plain'
  size?: 'x-small' | 'small' | 'default' | 'large' | 'x-large'
  loading?: boolean
  eventName?: string
  eventPayload?: unknown
  
  // 位置属性
  position?: 'top-left' | 'top-right' | 'bottom-left' | 'bottom-right' | 'top-center' | 'bottom-center'
  
  // 样式属性
  className?: string
  zIndex?: number
}

interface Emits extends MapComponentEmits {
  (e: 'control:click', event: MouseEvent): void
  (e: 'control:activate'): void
  (e: 'control:deactivate'): void
}

const props = withDefaults(defineProps<Props>(), {
  visible: true,
  disabled: false,
  position: 'top-right',
  variant: 'elevated',
  size: 'default',
  zIndex: 1000
})

const emit = defineEmits<Emits>()

const controlRef = ref<HTMLElement | null>(null)

const controlClass = computed(() => [
  'map-control',
  `map-control--${props.position}`,
  props.className,
  {
    'map-control--disabled': props.disabled,
    'map-control--hidden': !props.visible,
    'map-control--active': false // 可以添加激活状态管理
  }
])

const controlStyle = computed(() => ({
  zIndex: props.zIndex
}))

const handleClick = (event: MouseEvent) => {
  if (props.disabled) return
  
  emit('control:click', event)
  emit('control:activate')

  if (props.eventName) {
    const hub = initGlobalMapHub()
    hub.emit(props.eventName, props.eventPayload ?? event)
  }
}

// 暴露控制元素给父组件
defineExpose({
  controlRef,
  activate: () => emit('control:activate'),
  deactivate: () => emit('control:deactivate')
})
</script>

<style scoped>
.map-control {
  position: absolute;
  margin: 8px;
}

.map-control--top-left {
  top: 0;
  left: 0;
}

.map-control--top-right {
  top: 0;
  right: 0;
}

.map-control--bottom-left {
  bottom: 0;
  left: 0;
}

.map-control--bottom-right {
  bottom: 0;
  right: 0;
}

.map-control--top-center {
  top: 0;
  left: 50%;
  transform: translateX(-50%);
}

.map-control--bottom-center {
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
}

.map-control--disabled {
  pointer-events: none;
  opacity: 0.6;
}

.map-control--hidden {
  display: none;
}

.map-control--active {
  background-color: var(--v-theme-primary);
  color: white;
}
</style>
