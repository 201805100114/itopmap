<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { useRouter, useRoute } from 'vue-router';

const router = useRouter();
const route = useRoute();
const message = ref('Processing login...');

onMounted(async () => {
  const code = (route.query.code as string) || '';
  if (code) {
    message.value = 'WeChat login in progress...';
    try {
      const res = await fetch('/api/wechat/callback', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code })
      });
      const text = await res.text();
      const data = text ? JSON.parse(text) : {};
      if (!res.ok) {
        throw new Error(data?.message || 'WeChat login failed');
      }
      localStorage.setItem('token', data.token || '');
      localStorage.setItem('user', JSON.stringify(data));
      localStorage.removeItem('wechat_state');
      router.replace('/roiworkspace');
      return;
    } catch (err: any) {
      message.value = err?.message || 'WeChat login failed';
      setTimeout(() => router.replace('/auth/login'), 2000);
      return;
    }
  }
  router.replace('/auth/login');
});
</script>

<template>
  <div class="pa-6 text-center">
    <v-progress-circular indeterminate color="primary" class="mb-4" />
    <p>{{ message }}</p>
  </div>
</template>
