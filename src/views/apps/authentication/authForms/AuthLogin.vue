<script setup lang="ts">
import { ref } from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter();

const username = ref('info@codedthemes.com');
const password = ref('admin123');
const loading = ref(false);
const error = ref('');

async function submit() {
  error.value = '';
  loading.value = true;
  try {
    const res = await fetch('/users/authenticate', {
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
    <v-btn color="primary" type="submit" :loading="loading" block>Login</v-btn>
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
