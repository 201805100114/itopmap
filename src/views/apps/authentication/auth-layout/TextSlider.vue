<script setup lang="ts">
import { ref } from 'vue';

type slideType = {
  title: string;
  description: string;
};

const slides = ref<slideType[]>([
  {
    title: '普惠型遥感AI技术',
    description: '我们提供易用的遥感人工智能技术，服务于个人及专业用户'
  },
  {
    title: '强大的技术实力',
    description: '结合遥感与AI, 提供高精度空间数据制图和分析'
  },
  {
    title: '端到端AI解决方案',
    description: '我们的iTopMap平台实现遥感数据的全面应用'
  }
]);
</script>
<template>
  <v-carousel cycle height="190" hide-delimiter-background class="custom-delimiter" :show-arrows="false">
    <!-- <template v-slot:delimiter-icon>
      <v-icon class="text-8">mdi-circle</v-icon>
    </template> -->
    <v-carousel-item v-for="(slide, i) in slides" :key="i" class="text-center">
      <h1 class="text-h1">{{ slide.title }}</h1>
      <p class="text-medium-emphasis text-subtitle-1">{{ slide.description }}</p>
    </v-carousel-item>
  </v-carousel>
</template>

<style lang="scss">
.custom-delimiter {
  .v-btn {
    font-size: 5px;
  }
}
</style>
