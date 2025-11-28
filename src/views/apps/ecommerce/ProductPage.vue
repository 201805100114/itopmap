<script setup lang="ts">
import { ref } from 'vue';

import BaseBreadcrumb from '@/components/shared/BaseBreadcrumb.vue';
import Products from '@/components/apps/ecommrece/listing/ProductList.vue';

const page = ref({ title: '商城' });
const breadcrumbs = ref([
  {
    title: '电商',
    disabled: false,
    href: '#'
  },
  {
    title: '商品页面',
    disabled: true,
    href: '#'
  }
]);
</script>

<template>
  <BaseBreadcrumb :title="page.title" :breadcrumbs="breadcrumbs"></BaseBreadcrumb>
  <Products />
</template>
