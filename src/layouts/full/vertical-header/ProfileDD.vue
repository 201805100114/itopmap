<script setup lang="ts">
import { useRouter } from 'vue-router';
import { useI18n } from 'vue-i18n';
import { LoginIcon, LogoutIcon } from 'vue-tabler-icons';
import { authApi } from '@/api';

const router = useRouter();
const { t } = useI18n();

function login() {
  router.push('/auth/login');
}

async function logout() {
  try {
    await authApi.logout();
  } catch (error) {
    // ignore logout errors and clear local state
  }
  localStorage.removeItem('token');
  localStorage.removeItem('user');
  router.push('/auth/login');
}
</script>

<template>
  <!-- ---------------------------------------------- -->
  <!-- profile DD -->
  <!-- ---------------------------------------------- -->
  <div class="pa-4">
    <v-list>
      <v-list-item @click="login" active-color="secondary" rounded="md">
        <template v-slot:prepend>
          <LoginIcon size="20" class="mr-2" />
        </template>
        <v-list-item-title class="text-subtitle-2">{{ t('Login') }}</v-list-item-title>
      </v-list-item>
      <v-list-item @click="logout" active-color="secondary" rounded="md">
        <template v-slot:prepend>
          <LogoutIcon size="20" class="mr-2" />
        </template>
        <v-list-item-title class="text-subtitle-2">{{ t('Logout') }}</v-list-item-title>
      </v-list-item>
    </v-list>
  </div>
</template>
