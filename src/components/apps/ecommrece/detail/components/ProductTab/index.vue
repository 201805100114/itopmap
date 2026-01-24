<script setup lang="ts">
import { ref } from 'vue';
import Dataselect from './components/Dataselect.vue';
import ROIDetail from './components/ROIDetail.vue';
import ProductDesc from './components/ProductDesc.vue'

const tab = ref(null);
</script>

<template>
  <v-tabs v-model="tab" color="primary" class="mt-8 border-bottom">
    <v-tab value="one">{{ $t('Detailed Description') }}</v-tab>
    <v-tab value="two">{{ $t('Parameter Selection') }}</v-tab>
  </v-tabs>
  <div class="mt-5">
    <v-window v-model="tab">
      <v-window-item value="one">
        <ProductDesc />
      </v-window-item>
      <v-window-item value="two">
        <ROIDetail />
        <Dataselect />
      </v-window-item>
    </v-window>
  </div>
</template>
