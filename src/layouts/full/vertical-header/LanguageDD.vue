<script setup lang="ts">
import { ref } from 'vue';

const languageDD = ref([
  { title: 'United States English', subtext: 'English', value: 'en' },
  { title: '简体中文', subtext: 'Simplified Chinese', value: 'zh' },
  { title: 'Français', subtext: 'French', value: 'fr' },
]);

</script>


<template>
  <v-list>
    <v-list-item
      v-for="(item, index) in languageDD"
      :key="index"
      active-color="secondary"
      :active="$i18n.locale == item.value"
      class="d-flex align-center"
      @click="() => ($i18n.locale = item.value)"
    >
      <v-list-item-title class="text-subtitle-1 font-weight-regular">
        {{ item.title }}
      </v-list-item-title>
    </v-list-item>
  </v-list>
</template>
