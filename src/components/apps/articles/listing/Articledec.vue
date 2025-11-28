<script setup>
import { ref, onMounted, watch } from 'vue';
import { useEartStore } from '@/stores/apps/eArticles';
import { useRoute } from 'vue-router';
import ArticleTab from './ArticleTab.vue';

const store = useEartStore();
const route = useRoute();
const articleId = ref(route.params.id);
const markdownContent = ref('');
// 定义 preview 变量，并在获取markdown内容后设置它的值
const previewRef = ref(null);
watch(articleId, async (newArticleId) => {
  const markdownPath = await store.getMarkdownPathById(newArticleId);
  console.log('Markdown Path:', markdownPath);

  if (markdownPath) {
    await store.loadMarkdownContent(markdownPath);
    markdownContent.value = store.selectedArticleDetails;
    console.log('Markdown Content:', markdownContent.value);
  } else {
    markdownContent.value = '';
    console.log('No markdown path found for product ID:', newProductId);
  }
});

onMounted(async () => {
  const initialMarkdownPath = await store.getMarkdownPathById(articleId.value);
  if (initialMarkdownPath) {
    await store.loadMarkdownContent(initialMarkdownPath);
    markdownContent.value = store.selectedArticleDetails;
  };
  // 设置 preview 的值为 markdown 内容的预览元素
  previewRef.value = document.querySelector('.github-markdown-body');
/*   console.log('Preview Ref:', previewRef.value); */
});

</script>

<template>
  <v-row class="markdown-body" cols="4">
    <v-col cols="6" offset="3">
      <v-md-preview :text="markdownContent"></v-md-preview>
    </v-col>
    <v-col cols="3" class="d-flex alighn-center flex-column">
      <ArticleTab :previewRef="previewRef" :style="{ position: 'sticky', top: '80px'}"/>
    </v-col>
  </v-row>
</template>



