<script setup lang="ts">
import { getCurrentInstance } from 'vue';
import { LoginIcon } from 'vue-tabler-icons';

interface ComponentInstance {
  proxy: {
    getSigninUrl: () => string;
    getSignupUrl: () => string;
  };
}
// @ts-ignore
const instance = getCurrentInstance() as ComponentInstance | null;

function login() {
  const signinUrl = instance?.proxy?.getSigninUrl();
  if (signinUrl) {
    window.location.href = signinUrl;
  } else {
    console.error('Signin URL is not available');
  }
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
