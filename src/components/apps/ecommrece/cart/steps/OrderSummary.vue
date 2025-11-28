<script setup lang="ts">
import { computed, onMounted, onUpdated, reactive, ref } from 'vue';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import { useRoute, useRouter } from 'vue-router';
const route = useRoute();
const store = useEcomStore();
const getCart = computed(() => {
  return store.cart;
});
</script>
<template>
  <v-card variant="outlined" class="my-3">
    <v-table>
      <tbody>
        <tr v-for="item in getCart" :key="item.name">
          <td>名称</td>
          <td class="text-right font-weight-medium">{{item.name}}</td>
        </tr>
        <tr v-for="item in getCart" :key="item.name">
          <td>种类</td>
          <td class="text-right font-weight-medium">{{item.categories}}</td>
        </tr>
        <tr v-for="item in getCart" :key="item.name">
          <td>单价</td>
          <td class="text-right font-weight-medium">￥{{ item.offerPrice }}</td>
        </tr>
        <tr v-for="item in getCart" :key="item.name">
          <td>折扣价格</td>
          <td class="text-right font-weight-medium">￥{{ item.discount}}</td>
        </tr>
        <tr v-for="item in getCart" :key="item.name">
          <td>数量</td>
          <td class="text-right font-weight-medium">{{item.qty}}</td>
        </tr>
        <tr v-for="item in getCart" :key="item.name">
          <td>实际支付</td>
          <td class="text-right font-weight-medium">￥{{item.qty * (item.salePrice)}}</td>
        </tr>
      </tbody>
    </v-table>
  </v-card>
</template>
