<script setup>
import { onMounted, computed } from 'vue';
import { useEartStore } from '@/stores/apps/eArticles';
import { useRoute } from 'vue-router';

const store = useEartStore();
const route = useRoute();
onMounted(() => {
  store.fetchArticles();
});

const getArticle = computed(() => {
  return store.articles[route.params.id - 1];
});
</script>

<template>
  <div>
    <img :src="getArticle.image" style="display: block; margin: auto;">
  </div>
</template>