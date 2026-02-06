<script setup lang="ts">
import { ref } from 'vue';
import { useI18n } from 'vue-i18n';
import { userApi } from '@/api';

const { t } = useI18n();

const oldPassword = ref('');
const newPassword = ref('');
const confirmPassword = ref('');
const loading = ref(false);
const errorMsg = ref('');
const showSuccess = ref(false);

const handleChangePassword = async () => {
  errorMsg.value = '';
  if (!oldPassword.value || !newPassword.value) {
    errorMsg.value = t('Password is required') as string;
    return;
  }
  if (newPassword.value !== confirmPassword.value) {
    errorMsg.value = t('Password confirmation does not match') as string;
    return;
  }
  loading.value = true;
  try {
    const res = await userApi.changePassword({
      oldPassword: oldPassword.value,
      newPassword: newPassword.value
    });
    if (res?.status !== 'ok') {
      errorMsg.value = (res as any)?.message || t('Change password failed');
      return;
    }
    showSuccess.value = true;
    oldPassword.value = '';
    newPassword.value = '';
    confirmPassword.value = '';
  } catch (err: any) {
    errorMsg.value = err?.message || t('Change password failed');
  } finally {
    loading.value = false;
  }
};
</script>

<template>
  <v-row>
    <v-col cols="12" lg="8">
      <v-card variant="flat">
        <v-card variant="outlined">
          <div class="px-5 py-6">
            <h5 class="text-subtitle-1">{{ $t('Change Password') }}</h5>
          </div>
          <v-divider></v-divider>
          <v-card-text>
            <v-row>
              <v-col cols="12">
                <v-text-field
                  v-model="oldPassword"
                  type="password"
                  :label="t('Old Password')"
                  color="primary"
                  variant="outlined"
                  hide-details
                ></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field
                  v-model="newPassword"
                  type="password"
                  :label="t('New Password')"
                  color="primary"
                  variant="outlined"
                  hide-details
                ></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field
                  v-model="confirmPassword"
                  type="password"
                  :label="t('Confirm New Password')"
                  color="primary"
                  variant="outlined"
                  hide-details
                ></v-text-field>
              </v-col>
            </v-row>
            <v-alert v-if="errorMsg" type="error" class="mt-4" density="compact" variant="tonal">
              {{ errorMsg }}
            </v-alert>
            <v-btn color="primary" class="mt-5" :loading="loading" @click="handleChangePassword">
              {{ $t('Change Password') }}
            </v-btn>
            <v-snackbar v-model="showSuccess" :timeout="2000" color="success" location="bottom right">
              {{ $t('Details updated successfully') }}
            </v-snackbar>
          </v-card-text>
        </v-card>
      </v-card>
    </v-col>
    <v-col cols="12" lg="4">
      <v-card variant="flat">
        <v-card variant="outlined">
          <div class="pa-6">
            <h5 class="text-subtitle-1">{{ $t('Delete Account') }}</h5>
          </div>
          <v-divider></v-divider>
          <v-card-text>
            <p>
              {{ $t('Delete Account and Record') }}
            </p>
            <v-btn color="error" variant="outlined" class="mt-4">{{ $t('Deactivate Account') }}</v-btn>
          </v-card-text>
        </v-card>
      </v-card>
    </v-col>
    <v-col cols="12">
      <v-card variant="flat">
        <v-card variant="outlined">
          <div class="px-5 py-6">
            <h5 class="text-subtitle-1">{{ $t('Mobile Verification') }}</h5>
          </div>
          <v-divider></v-divider>
          <v-card-text>
            <v-row>
              <v-col cols="12">
                <v-text-field type="text" :label="t('电话号码')" color="primary" variant="outlined"
                  hide-details></v-text-field>
              </v-col>
            </v-row>
            <v-btn color="primary" class="mt-5">{{ $t('Confirm Verification') }}</v-btn>
          </v-card-text>
        </v-card>
      </v-card>
    </v-col>
  </v-row>
</template>
