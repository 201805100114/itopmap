<script setup>
import { ref, onMounted, watch, nextTick } from 'vue';
import { useEartStore } from '@/stores/apps/eArticles';
import { useRoute } from 'vue-router';
import ArticleTab from './ArticleTab.vue';

const store = useEartStore();
const route = useRoute();
const markdownContent = ref('');
const previewRef = ref(null);

const syncPreviewRef = async () => {
  await nextTick();
  previewRef.value = document.querySelector('.github-markdown-body');
};

const loadArticleMarkdown = async (articleId) => {
  if (!store.articles.length) {
    await store.fetchArticles();
  }

  const markdownPath = await store.getMarkdownPathById(articleId);
  if (markdownPath) {
    await store.loadMarkdownContent(markdownPath);
    markdownContent.value = store.selectedArticleDetails;
  } else {
    markdownContent.value = '';
  }

  await syncPreviewRef();
};

watch(
  () => route.params.id,
  async (newArticleId) => {
    await loadArticleMarkdown(newArticleId);
  }
);

onMounted(async () => {
  await loadArticleMarkdown(route.params.id);
});
</script>

<template>
  <section class="article-markdown-layout markdown-body">
    <div class="article-markdown-main">
      <v-md-preview :text="markdownContent" class="article-markdown-preview"></v-md-preview>
    </div>
    <aside class="article-markdown-toc d-none d-lg-block">
      <ArticleTab :previewRef="previewRef" />
    </aside>
  </section>
</template>

<style scoped>
.article-markdown-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 240px;
  gap: 32px;
  align-items: start;
  width: min(100%, 1180px);
  margin: 0 auto;
  padding: 0 16px 24px;
}

.article-markdown-main {
  min-width: 0;
}

.article-markdown-toc {
  position: sticky;
  top: 96px;
}

.article-markdown-preview :deep(.v-md-editor-preview) {
  padding: 0;
  background: transparent;
  box-shadow: none;
}

.article-markdown-preview :deep(.github-markdown-body) {
  padding: 0;
  background: transparent;
  color: inherit;
  font-size: 1rem;
  line-height: 1.9;
  overflow-wrap: anywhere;
}

.article-markdown-preview :deep(.github-markdown-body h1),
.article-markdown-preview :deep(.github-markdown-body h2),
.article-markdown-preview :deep(.github-markdown-body h3),
.article-markdown-preview :deep(.github-markdown-body h4),
.article-markdown-preview :deep(.github-markdown-body h5),
.article-markdown-preview :deep(.github-markdown-body h6) {
  line-height: 1.35;
  scroll-margin-top: 96px;
}

.article-markdown-preview :deep(.github-markdown-body p),
.article-markdown-preview :deep(.github-markdown-body li) {
  overflow-wrap: anywhere;
}

.article-markdown-preview :deep(.github-markdown-body img) {
  max-width: 100%;
  height: auto;
}

.article-markdown-preview :deep(.github-markdown-body table) {
  display: block;
  width: 100%;
  max-width: 100%;
  overflow-x: auto;
}

.article-markdown-preview :deep(.github-markdown-body pre),
.article-markdown-preview :deep(.github-markdown-body code) {
  white-space: pre-wrap;
  word-break: break-word;
}

@media (max-width: 1279px) {
  .article-markdown-layout {
    grid-template-columns: minmax(0, 1fr);
  }
}

@media (max-width: 959px) {
  .article-markdown-layout {
    gap: 20px;
    padding: 0 12px 20px;
  }

  .article-markdown-preview :deep(.github-markdown-body) {
    font-size: 0.95rem;
    line-height: 1.8;
  }
}
</style>
