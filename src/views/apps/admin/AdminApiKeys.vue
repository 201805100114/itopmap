<script setup>
import { onMounted, ref } from 'vue';
import axios from '@/utils/axios';
import { useI18n } from 'vue-i18n';
import { clearApiKeyCache } from '@/utils/mapApiKeys';

const { t } = useI18n();
const loading = ref(false);
const saving = ref(false);
const error = ref('');
const snackbar = ref(false);
const snackbarText = ref('');

const form = ref({
  maptilerKey: '',
  bingKey: ''
});

const loadConfig = async () => {
  loading.value = true;
  error.value = '';
  try {
    const res = await axios.get('/api-key-config');
    const data = res?.data?.data ?? res?.data ?? {};
    form.value = {
      maptilerKey: data?.maptilerKey || '',
      bingKey: data?.bingKey || ''
    };
  } catch (err) {
    error.value = err?.response?.data?.message || err?.message || 'Failed to load API key config';
  } finally {
    loading.value = false;
  }
};

const submit = async () => {
  saving.value = true;
  try {
    const payload = {
      maptilerKey: form.value.maptilerKey.trim(),
      bingKey: form.value.bingKey.trim()
    };
    const res = await axios.put('/api-key-config', payload);
    const data = res?.data?.data ?? payload;
    form.value = {
      maptilerKey: data?.maptilerKey || payload.maptilerKey,
      bingKey: data?.bingKey || payload.bingKey
    };
    clearApiKeyCache();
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
      <h3 class="text-h4">{{ $t('API Key Management') }}</h3>
      <p class="text-body-2 text-medium-emphasis mt-2 mb-0">{{ $t('API Key Config Description') }}</p>
    </div>

    <v-alert v-if="error" type="error" variant="tonal" class="mb-3">{{ error }}</v-alert>
    <v-progress-linear v-if="loading" indeterminate color="primary" class="mb-4" />

    <v-row>
      <v-col cols="12" md="6">
        <v-text-field
          v-model="form.maptilerKey"
          :label="$t('MapTiler API Key')"
          variant="outlined"
          :disabled="loading || saving"
          :hint="$t('MapTiler API Key Hint')"
          persistent-hint
        />
      </v-col>
      <v-col cols="12" md="6">
        <v-text-field
          v-model="form.bingKey"
          :label="$t('Bing Maps API Key')"
          variant="outlined"
          :disabled="loading || saving"
          :hint="$t('Bing Maps API Key Hint')"
          persistent-hint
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
