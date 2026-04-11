<script setup lang="ts">
import { ref, computed } from 'vue';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import StepFirst from './steps/StepFirst.vue';
import StepSecond from './steps/StepSecond.vue';
import Payment from './steps/Payment.vue';
import { useI18n } from 'vue-i18n';
import { CreditCardIcon, UserIcon } from 'vue-tabler-icons';

const { t } = useI18n();

const store = useEcomStore();
const getCart = computed(() => {
  return store.cart;
});
const tab = ref('tab-1');
function changeTab(e: string) {
  tab.value = e;
}
</script>
<template>
  <v-card class="withbg" variant="outlined">
    <v-card-text>
      <v-tabs v-model="tab" color="primary" class="customTab">
        <v-tab value="tab-1" rounded="md" class="mb-3 mx-2 text-left" height="70">
          <UserIcon stroke-width="1.5" width="20" class="v-icon--start" />
          <div>
            <div>{{ $t('Order Information') }}</div>
            <span class="text-subtitle-2 text-lightText text-medium-emphasis font-weight-medium d-block">{{ $t('Fill in and Verify') }}</span>
          </div>
        </v-tab>

        <!-- <v-tab value="tab-2" rounded="md" class="mb-3 mx-2 text-left" height="70" :disabled="store.cart.length < 1">
          <FileDescriptionIcon stroke-width="1.5" width="20" class="v-icon--start" />
          <div>
            <div>收货信息</div>
            <span class="text-subtitle-2 text-lightText text-medium-emphasis font-weight-medium d-block"> 填写收件信息 </span>
          </div>
        </v-tab> -->

        <v-tab value="tab-3" rounded="md" class="mb-3 mx-2 text-left" height="70" :disabled="store.cart.length < 1">
          <CreditCardIcon stroke-width="1.5" width="20" class="v-icon--start" />
          <div>
            <div>{{ $t('Payment Method') }}</div>
            <span class="text-subtitle-2 text-lightText text-medium-emphasis font-weight-medium d-block"> {{$t('Add & Update Card')}} </span>
          </div>
        </v-tab>
      </v-tabs>
      <v-window v-model="tab">
        <v-window-item value="tab-1" class="pa-1">
          <StepFirst />
          <v-row class="mt-3 justify-end">
              <v-col cols="auto">
                  <v-btn color="primary" variant="tonal" to="/ecommerce/products" style="margin-right: 20px;">{{ $t('Continue Shopping') }}</v-btn>
                  <v-btn color="primary" @click="changeTab('tab-3')" v-if="store.cart.length >= 1">{{ $t('Go to checkout') }}</v-btn>
              </v-col>
          </v-row>

        </v-window-item>
        <v-window-item value="tab-2" class="pa-1">
          <StepSecond />
          <v-row class="mt-3">
            <v-col cols="6">
              <v-btn color="primary" variant="tonal" @click="changeTab('tab-1')">Back</v-btn>
            </v-col>
            <v-col cols="6" class="text-right">
              <v-btn color="primary" @click="changeTab('tab-3')">Place an Order</v-btn>
            </v-col>
          </v-row>
        </v-window-item>
        <v-window-item value="tab-3" class="pa-1">
          <Payment />
        </v-window-item>
      </v-window>
    </v-card-text>
  </v-card>
</template>
<style lang="scss">
.customTab {
  min-height: 68px;
}
</style>
