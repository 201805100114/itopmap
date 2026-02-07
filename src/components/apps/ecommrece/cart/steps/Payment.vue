<script setup lang="ts">
import { ref, onMounted, computed } from 'vue';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import OrderSummaryVue from './OrderSummary.vue';
import AddressCard from './AddressCard.vue';
import AddCard from './AddCard.vue';
import Thankyou from './Thankyou.vue';
import { useI18n } from 'vue-i18n';
import { orderApi } from '@/api';
import { useEcommerceRoiStore } from '@/stores/apps/eCommerce/roi';
import { currentDrawingRoiArea } from '@/stores/form';
// import Productimg from 'src/components/apps/ecommrece/detail/Productimg.vue';

const { t } = useI18n();

const payment = ref('paypal');
const thankyou = ref(false);
const submitting = ref(false);
const submitError = ref('');

const delivery = ref('free');

const store = useEcomStore();
const roiStore = useEcommerceRoiStore();
const formStore = currentDrawingRoiArea();
onMounted(() => {
  store.fetchAddress();
});

const getCart = computed(() => {
  return store.cart;
});

const handleSubmitOrder = async () => {
  submitError.value = '';
  if (!store.cart || store.cart.length === 0) {
    submitError.value = t('Cart is empty');
    return;
  }
  submitting.value = true;
  try {
    store.setPaymentMethod(payment.value);
    store.getsubTotal();
    store.getDiscount();
    store.getTotal();
      const payload = {
        items: store.cart.map((item: any) => ({
          productId: item.id,
          name: item.name,
          qty: item.qty,
          salePrice: item.salePrice,
          offerPrice: item.offerPrice
        })),
        shipping: {
          name: store.shippingName || '',
          phone: store.shippingPhone || '',
          email: store.shippingEmail || '',
          address: store.shippingAddress || ''
        },
        invoice: {
          title: store.invoiceTitle || '',
          taxId: store.invoiceTaxId || ''
        },
        paymentMethod: payment.value,
        roiGeojson: roiStore.roiGeojson || '',
        roiArea: formStore.getUserSubmittedOrderRoiArea || '',
        dateRange: store.selectedDateRange,
        modelSelection: store.selectedModelType
        ? { type: store.selectedModelType, value: store.selectedModelValue }
        : null,
      additionalRequirement: store.additionalRequirement || '',
      total: store.total,
      source: roiStore.roiGeojson ? 'roiworkspace' : 'product'
    };
    const res = await orderApi.createOrder(payload);
    if (res?.status === 'ok') {
      store.setLastOrderId(res?.data?.id ?? res?.data?.orderId ?? null);
      thankyou.value = true;
    } else {
      submitError.value = res?.message || t('Submit failed');
    }
  } catch (error: any) {
    submitError.value = error?.message || t('Submit failed');
  } finally {
    submitting.value = false;
  }
};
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
        <v-alert v-if="submitError" type="error" density="compact" variant="tonal" class="mb-3">
          {{ submitError }}
        </v-alert>
        <div class="d-flex justify-end align-end">
          <v-btn color="primary" :loading="submitting" :disabled="submitting" @click="handleSubmitOrder">
            {{ $t('Submit Order') }}
          </v-btn>
          <!-- Modal -->
          <v-dialog v-model="thankyou" max-width="750">
            <Thankyou :order-id="store.lastOrderId" />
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
