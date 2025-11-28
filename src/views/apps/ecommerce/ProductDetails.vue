<script setup lang="ts">
import { ref } from 'vue';
import ProductDetail from '@/components/apps/ecommrece/detail/ProductDetail.vue';
import BaseBreadcrumb from '@/components/shared/BaseBreadcrumb.vue';
import { useI18n } from 'vue-i18n';
// import RelatedProducts from '../../../components/apps/ecommrece/detail/RelatedProducts.vue';

const page = ref({ title: 'Products' });
const { t } = useI18n();
const breadcrumbs = ref([
  {
    text: '电商',
    disabled: false,
    href: '#'
  },
  {
    text: '商品页面',
    disabled: true,
    href: '#'
  }
]);
</script>

<template>
  <BaseBreadcrumb :title="$t('Products')" :breadcrumbs="breadcrumbs"></BaseBreadcrumb>
  <v-card elevation="0" variant="outlined" class="withbg">
    <v-card-text><ProductDetail /> </v-card-text>
  </v-card>
  <!-- <RelatedProducts /> -->
</template>
