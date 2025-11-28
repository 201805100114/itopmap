<script setup lang="ts">
import { ref } from 'vue';

import BaseBreadcrumb from '@/components/shared/BaseBreadcrumb.vue';
import CartCheckout from '@/components/apps/ecommrece/cart/CartCheckout.vue';

const page = ref({ title: '购物车' });
const breadcrumbs = ref([
  {
    text: '电商',
    disabled: false,
    href: '#'
  },
  {
    text: '购物车页面',
    disabled: true,
    href: '#'
  }
]);
</script>

<template>
  <BaseBreadcrumb :title="page.title" :breadcrumbs="breadcrumbs"></BaseBreadcrumb>
  <CartCheckout />
</template>
