<script setup lang="ts">
import { computed, onMounted } from 'vue';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import CartEmpty from '../CartEmpty.vue';
import OrderSummaryVue from './OrderSummary.vue';
import { userApi } from '@/api';
import axios from '@/utils/axios';
import { MinusIcon, PlusIcon, TrashIcon } from 'vue-tabler-icons';

const store = useEcomStore();
const getCart = computed(() => {
  return store.cart;
});

const shippingName = computed({
  get: () => store.shippingName || '',
  set: (val: string) => store.setShippingInfo({ name: val })
});
const shippingPhone = computed({
  get: () => store.shippingPhone || '',
  set: (val: string) => store.setShippingInfo({ phone: val })
});
const shippingEmail = computed({
  get: () => store.shippingEmail || '',
  set: (val: string) => store.setShippingInfo({ email: val })
});
const shippingAddress = computed({
  get: () => store.shippingAddress || '',
  set: (val: string) => store.setShippingInfo({ address: val })
});

const invoiceTitle = computed({
  get: () => store.invoiceTitle || '',
  set: (val: string) => store.setInvoiceInfo({ title: val })
});
const invoiceTaxId = computed({
  get: () => store.invoiceTaxId || '',
  set: (val: string) => store.setInvoiceInfo({ taxId: val })
});

const hydrateDefaults = async () => {
  try {
    const res = await userApi.getUserInfo();
    const data: any = res?.user?.data || res?.data || null;
    if (data) {
      if (!store.shippingName) store.setShippingInfo({ name: data.displayName || '' });
      if (!store.shippingPhone) store.setShippingInfo({ phone: data.phone || '' });
      if (!store.shippingEmail) store.setShippingInfo({ email: data.email || '' });
      if (!store.shippingAddress) {
        const addr = data.location || data.affiliation || '';
        store.setShippingInfo({ address: addr });
      }
    }
  } catch (error) {
    // ignore
  }

  try {
    const res = await axios.get('/billing');
    const invoice = res?.data?.data?.invoice || {};
    if (!store.invoiceTitle) store.setInvoiceInfo({ title: invoice.companyAddress || '' });
    if (!store.invoiceTaxId) store.setInvoiceInfo({ taxId: invoice.taxId || '' });
  } catch (error) {
    // ignore
  }
};

onMounted(() => {
  hydrateDefaults();
});
</script>
<template>
  <div v-if="getCart.length > 0">
    <h5 class="text-h5 my-8">{{ $t('Cart Item') }} ({{ getCart.length }})</h5>
    <v-divider />
    <v-table>
      <thead>
        <tr>
          <th class="text-left">{{ $t('Product') }}</th>
          <th class="text-left">{{ $t('Price') }}</th>
          <th class="text-left">{{ $t('Quantity') }}</th>
          <th class="text-left">{{ $t('Total') }}</th>
          <th class="text-right"></th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="item in getCart" :key="item.name">
          <td>
            <div class="d-flex align-center my-3 gap-2">
              <img alt="product" class="rounded-md custom-img-box" :src="item.image" />
              <div class="ma-2">
                <h4 class="text-h5">{{ item.name }}</h4>
                <small>{{ $t('Category') }} :{{ item.categories }} | {{ $t('Inventory') }} : {{ item.inventory }}</small>
              </div>
            </div>
          </td>
          <td>
            <h4 class="text-h5">￥{{ item.salePrice }}</h4>
            <p class="text-decoration-line-through text-medium-emphasis">￥{{ item.offerPrice }}</p>
          </td>
          <td>
            <v-btn-toggle variant="outlined" divided color="primary">
              <v-btn size="small" @click="store.decrementQty(item.id)" :disabled="item.qty < 2">
                <MinusIcon size="18" />
              </v-btn>

              <v-btn size="small">
                {{ item.qty }}
              </v-btn>

              <v-btn size="small" @click="store.incrementQty(item.id)">
                <PlusIcon size="18" />
              </v-btn>
            </v-btn-toggle>
          </td>
          <td class="text-h5">￥{{ item.salePrice * item.qty }}</td>
          <td class="text-right">
            <v-btn small icon flat><TrashIcon size="18" @click="store.deleteCart(item.id)" /></v-btn>
          </td>
        </tr>
      </tbody>
    </v-table>
    <h5 class="text-h5 my-8">{{ $t('Shipping Information') }}</h5>
    <v-divider />
    <v-card variant="outlined">
    <v-card-text>
      <v-row>
      <v-col cols="12" lg="6">
          <v-text-field v-model="shippingName" type="text" color="primary" :label="$t('Name')" variant="outlined" hide-details> </v-text-field>
      </v-col>
      <v-col cols="12" lg="6">
          <v-text-field v-model="shippingPhone" type="text" color="primary" :label="$t('Phone Number')" variant="outlined" hide-details> </v-text-field>
      </v-col>
      <v-col cols="12" lg="6">
          <v-text-field v-model="shippingEmail" type="text" color="primary" :label="$t('Email Address')" variant="outlined" hide-details> </v-text-field>
      </v-col>
      <v-col cols="12" lg="6">
          <v-text-field v-model="shippingAddress" type="text" color="primary" :label="$t('Address')" variant="outlined" hide-details> </v-text-field>
      </v-col>
      </v-row>
    </v-card-text>
  </v-card>
  <h5 class="text-h5 my-8">{{ $t('Invoice Information') }}</h5>
    <v-divider />
    <v-row>
        <v-col cols="12" lg="6">
          <v-text-field v-model="invoiceTitle" type="text" color="primary" :label="$t('Personal/Company')" variant="outlined" hide-details> </v-text-field>
        </v-col>
        <v-col cols="12" lg="6">
          <v-text-field v-model="invoiceTaxId" type="text" color="primary" :label="$t('Invoice Tax ID Hint')" variant="outlined" hide-details> </v-text-field>
        </v-col>
      </v-row>
    <!-- <OrderSummaryVue /> -->
  </div>
  <div v-else class="d-flex justify-center">
    <CartEmpty />
  </div>
</template>
<style>
.custom-img-box {
  width: 60px;
  height: 60px;
}
</style>




