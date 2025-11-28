<template>
  <div 
    ref="toolbarRef"
    :class="toolbarClass"
    :style="toolbarStyle"
  >
    <MapControl
      v-for="control in controls"
      :key="control.id"
      v-bind="control.props"
      :position="control.position"
      @control:click="handleControlClick(control.id, $event)"
      @control:activate="handleControlActivate(control.id)"
      @control:deactivate="handleControlDeactivate(control.id)"
    >
      <template v-if="control.slot" #[control.slot]>
        <component :is="control.component" v-bind="control.componentProps" />
      </template>
    </MapControl>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import MapControl from '../atoms/MapControl.vue'
import type { MapComponentProps, MapComponentEmits, ToolbarControl } from '@/types/map/base'

// ToolbarControl 类型已从 base.ts 导入

interface Props extends MapComponentProps {
  controls: ToolbarControl[]
  position?: 'top' | 'bottom' | 'left' | 'right'
  orientation?: 'horizontal' | 'vertical'
  className?: string
  spacing?: number
}

interface Emits extends MapComponentEmits {
  (e: 'toolbar:control-click', controlId: string, event: MouseEvent): void
  (e: 'toolbar:control-activate', controlId: string): void
  (e: 'toolbar:control-deactivate', controlId: string): void
}

const props = withDefaults(defineProps<Props>(), {
  visible: true,
  disabled: false,
  position: 'top',
  orientation: 'horizontal',
  spacing: 8
})

const emit = defineEmits<Emits>()

const toolbarRef = ref<HTMLElement | null>(null)

const toolbarClass = computed(() => [
  'map-toolbar',
  `map-toolbar--${props.position}`,
  `map-toolbar--${props.orientation}`,
  props.className,
  {
    'map-toolbar--disabled': props.disabled,
    'map-toolbar--hidden': !props.visible
  }
])

const toolbarStyle = computed(() => ({
  gap: `${props.spacing}px`
}))

const handleControlClick = (controlId: string, event: MouseEvent) => {
  emit('toolbar:control-click', controlId, event)
}

const handleControlActivate = (controlId: string) => {
  emit('toolbar:control-activate', controlId)
}

const handleControlDeactivate = (controlId: string) => {
  emit('toolbar:control-deactivate', controlId)
}

// 暴露工具栏实例给父组件
defineExpose({
  toolbarRef,
  getControl: (controlId: string) => {
    return props.controls.find(control => control.id === controlId)
  },
  activateControl: (controlId: string) => {
    const control = props.controls.find(c => c.id === controlId)
    if (control) {
      control.active = true
    }
  },
  deactivateControl: (controlId: string) => {
    const control = props.controls.find(c => c.id === controlId)
    if (control) {
      control.active = false
    }
  }
})
</script>

<style scoped>
.map-toolbar {
  position: absolute;
  display: flex;
  z-index: 1000;
}

.map-toolbar--top {
  top: 0;
  left: 0;
  right: 0;
  justify-content: center;
}

.map-toolbar--bottom {
  bottom: 0;
  left: 0;
  right: 0;
  justify-content: center;
}

.map-toolbar--left {
  left: 0;
  top: 0;
  bottom: 0;
  flex-direction: column;
  align-items: flex-start;
}

.map-toolbar--right {
  right: 0;
  top: 0;
  bottom: 0;
  flex-direction: column;
  align-items: flex-end;
}

.map-toolbar--horizontal {
  flex-direction: row;
  align-items: center;
}

.map-toolbar--vertical {
  flex-direction: column;
  align-items: stretch;
}

.map-toolbar--disabled {
  pointer-events: none;
  opacity: 0.6;
}

.map-toolbar--hidden {
  display: none;
}
</style>
