<script setup>
import { onMounted, ref, computed } from 'vue';
import axios from '@/utils/axios';
import { useI18n } from 'vue-i18n';
import {
  getGeoserverAdminUrl,
  setGeoserverAdminUrl,
  setGeoserverBaseUrl
} from '@/utils/geobackend/geoserver';

const { t } = useI18n();
const loading = ref(false);
const saving = ref(false);
const error = ref('');
const snackbar = ref(false);
const snackbarText = ref('');

const form = ref({
  baseUrl: '',
  workspace: '',
  adminUrl: ''
});

const resolvedAdminUrl = computed(() => {
  const adminUrl = (form.value.adminUrl || '').trim();
  if (adminUrl) return adminUrl;
  const baseUrl = (form.value.baseUrl || '').trim().replace(/\/+$/, '');
  return baseUrl ? `${baseUrl}/web/` : getGeoserverAdminUrl();
});

const loadConfig = async () => {
  loading.value = true;
  error.value = '';
  try {
    const res = await axios.get('/geoserver-config');
    const data = res?.data?.data ?? res?.data ?? {};
    form.value = {
      baseUrl: data?.baseUrl || '',
      workspace: data?.workspace || '',
      adminUrl: data?.adminUrl || ''
    };
  } catch (err) {
    error.value = err?.response?.data?.message || err?.message || 'Failed to load geoserver config';
  } finally {
    loading.value = false;
  }
};

const submit = async () => {
  if (!form.value.baseUrl.trim()) {
    snackbarText.value = t('GeoServer Base URL Required');
    snackbar.value = true;
    return;
  }
  saving.value = true;
  try {
    const payload = {
      baseUrl: form.value.baseUrl.trim(),
      workspace: form.value.workspace.trim(),
      adminUrl: form.value.adminUrl.trim()
    };
    const res = await axios.put('/geoserver-config', payload);
    const data = res?.data?.data ?? payload;
    form.value = {
      baseUrl: data?.baseUrl || payload.baseUrl,
      workspace: data?.workspace || payload.workspace,
      adminUrl: data?.adminUrl || payload.adminUrl
    };
    setGeoserverBaseUrl(form.value.baseUrl);
    setGeoserverAdminUrl(form.value.adminUrl);
    snackbarText.value = t('Save Success');
    snackbar.value = true;
  } catch (err) {
    snackbarText.value = err?.response?.data?.message || err?.message || t('Save Failed');
    snackbar.value = true;
  } finally {
    saving.value = false;
  }
};

const openGeoserverConsole = () => {
  window.open(resolvedAdminUrl.value, '_blank', 'noopener');
};

onMounted(loadConfig);
</script>

<template>
  <v-card variant="outlined" class="pa-4">
    <div class="d-flex align-center justify-space-between mb-4">
      <div>
        <h3 class="text-h4">{{ $t('GeoServer Management') }}</h3>
        <p class="text-body-2 text-medium-emphasis mt-2 mb-0">{{ $t('GeoServer Config Description') }}</p>
      </div>
      <v-btn color="primary" variant="outlined" @click="openGeoserverConsole">
        {{ $t('Open GeoServer Console') }}
      </v-btn>
    </div>

    <v-alert v-if="error" type="error" variant="tonal" class="mb-3">{{ error }}</v-alert>
    <v-progress-linear v-if="loading" indeterminate color="primary" class="mb-4" />

    <v-row>
      <v-col cols="12" md="6">
        <v-text-field
          v-model="form.baseUrl"
          :label="$t('GeoServer Base URL')"
          variant="outlined"
          :disabled="loading || saving"
        />
      </v-col>
      <v-col cols="12" md="6">
        <v-text-field
          v-model="form.workspace"
          :label="$t('GeoServer Workspace')"
          variant="outlined"
          :disabled="loading || saving"
        />
      </v-col>
      <v-col cols="12">
        <v-text-field
          v-model="form.adminUrl"
          :label="$t('GeoServer Admin URL')"
          variant="outlined"
          :hint="$t('GeoServer Admin URL Hint')"
          persistent-hint
          :disabled="loading || saving"
        />
      </v-col>
      <v-col cols="12">
        <v-text-field
          :model-value="resolvedAdminUrl"
          :label="$t('Resolved GeoServer Admin URL')"
          variant="outlined"
          readonly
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
