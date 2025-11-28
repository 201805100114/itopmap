<script setup lang="ts">
import { ref } from 'vue';
import ProductDescription from './ProductCustomize.vue';
import Dataselect from './Dataselect.vue';
import ROIDetail from './ROIDetail.vue';

import { useI18n } from 'vue-i18n';
import Productdec from '@/views/apps/eCommerce/Productdec.vue'

const { t } = useI18n();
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
        
        <!-- <ProductDescription /> -->
        <Productdec/>
      </v-window-item>
      <v-window-item value="two">
        <ROIDetail/>
        <Dataselect/>
      </v-window-item>
    </v-window>
  </div>
</template>
