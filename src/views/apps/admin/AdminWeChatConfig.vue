<script setup>
import { onMounted, ref } from 'vue';
import axios from '@/utils/axios';
import { useI18n } from 'vue-i18n';

const { t } = useI18n();
const loading = ref(false);
const saving = ref(false);
const error = ref('');
const snackbar = ref(false);
const snackbarText = ref('');

const form = ref({
  appId: '',
  appSecret: '',
  redirectUri: '',
  enabled: false
});

const loadConfig = async () => {
  loading.value = true;
  error.value = '';
  try {
    const res = await axios.get('/wechat-config');
    const data = res?.data?.data ?? res?.data ?? {};
    form.value = {
      appId: data?.appId || '',
      appSecret: data?.appSecret || '',
      redirectUri: data?.redirectUri || '',
      enabled: data?.enabled || false
    };
  } catch (err) {
    error.value = err?.response?.data?.message || err?.message || 'Failed to load WeChat config';
  } finally {
    loading.value = false;
  }
};

const submit = async () => {
  saving.value = true;
  try {
    const payload = {
      appId: form.value.appId.trim(),
      appSecret: form.value.appSecret.trim(),
      redirectUri: form.value.redirectUri.trim(),
      enabled: form.value.enabled
    };
    const res = await axios.put('/wechat-config', payload);
    const data = res?.data?.data ?? payload;
    form.value = {
      appId: data?.appId || payload.appId,
      appSecret: data?.appSecret || payload.appSecret,
      redirectUri: data?.redirectUri || payload.redirectUri,
      enabled: data?.enabled !== undefined ? data.enabled : payload.enabled
    };
    snackbarText.value = t('Save Success');
    snackbar.value = true;
  } catch (err) {
    snackbarText.value = err?.response?.data?.message || err?.message || t('Save Failed');
    snackbar.value = true;
  } finally {
    saving.value = false;
  }
};

onMounted(loadConfig);
</script>

<template>
  <v-card variant="outlined" class="pa-4">
    <div class="mb-4">
      <h3 class="text-h4">{{ $t('WeChat Config Management') }}</h3>
      <p class="text-body-2 text-medium-emphasis mt-2 mb-0">{{ $t('WeChat Config Description') }}</p>
    </div>

    <v-alert v-if="error" type="error" variant="tonal" class="mb-3">{{ error }}</v-alert>
    <v-progress-linear v-if="loading" indeterminate color="primary" class="mb-4" />

    <v-row>
      <v-col cols="12" md="6">
        <v-text-field
          v-model="form.appId"
          :label="$t('WeChat App ID')"
          variant="outlined"
          :disabled="loading || saving"
          :hint="$t('WeChat App ID Hint')"
          persistent-hint
        />
      </v-col>
      <v-col cols="12" md="6">
        <v-text-field
          v-model="form.appSecret"
          :label="$t('WeChat App Secret')"
          variant="outlined"
          type="password"
          :disabled="loading || saving"
          :hint="$t('WeChat App Secret Hint')"
          persistent-hint
        />
      </v-col>
    </v-row>

    <v-row>
      <v-col cols="12" md="8">
        <v-text-field
          v-model="form.redirectUri"
          :label="$t('WeChat Redirect URI')"
          variant="outlined"
          :disabled="loading || saving"
          :hint="$t('WeChat Redirect URI Hint')"
          persistent-hint
        />
      </v-col>
      <v-col cols="12" md="4" class="d-flex align-center">
        <v-switch
          v-model="form.enabled"
          :label="$t('Enable WeChat Login')"
          color="success"
          :disabled="loading || saving"
          hide-details
          density="compact"
        />
      </v-col>
    </v-row>

    <div class="d-flex justify-end mt-2">
      <v-btn color="primary" :loading="saving" :disabled="loading" @click="submit">
        {{ $t('Save') }}
      </v-btn>
    </div>
  </v-card>

  <v-snackbar v-model="snackbar" variant="flat" location="top center" timeout="2000" color="primary" rounded="md">
    {{ snackbarText }}
  </v-snackbar>
</template>
