<script setup lang="ts">
import { onMounted, ref, getCurrentInstance } from 'vue';
import { SettingsIcon, LogoutIcon, LoginIcon, RegisteredIcon, UserIcon } from 'vue-tabler-icons';
import { useAuthStore } from '@/stores/auth';
import { router } from '@/router';
import { useI18n } from 'vue-i18n';
import jwt_decode from "jwt-decode";

let account: any = ref({});
const { t } = useI18n();

const swt1 = ref(true);
const swt2 = ref(false);
const authStore = useAuthStore();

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
    console.error("Signin URL is not available");
  }
}

function signup() {
  const signupUrl = instance?.proxy?.getSignupUrl();
  if (signupUrl) {
    window.location.href = signupUrl;
  } else {
    console.error("Signup URL is not available");
  }
}
onMounted(async () => {
  
});
</script>

<template>
  <!-- ---------------------------------------------- -->
  <!-- profile DD -->
  <!-- ---------------------------------------------- -->
  <div class="pa-4">
    <h4 class="mb-n1">{{ $t('Hello，') }}<span class="font-weight-regular">{{ account.name ? account.name : '游客'
        }}</span></h4>

    <span class="text-subtitle-2 text-medium-emphasis">{{ $t('Project Management') }}</span>

    <v-text-field :placeholder="t('Search')" class="my-3" color="primary" variant="outlined" hide-details>
      <template v-slot:prepend-inner>
        <SearchIcon stroke-width="1.5" size="20" class="text-lightText SearchIcon" />
      </template>
    </v-text-field>

    <v-divider></v-divider>
    <perfect-scrollbar style="height: calc(100vh - 300px); max-height: 515px">

      <v-divider></v-divider>

      <div class="bg-lightprimary rounded-md px-5 py-3 my-3">
        <div class="d-flex align-center justify-space-between">
          <h5 class="text-h5">{{ t('Enable Do Not Disturb Mode') }}</h5>
          <div>
            <v-switch v-model="swt1" color="primary" hide-details></v-switch>
          </div>
        </div>
        <div class="d-flex align-center justify-space-between">
          <h5 class="text-h5">{{ t('Allow Notification') }}</h5>
          <div>
            <v-switch v-model="swt2" color="primary" hide-details></v-switch>
          </div>
        </div>
      </div>

      <v-divider></v-divider>

      <v-list class="mt-3">
        <v-list-item to="/profie" active-color="secondary" rounded="md">
          <template v-slot:prepend>
            <SettingsIcon size="20" class="mr-2" />
          </template>

          <v-list-item-title class="text-subtitle-2">{{ $t('Account Setting') }}</v-list-item-title>
        </v-list-item>

        <v-list-item to="/profie" active-color="secondary" rounded="md">
          <template v-slot:prepend>
            <UserIcon size="20" class="mr-2" />
          </template>

          <v-list-item-title class="text-subtitle-2">{{ $t('Social Profile') }}</v-list-item-title>

          <template v-slot:append>
            <v-chip color="warning" class="text-white" text="02" variant="flat" size="small" />
          </template>
        </v-list-item>
        <v-list-item @click="login" active-color="secondary" rounded="md">
          <template v-slot:prepend>
            <LoginIcon size="20" class="mr-2" />
          </template>

          <v-list-item-title class="text-subtitle-2">{{ $t('Login') }}</v-list-item-title>
        </v-list-item>
        <v-list-item @click="signup" active-color="secondary" rounded="md">
          <template v-slot:prepend>
            <RegisteredIcon size="20" class="mr-2" />
          </template>

          <v-list-item-title class="text-subtitle-2">{{ $t('Signup') }}</v-list-item-title>
        </v-list-item>

        <v-list-item @click="" active-color="secondary" rounded="md">
          <template v-slot:prepend>
            <LogoutIcon size="20" class="mr-2" />
          </template>

          <v-list-item-title class="text-subtitle-2">{{ $t('Logout') }}</v-list-item-title>
        </v-list-item>
      </v-list>
    </perfect-scrollbar>
  </div>
</template>