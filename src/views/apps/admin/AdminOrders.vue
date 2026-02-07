<script setup lang="ts">
import { onMounted, ref } from 'vue';
import axios from '@/utils/axios';

const loading = ref(false);
const orders = ref([] as Array<any>);

const fetchOrders = async () => {
  try {
    loading.value = true;
    const res = await axios.get('/admin/orders');
    orders.value = res.data?.data ?? [];
  } catch (error) {
    console.error('Failed to load admin orders', error);
  } finally {
    loading.value = false;
  }
};

const formatItems = (items: any[]) => {
  if (!Array.isArray(items)) return '';
  return items
    .map((item) => item?.name || item?.productName || item?.title || '')
    .filter(Boolean)
    .join(', ');
};

onMounted(fetchOrders);
</script>

<template>
  <v-row>
    <v-col cols="12">
      <v-card variant="outlined">
        <v-card-title class="text-h5">订单管理</v-card-title>
        <v-card-text>
          <v-progress-linear v-if="loading" indeterminate color="primary" class="mb-4" />
          <v-table class="text-no-wrap" v-if="orders.length">
            <thead>
              <tr>
                <th class="text-left">订单号</th>
                <th class="text-left">用户</th>
                <th class="text-left">商品</th>
                <th class="text-left">总价</th>
                <th class="text-left">支付方式</th>
                <th class="text-left">状态</th>
                <th class="text-left">提交时间</th>
                <th class="text-left">操作</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="order in orders" :key="order.id">
                <td>{{ order.id }}</td>
                <td>{{ order.user?.displayName || order.user?.username || '-' }}</td>
                <td>{{ formatItems(order.items) || '-' }}</td>
                <td>{{ order.total ?? '-' }}</td>
                <td>{{ order.paymentMethod || '-' }}</td>
                <td>{{ order.status || '-' }}</td>
                <td>{{ order.createdAt ? new Date(order.createdAt).toLocaleString() : '-' }}</td>
                <td>
                  <v-btn size="small" color="primary" variant="text" :to="`/admin/orders/${order.id}`">查看</v-btn>
                </td>
              </tr>
            </tbody>
          </v-table>
          <div v-else class="text-medium-emphasis">暂无订单</div>
        </v-card-text>
      </v-card>
    </v-col>
  </v-row>
</template>
