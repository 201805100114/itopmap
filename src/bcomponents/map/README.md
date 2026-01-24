# 原子地图组件架构

## 概述

本目录包含重构后的原子地图组件，采用原子化设计原则，提供高度可复用和可组合的地图功能。

## 架构设计

### 原子化组件层次

```
src/components/map/
├── atoms/              # 原子组件 - 最小功能单元
│   ├── MapContainer.vue    # 地图容器
│   ├── MapControl.vue      # 地图控制按钮
│   └── MapLayer.vue        # 地图图层
├── molecules/          # 分子组件 - 原子组件组合
│   └── MapToolbar.vue      # 地图工具栏
├── organisms/          # 有机组件 - 完整功能组件
│   └── BaseMap.vue         # 基础地图
├── composables/        # 组合式函数 - 逻辑复用
│   ├── useMap.ts           # 地图核心逻辑
│   └── useMapLayers.ts     # 图层管理逻辑
└── examples/           # 使用示例
    └── MapExample.vue      # 组件使用示例
```

## 组件说明

### 原子组件 (Atoms)

#### MapContainer.vue
- **职责**: 提供地图容器基础功能
- **功能**: 容器尺寸管理、响应式调整、事件处理
- **Props**: width, height, className, visible, disabled
- **Events**: container:ready, container:resize

#### MapControl.vue
- **职责**: 提供地图控制按钮基础功能
- **功能**: 按钮渲染、位置管理、状态控制
- **Props**: icon, label, color, variant, size, position, zIndex
- **Events**: control:click, control:activate, control:deactivate

#### MapLayer.vue
- **职责**: 提供地图图层基础功能
- **功能**: 图层创建、属性管理、事件处理
- **Props**: layerId, layerType, source, opacity, zIndex, style
- **Events**: layer:ready, layer:click, layer:hover, layer:select

### 分子组件 (Molecules)

#### MapToolbar.vue
- **职责**: 组合多个地图控制按钮
- **功能**: 工具栏布局、控制管理、事件分发
- **Props**: controls, position, orientation, spacing
- **Events**: toolbar:control-click, toolbar:control-activate, toolbar:control-deactivate

### 有机组件 (Organisms)

#### BaseMap.vue
- **职责**: 提供完整的地图功能
- **功能**: 地图初始化、图层管理、工具栏集成
- **Props**: width, height, center, zoom, layers, toolbarControls
- **Events**: map:ready, map:resize, view:change

### 组合式函数 (Composables)

#### useMap.ts
- **职责**: 提供地图核心逻辑
- **功能**: 地图创建、状态管理、操作方法
- **返回值**: map, view, layers, ready, 各种操作方法

#### useMapLayers.ts
- **职责**: 提供图层管理逻辑
- **功能**: 图层创建、切换、管理
- **返回值**: layers, 各种图层操作方法

## 使用方式

### 基础使用

```vue
<template>
  <BaseMap
    :width="800"
    :height="600"
    :center="[104.065, 30.657]"
    :zoom="8"
    :layers="mapLayers"
    :toolbar-controls="toolbarControls"
    @map:ready="handleMapReady"
  />
</template>

<script setup>
import BaseMap from '@/components/map/organisms/BaseMap.vue'
import { useMapLayers } from '@/components/map/composables/useMapLayers'

const { layers: mapLayers, addBaseLayer } = useMapLayers()

const toolbarControls = [
  {
    id: 'zoom-in',
    position: 'top-right',
    props: { icon: 'mdi-plus', label: '放大', eventName: '地图:放大' }
  }
]

const handleMapReady = (map) => {
  console.log('地图已准备就绪:', map)
}
</script>
```

### 自定义组合

```vue
<template>
  <MapContainer :width="800" :height="600" @container:ready="handleContainerReady">
    <MapLayer
      v-for="layer in layers"
      :key="layer.id"
      :layer-id="layer.id"
      :layer-type="layer.type"
      :source="layer.source"
    />
    
    <MapToolbar :controls="controls" position="top" />
  </MapContainer>
</template>

<script setup>
import MapContainer from '@/components/map/atoms/MapContainer.vue'
import MapLayer from '@/components/map/atoms/MapLayer.vue'
import MapToolbar from '@/components/map/molecules/MapToolbar.vue'
</script>
```

## 状态管理

使用 Pinia store 进行统一的状态管理：

```typescript
import { useMapStore } from '@/stores/map'

const mapStore = useMapStore()

// 访问状态
const map = mapStore.map
const layers = mapStore.layers

// 操作方法
mapStore.addLayer(layerConfig)
mapStore.removeLayer(layerId)
mapStore.setCenter([lng, lat])
mapStore.setZoom(zoom)
```

## 类型定义

所有组件都有完整的 TypeScript 类型定义：

```typescript
import type { MapLayerConfig, ToolbarControl } from '@/types/map/base'
```

## 优势

1. **原子化设计**: 组件职责单一，易于维护和测试
2. **高度可复用**: 原子组件可在不同场景中复用
3. **灵活组合**: 可根据需求自由组合组件
4. **类型安全**: 完整的 TypeScript 类型支持
5. **状态统一**: 使用 Pinia 进行统一状态管理
6. **逻辑分离**: 业务逻辑与UI组件分离

## 迁移指南

从旧的地图组件迁移到新的原子组件：

1. 替换 `OpenlayerMap.vue` 为 `BaseMap.vue`
2. 使用 `useMapLayers` 管理图层
3. 使用 `useMap` 管理地图状态
4. 重构控制按钮为 `MapControl` 组件
5. 使用 `MapToolbar` 组合控制按钮

## 注意事项

1. 确保正确导入 OpenLayers 相关依赖
2. 配置正确的 API 密钥和 URL
3. 根据项目需求调整组件样式
4. 注意组件的生命周期管理
