<script setup lang="ts">
import { ref, computed } from 'vue';
import { useRoute } from 'vue-router';
import Dataselect from './components/Dataselect.vue';
import ROIDetail from './components/ROIDetail.vue';
import ProductDesc from './components/ProductDesc.vue'
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';

const tab = ref(null);
const route = useRoute();
const store = useEcomStore();

const productType = computed(() => {
  const productId = Number(route.params.id);
  const product = store.products.find((p: any) => p.id === productId);
  return product?.type || 'standard';
});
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
        <Dataselect :product-type="productType" />
      </v-window-item>
    </v-window>
  </div>
</template>
