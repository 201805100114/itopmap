<script setup>
import { ref, onMounted, watch } from 'vue';
import { useI18n } from 'vue-i18n';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import { useRoute } from 'vue-router';

const store = useEcomStore();
const route = useRoute();
const markdownContent = ref('');
const { locale } = useI18n();

async function loadMarkdown(productId, language) {
  try {
    markdownContent.value = await store.getProductDetailContent(productId, language);
  } catch (error) {
    console.error('Error loading markdown:', error);
    markdownContent.value = '';
  }
}

watch(
  [() => store.CurrentProductID || route.params.id, () => locale.value],
  ([newId, newLocale], [oldId, oldLocale]) => {
    if (newId !== oldId || newLocale !== oldLocale) {
      loadMarkdown(newId, newLocale);
    }
  },
  { immediate: true }
);

onMounted(() => {
  if (store.CurrentProductID) {
    loadMarkdown(store.CurrentProductID, locale.value);
  } else if (route.params.id) {
    loadMarkdown(route.params.id, locale.value);
  }
});
</script>

<template>
  <v-row justify="center">
    <v-col cols="12" lg="8">
      <v-card class="mx-auto" flat>
        <v-card-text>
          <div>
            <v-md-preview :text="markdownContent"></v-md-preview>
          </div>
        </v-card-text>
      </v-card>
    </v-col>
  </v-row>
</template>
