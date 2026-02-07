<script setup lang="ts">
import { computed } from 'vue';
import { useI18n } from 'vue-i18n';
import completed from '@/assets/images/e-commerce/completed.png';

const { t } = useI18n();

const props = defineProps<{
  orderId?: string | number | null;
}>();

const orderIdText = computed(() => props.orderId ?? 'N/A');

const downloadInvoice = () => {
  const content = `Order ID: ${orderIdText.value}`;
  const blob = new Blob([content], { type: 'text/plain' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = `invoice-${orderIdText.value}.txt`;
  link.click();
  URL.revokeObjectURL(url);
};
</script>

<template>
  <v-card>
    <v-card-item class="py-8 text-center">
      <h1 class="text-h1">{{ $t('Thank you for order') }}</h1>
      <p class="text-medium-emphasis mt-3 mb-2">{{ $t('Order processing notice') }}</p>
      <p>
        {{ $t('Your order id') }}:
        <span class="text-primary">{{ orderIdText }}</span>
      </p>
      <img :src="completed" alt="Thankyou" class="w-100 my-6" />
      <small class="text-medium-emphasis">{{ $t('Order help text') }}</small><br />
      <span class="text-error">(555) 492-2175</span>
      <div class="d-sm-flex align-center justify-center gap-3 mt-5 mb-5">
        <v-btn color="primary" variant="tonal" to="/ecommerce/products">{{ $t('Continue to Shopping') }}</v-btn>
        <v-btn color="primary" class="mt-4 mt-sm-0" @click="downloadInvoice">{{ $t('Download Invoice') }}</v-btn>
      </div>
    </v-card-item>
  </v-card>
</template>
