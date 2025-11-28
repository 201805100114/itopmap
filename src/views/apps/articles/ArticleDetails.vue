<script setup lang="ts">
import { ref } from 'vue';
import ArticleDetail from '@/components/apps/articles/listing/Articledetail.vue';
import BaseBreadcrumb from '@/components/shared/BaseBreadcrumb.vue';
// import RelatedProducts from '../../../components/apps/ecommrece/detail/RelatedProducts.vue';
const page = ref({ title: 'Articles' });
const breadcrumbs = ref([
  {
    text: 'Ecommerce',
    disabled: false,
    href: '#'
  },
  {
    text: 'Article Page',
    disabled: true,
    href: '#'
  }
]);
</script>

<template>
  <BaseBreadcrumb :title="page.title" :breadcrumbs="breadcrumbs"></BaseBreadcrumb>
  <v-card elevation="0" variant="outlined" class="withbg">
    <v-card-text class="ma-xl-14"><ArticleDetail/> </v-card-text>
  </v-card>
  <!-- <RelatedProducts /> -->
</template>
