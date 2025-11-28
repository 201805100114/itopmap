<script setup>
import { ref, shallowRef, onMounted, computed } from 'vue';
import { useEartStore } from '@/stores/apps/eArticles';
import { orderBy } from 'lodash';
import ArticleItemVue from './ArticleItem.vue';
import ArticleEmpty from './ArticleEmpty.vue';


const store = useEartStore();

onMounted(() => {
  store.fetchArticles();
});

const getArticles = computed(() => {
  return store.articles;
});

const selected = ref('Fresh Arrivals');
const searchValue = ref('');

const getVisibleArticle = (articles, search, category, sortBy) => {
  // SORT BY；
  
  if (sortBy === 'Fresh Arrivals') {
    articles = orderBy(articles, ['created'], ['asc']);
  }
  if (category !== 'all') {
    articles = articles.filter((article) => {
      return article.categories.includes(category);
    });
  }
  if (search) {
    articles = articles.filter((article) => {
      return article.title.toLowerCase().includes(search.value.toLowerCase());
    });
  }

  return articles;
};

const filteredArticles = computed(() => {
  return getVisibleArticle(getArticles.value, searchValue, store.category, selected.value);
});

const toggleSide = ref(false);

</script>

<template>
    <v-row class="align-center">
      <v-col lg="6"><h3>文章首页</h3></v-col>
      <v-col lg="6" sm="6" cols="12">
        <div class="d-flex gap-2 align-center">
          <v-text-field
            variant="outlined"
            v-model="searchValue"
            prepend-inner-icon="mdi-magnify"
            persistent-placeholder
            placeholder="输入搜索内容"
            hide-details
            density="compact"
            color="primary"
          ></v-text-field>
        </div>
      </v-col>
    </v-row>
    <v-divider class="my-3 mb-6"></v-divider>
    <v-row>
      <v-col cols>
        <v-row v-if="filteredArticles.length >= 1">
          <v-col :lg="toggleSide ? '12' : '2'" cols="12" v-for="article in filteredArticles" :key="article.id">
            <ArticleItemVue
              :image="article.image"
              :title="article.title"
              :desc="article.description"
              :created="article.created"
              :visitors="article.visitors"
              :rating="article.rating"
              :goto="article.id"
            />
          </v-col>
        </v-row>
        <ArticleEmpty v-else />
      </v-col>
    </v-row>
  </template>
