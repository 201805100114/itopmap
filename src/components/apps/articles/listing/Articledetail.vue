<script setup>
import { onMounted, computed, watch } from 'vue';
import { useEartStore } from '@/stores/apps/eArticles';
import { useRoute, useRouter } from 'vue-router';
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
  return store.articles[route.params.id - 1]
});

</script>

<template>
    <div v-if="getArticle">
        <v-row class="d-flex flex-column">
          <v-col class="d-flex justify-center">
            <v-card max-height="400" flat >
              <!-- <v-img :src=" getArticle.image " max-height="400"></v-img> -->
            </v-card>
          </v-col>
          <v-col>
            <v-row>
              <v-col cols="6" offset="3" class="px-8">
                <p class=" text-h1 mb-4" style="letter-spacing: 0.1666666667em !important;font-size: 4rem !important;" > {{ getArticle.title }} </p>
                <p class=" font-weight-light mb-4" style="font-size: 1.5rem !important;"> {{ getArticle.subtitle }} </p>
                <p class=" text-medium-emphasis mb-6" style="font-size: 1rem ;font-weight: 100 !important;font-family: italic;font-style: italic;">{{ getArticle.created }}</p>
                <v-row class="ma-4 ml-0" >
                  <v-avatar>
                    <v-img :src=" getArticle.authorimg "></v-img>
                  </v-avatar>
                  <p class=" text-h4 py-2 ml-4" style="font-weight: 300 !important;"> {{ getArticle.author }} </p>
                </v-row>
              </v-col>
            </v-row>
          </v-col>
        </v-row>
        <v-row>
          <v-col><Articledec/></v-col>
        </v-row>
    </div>
</template>
