<script setup lang="ts">
import { ref, onMounted, computed } from 'vue';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import OrderSummaryVue from './OrderSummary.vue';
import AddressCard from './AddressCard.vue';
import AddCard from './AddCard.vue';
import Thankyou from './Thankyou.vue';
import { useI18n } from 'vue-i18n';
// import Productimg from 'src/components/apps/ecommrece/detail/Productimg.vue';

const { t } = useI18n();

const payment = ref('paypal');
const dialog = ref(false);
const thankyou = ref(false);

const delivery = ref('free');

const store = useEcomStore();
onMounted(() => {
  store.fetchAddress();
});

const getCart = computed(() => {
  return store.cart;
});
</script>

<template>
  <!-- <v-row class="mt-5"> -->
  <v-row>
    <v-col cols="6">
      <div>
      <h4 class="text-h5 mb-4">{{ $t("订单概要") }}</h4>
      </div>
      <v-row>
        <v-col lg="12" md="12" cols="12" >
          <OrderSummaryVue/>
        </v-col>
        <v-col lg="12">
          <div class="p-3">
            <OrderSummary />
          </div>
        </v-col>
      </v-row>
    </v-col>
    <v-col cols="6">
      <!-- 支付方式 -->
      <h4 class="text-h5 mb-4" style="margin-bottom: 28px !important;">{{ $t('Payment Method') }}</h4>
      <v-radio-group v-model="payment">
        <v-row>
          <!-- 微信支付 -->
          <v-col cols="12" sm="6">
            <div class="py-5 px-4 border rounded-md mb-6">
              <v-radio value="paypal" color="primary" class="label-op-1">
                <template v-slot:label>
                  <div class="d-flex align-center w-100">
                    <div>
                      <h4 class="text-h5 mb-1">{{ $t('WeChat Pay') }}</h4>
                    </div>
                    <div class="ml-auto">
                      <img src="@/assets/images/icons/icon-wechatpay.png" height="30" alt="img" />
                    </div>
                  </div>
                </template>
              </v-radio>
            </div>
          </v-col>
          <!-- 支付宝支付 -->
          <v-col cols="12" sm="6">
            <div class="py-5 px-4 border rounded-md mb-6">
              <v-radio value="credit" color="primary" class="label-op-1">
                <template v-slot:label>
                  <div class="d-flex align-center w-100">
                    <div>
                      <h4 class="text-h5 mb-1">{{ $t('Alipay payment') }}</h4>
                    </div>
                    <div class="ml-auto">
                      <img src="@/assets/images/icons/icon-alipay.png" height="30" alt="img" />
                    </div>
                  </div>
                </template>
              </v-radio>
            </div>
           </v-col>
           <!-- 信用卡支付
          <v-col cols="12" sm="4">
            <div class="py-5 px-4 border rounded-md mb-6">
              <v-radio value="cash" color="primary" class="label-op-1">
                <template v-slot:label>
                  <div class="d-flex align-center w-100">
                    <div>
                      <h4 class="text-h5 mb-1">{{ $t('信用卡支付') }}</h4>
                    </div>
                    <div class="ml-auto">
                      <img src="@/assets/images/icons/icon-cod.png" height="30"  alt="img" />
                    </div>
                  </div>
                </template>
              </v-radio>
            </div>
          </v-col> -->
        </v-row>
      </v-radio-group>
      <!-- 支付按钮 -->
    <v-row>  
      <v-col cols="12">
      <div class="d-flex justify-end align-end">
        <v-btn color="primary" @click="thankyou = true">{{ $t('Submit Order') }}</v-btn>
        <!-- Modal -->
        <v-dialog max-width="750">
          <Thankyou />
        </v-dialog>
      </div>
    </v-col>
  </v-row>
    </v-col>
  </v-row>
</template>

<style lang="scss">
.object-card {
  position: relative;
  background-color: rgba(var(--v-theme-primary), 0.9);
  &.object-secondary {
    background-color: rgba(var(--v-theme-secondary), 0.9);
    &:before {
      background-color: rgb(var(--v-theme-secondary200));
    }
    &:after {
      background-color: rgb(var(--v-theme-darksecondary));
    }
    .top-object {
      &::after {
        background-color: rgb(var(--v-theme-secondary));
      }
    }
  }
  &:before {
    content: '';
    position: absolute;
    background-color: rgb(var(--v-theme-primary200));
    width: 60px;
    height: 60px;
    border-radius: 50%;
    right: -20px;
    bottom: 0px;
  }
  &::after {
    content: '';
    position: absolute;
    background-color: rgb(var(--v-theme-darkprimary));
    width: 60px;
    height: 60px;
    border-radius: 50%;
    right: 12px;
    bottom: -30px;
  }
}

.top-object {
  &::after {
    content: '';
    position: absolute;
    background-color: rgb(var(--v-theme-primary));
    width: 75px;
    height: 75px;
    border-radius: 50%;
    top: -25px;
    left: -25px;
  }
}
html .label-op-1 label {
  opacity: 1 !important;
}
</style>
