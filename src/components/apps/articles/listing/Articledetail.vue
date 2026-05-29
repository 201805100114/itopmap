<script setup>
import { onMounted, computed, watch } from 'vue';
import { useEartStore } from '@/stores/apps/eArticles';
import { useRoute } from 'vue-router';
import Articledec from './Articledec.vue';

const store = useEartStore();
const route = useRoute();

const updateView = async (id) => {
  if (!id) return;
  await store.incrementArticleView(Number(id));
};

onMounted(async () => {
  await store.fetchArticles();
  await updateView(route.params.id);
});

watch(
  () => route.params.id,
  async (id) => {
    await updateView(id);
  }
);

const getArticle = computed(() => {
  const articleId = Number(route.params.id);
  return store.articles.find((article) => Number(article.id) === articleId);
});
</script>

<template>
  <div v-if="getArticle" class="article-detail-page">
    <section class="article-hero">
      <div class="article-hero__content">
        <p class="article-title">{{ getArticle.title }}</p>
        <p v-if="getArticle.subtitle" class="article-subtitle">{{ getArticle.subtitle }}</p>
        <p class="article-date">{{ getArticle.created }}</p>
        <div class="article-author">
          <v-avatar size="48">
            <v-img :src="getArticle.authorimg"></v-img>
          </v-avatar>
          <p class="article-author__name">{{ getArticle.author }}</p>
        </div>
      </div>
    </section>

    <Articledec />
  </div>
</template>

<style scoped>
.article-detail-page {
  width: 100%;
}

.article-hero {
  display: flex;
  justify-content: center;
  padding: 8px 0 24px;
}

.article-hero__content {
  width: min(100%, 840px);
  padding: 0 16px;
}

.article-title {
  margin: 0 0 12px;
  font-size: clamp(2rem, 4vw, 3.5rem);
  line-height: 1.15;
  font-weight: 700;
  letter-spacing: 0 !important;
  overflow-wrap: anywhere;
}

.article-subtitle {
  margin: 0 0 12px;
  font-size: clamp(1rem, 2vw, 1.35rem);
  line-height: 1.6;
  color: rgba(var(--v-theme-on-surface), 0.72);
}

.article-date {
  margin: 0 0 24px;
  font-size: 0.95rem;
  line-height: 1.5;
  color: rgba(var(--v-theme-on-surface), 0.56);
  font-style: italic;
}

.article-author {
  display: flex;
  align-items: center;
  gap: 14px;
}

.article-author__name {
  margin: 0;
  font-size: 1.1rem;
  font-weight: 500;
}

@media (max-width: 959px) {
  .article-hero {
    padding: 0 0 20px;
  }

  .article-hero__content {
    padding: 0 12px;
  }
}
</style>
