<script setup lang="ts">
import { computed } from 'vue';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import CartEmpty from '../CartEmpty.vue';
import OrderSummaryVue from './OrderSummary.vue';

const store = useEcomStore();
const getCart = computed(() => {
  return store.cart;
});
</script>
<template>
  <div v-if="getCart.length > 0">
    <h5 class="text-h5 my-8">Cart Item ({{ getCart.length }})</h5>
    <v-divider />
    <v-table>
      <thead>
        <tr>
          <th class="text-left">Product</th>
          <th class="text-left">Price</th>
          <th class="text-left">Quantity</th>
          <th class="text-left">Total</th>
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
                <small>种类 :{{ item.categories }} | 库存 : {{ item.inventory }}</small>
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
    <h5 class="text-h5 my-8">收货人信息</h5>
    <v-divider />
    <v-card variant="outlined">
    <v-card-text>
      <v-row>
      <v-col cols="12" lg="6">
          <v-text-field type="text" color="primary" label= "姓名"  variant="outlined" hide-details> </v-text-field>
      </v-col>
      <v-col cols="12" lg="6">
          <v-text-field type="text" color="primary" label="电话" variant="outlined" hide-details> </v-text-field>
      </v-col>
      <v-col cols="12" lg="6">
          <v-text-field type="text" color="primary" label="邮箱" variant="outlined" hide-details> </v-text-field>
      </v-col>
      <v-col cols="12" lg="6">
          <v-text-field type="text" color="primary" label="地址" variant="outlined" hide-details> </v-text-field>
      </v-col>
      </v-row>
    </v-card-text>
  </v-card>
  <h5 class="text-h5 my-8">发票信息</h5>
    <v-divider />
    <v-row>
        <v-col cols="12" lg="6">
          <v-text-field type="text" color="primary" label="个人/企业" variant="outlined" hide-details> </v-text-field>
        </v-col>
        <v-col cols="12" lg="6">
          <v-text-field type="text" color="primary" label="开企业抬头发票须填写纳税人识别号" variant="outlined" hide-details> </v-text-field>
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
