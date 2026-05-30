<script setup lang="ts">
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { useI18n } from 'vue-i18n';

const router = useRouter();
const { t } = useI18n();

const username = ref('info@codedthemes.com');
const password = ref('admin123');
const loading = ref(false);
const wechatLoading = ref(false);
const error = ref('');

async function submit() {
  error.value = '';
  loading.value = true;
  try {
    const res = await fetch('/api/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username: username.value, password: password.value })
    });
    const text = await res.text();
    const data = text ? JSON.parse(text) : {};
    if (!res.ok) {
      throw new Error(data?.message || 'Login failed');
    }
    localStorage.setItem('token', data.token || '');
    localStorage.setItem('user', JSON.stringify(data));
    router.push('/roiworkspace');
  } catch (err: any) {
    error.value = err?.message || 'Login failed';
  } finally {
    loading.value = false;
  }
}

async function wechatLogin() {
  wechatLoading.value = true;
  error.value = '';
  try {
    const res = await fetch('/api/wechat/auth-url');
    const text = await res.text();
    const data = text ? JSON.parse(text) : {};
    if (!res.ok) {
      throw new Error(data?.message || t('WeChat login not configured'));
    }
    localStorage.setItem('wechat_state', data.state || '');
    window.location.href = data.authUrl;
  } catch (err: any) {
    error.value = err?.message || 'WeChat login failed';
  } finally {
    wechatLoading.value = false;
  }
}
</script>

<template>
  <v-form @submit.prevent="submit" class="loginForm">
    <v-text-field
      v-model="username"
      label="Username"
      variant="outlined"
      color="primary"
      class="mb-4"
      autocomplete="username"
      hide-details
    />
    <v-text-field
      v-model="password"
      label="Password"
      type="password"
      variant="outlined"
      color="primary"
      class="mb-4"
      autocomplete="current-password"
      hide-details
    />
    <v-btn color="primary" type="submit" :loading="loading" block>{{ $t('Login') }}</v-btn>

    <div class="text-center my-3">
      <span class="text-caption text-medium-emphasis">{{ $t('or') }}</span>
    </div>

    <v-btn
      color="#07C160"
      variant="tonal"
      block
      :loading="wechatLoading"
      @click="wechatLogin"
    >
      <svg class="mr-2" width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
        <path d="M8.691 2.188C3.891 2.188 0 5.476 0 9.53c0 2.212 1.17 4.203 3.002 5.55a.59.59 0 0 1 .213.665l-.39 1.48c-.019.07-.048.141-.048.213 0 .163.13.295.29.295a.326.326 0 0 0 .167-.054l1.903-1.114a.864.864 0 0 1 .717-.098 10.16 10.16 0 0 0 2.837.403c.276 0 .543-.027.811-.05-.857-2.578.157-4.972 1.932-6.446 1.703-1.415 3.882-1.98 5.853-1.838-.576-3.583-4.196-6.348-8.596-6.348zM5.785 5.991c.642 0 1.162.529 1.162 1.18a1.17 1.17 0 0 1-1.162 1.178A1.17 1.17 0 0 1 4.623 7.17c0-.651.52-1.18 1.162-1.18zm5.813 0c.642 0 1.162.529 1.162 1.18a1.17 1.17 0 0 1-1.162 1.178 1.17 1.17 0 0 1-1.162-1.178c0-.651.52-1.18 1.162-1.18zm5.34 2.867c-1.797-.052-3.746.512-5.28 1.786-1.72 1.428-2.687 3.72-1.78 6.22.942 2.453 3.666 4.229 6.884 4.229.826 0 1.622-.12 2.361-.336a.722.722 0 0 1 .598.082l1.584.926a.272.272 0 0 0 .14.047c.134 0 .24-.111.24-.247 0-.06-.023-.12-.038-.177l-.327-1.233a.582.582 0 0 1-.023-.156.49.49 0 0 1 .201-.398C23.024 18.48 24 16.82 24 14.98c0-3.21-2.931-5.952-7.062-6.122zm-2.18 2.769c.535 0 .969.44.969.982a.976.976 0 0 1-.969.983.976.976 0 0 1-.969-.983c0-.542.434-.982.97-.982zm4.844 0c.535 0 .969.44.969.982a.976.976 0 0 1-.969.983.976.976 0 0 1-.969-.983c0-.542.434-.982.97-.982z"/>
      </svg>
      {{ $t('WeChat Login') }}
    </v-btn>

    <v-alert v-if="error" type="error" class="mt-4" density="compact" border="start" variant="tonal">
      {{ error }}
    </v-alert>
    <div class="text-caption text-medium-emphasis mt-3">
      Default account: info@codedthemes.com / admin123
    </div>
  </v-form>
</template>

<style lang="scss">
.loginForm {
  .v-text-field .v-field--active input {
    font-weight: 500;
  }
}
</style>
