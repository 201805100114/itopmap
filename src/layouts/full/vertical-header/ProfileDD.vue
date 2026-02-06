<script setup lang="ts">
import { useRouter } from 'vue-router';
import { LoginIcon } from 'vue-tabler-icons';

const router = useRouter();

function login() {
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
        <v-list-item-title class="text-subtitle-2">Login</v-list-item-title>
      </v-list-item>
    </v-list>
  </div>
</template>
