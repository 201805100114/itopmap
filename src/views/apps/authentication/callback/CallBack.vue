<script setup lang="ts">
import { onMounted } from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter();

onMounted(() => {
  router.replace('/auth/login');
});
</script>

<template>
  <div class="pa-6">Local login is enabled. Redirecting to login...</div>
</template>
