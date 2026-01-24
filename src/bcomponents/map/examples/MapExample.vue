<template>
  <div class="map-example">
    <h2>重构后的原子地图组件示例</h2>
    
    <!-- 基础地图组件 -->
    <BaseMap
      ref="mapRef"
      :width="800"
      :height="600"
      :center="[104.065, 30.657]"
      :zoom="8"
      :layers="mapLayers"
      :toolbar-controls="toolbarControls"
      toolbar-position="top"
      toolbar-orientation="horizontal"
      class="example-map"
      @map:ready="handleMapReady"
      @toolbar:control-click="handleControlClick"
    >
      <!-- 自定义内容插槽 -->
      <template #default="{ map, view }">
        <div class="map-info">
          <p>地图已加载: {{ map ? '是' : '否' }}</p>
          <p>视图中心: {{ view?.getCenter()?.join(', ') }}</p>
          <p>缩放级别: {{ view?.getZoom() }}</p>
        </div>
      </template>
    </BaseMap>
    
    <!-- 控制面板 -->
    <div class="control-panel">
      <h3>图层控制</h3>
      <div class="layer-controls">
        <v-btn
          v-for="layer in mapLayers"
          :key="layer.id"
          :color="layer.visible ? 'primary' : 'default'"
          :variant="layer.visible ? 'elevated' : 'outlined'"
          @click="toggleLayer(layer.id)"
        >
          {{ layer.id }}
        </v-btn>
      </div>
      
      <h3>底图切换</h3>
      <div class="base-layer-controls">
        <v-btn
          v-for="baseLayer in ['osm', 'esri', 'bing', 'google', 'stamen']"
          :key="baseLayer"
          :color="getVisibleBaseLayer()?.id === baseLayer ? 'primary' : 'default'"
          :variant="getVisibleBaseLayer()?.id === baseLayer ? 'elevated' : 'outlined'"
          @click="switchBaseLayer(baseLayer)"
        >
          {{ baseLayer.toUpperCase() }}
        </v-btn>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import BaseMap from '../organisms/BaseMap.vue'
import { useMapLayers } from '../composables/useMapLayers'
import type { MapLayerConfig, ToolbarControl } from '@/types/map/base'

// 地图引用
const mapRef = ref<InstanceType<typeof BaseMap> | null>(null)

// 使用图层管理组合式函数
const {
  layers: mapLayers,
  addBaseLayer,
  addVectorLayer,
  switchBaseLayer,
  getVisibleBaseLayer,
  initializeDefaultLayers,
  toggleLayer
} = useMapLayers()

// 工具栏控制配置
const toolbarControls: ToolbarControl[] = [
  {
    id: 'zoom-in',
    position: 'top-right',
    props: {
      icon: 'mdi-plus',
      label: '放大',
      color: 'primary',
      eventName: '地图:放大'
    }
  },
  {
    id: 'zoom-out',
    position: 'top-right',
    props: {
      icon: 'mdi-minus',
      label: '缩小',
      color: 'primary',
      eventName: '地图:缩小'
    }
  },
  {
    id: 'layer-switcher',
    position: 'top-left',
    props: {
      icon: 'mdi-layers',
      label: '图层',
      color: 'secondary'
    }
  },
  {
    id: 'draw',
    position: 'bottom-left',
    props: {
      icon: 'mdi-pencil',
      label: '绘制',
      color: 'success',
      eventName: '绘制:开始'
    }
  }
]

// 处理地图准备就绪
const handleMapReady = (map: any) => {
  console.log('地图已准备就绪:', map)
  
  // 初始化默认图层
  initializeDefaultLayers()
  
  // 添加一些示例矢量图层
  addVectorLayer({
    id: 'sample-vector',
    visible: true,
    zIndex: 10,
    selectable: true,
    hoverable: true
  })
}

// 处理工具栏控制点击
const handleControlClick = (controlId: string, event: MouseEvent) => {
  console.log('控制按钮点击:', controlId, event)
  
  switch (controlId) {
    case 'zoom-in':
      if (mapRef.value?.map) {
        const currentZoom = mapRef.value.view?.getZoom() || 0
        mapRef.value.view?.setZoom(currentZoom + 1)
      }
      break
    case 'zoom-out':
      if (mapRef.value?.map) {
        const currentZoom = mapRef.value.view?.getZoom() || 0
        mapRef.value.view?.setZoom(currentZoom - 1)
      }
      break
    case 'layer-switcher':
      // 切换图层面板显示
      console.log('切换图层面板')
      break
    case 'draw':
      // 开始绘制模式
      console.log('开始绘制')
      break
  }
}

onMounted(() => {
  console.log('地图示例组件已挂载')
})
</script>

<style scoped>
.map-example {
  padding: 20px;
}

.example-map {
  border: 2px solid #e0e0e0;
  border-radius: 8px;
  margin-bottom: 20px;
}

.map-info {
  position: absolute;
  top: 10px;
  left: 10px;
  background: rgba(255, 255, 255, 0.9);
  padding: 10px;
  border-radius: 4px;
  font-size: 12px;
  z-index: 1000;
}

.control-panel {
  background: #f5f5f5;
  padding: 20px;
  border-radius: 8px;
}

.layer-controls,
.base-layer-controls {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

h3 {
  margin-bottom: 10px;
  color: #333;
}
</style>
