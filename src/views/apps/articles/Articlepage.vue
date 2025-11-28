<script setup lang="ts">
import { ref } from 'vue';

import BaseBreadcrumb from '@/components/shared/BaseBreadcrumb.vue';
import Articles from '@/components/apps/articles/listing/ArticlesList.vue';

const page = ref({ title: '产品说明书' });
const breadcrumbs = ref([
  {
    title: '产品说明书',
    disabled: false,
    href: '#'
  },
  {
    title: '文章首页',
    disabled: true,
    href: '#'
  }
]);
</script>

<template>
  <BaseBreadcrumb :title="page.title" :breadcrumbs="breadcrumbs"></BaseBreadcrumb>
  <Articles />                                       
</template>