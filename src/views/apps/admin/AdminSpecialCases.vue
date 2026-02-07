<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { mapApi } from '@/api';
import { useI18n } from 'vue-i18n';

type MapSourceRow = {
  key: string;
  leftLayerSourceName: string;
  rightLayerSourceName: string;
  displayExtent: number[];
};

const sources = ref<MapSourceRow[]>([]);
const loading = ref(false);
const error = ref('');
const { t } = useI18n();

const form = ref({
  sourceKey: '',
  leftLayerSourceName: '',
  rightLayerSourceName: '',
  extentText: ''
});

const snackbar = ref(false);
const snackbarText = ref('');

const loadSources = async () => {
  loading.value = true;
  error.value = '';
  try {
    const res = await mapApi.getMapSources();
    const data = res?.data || {};
    sources.value = Object.keys(data).map((key) => ({
      key,
      leftLayerSourceName: data[key]?.leftLayerSourceName || '',
      rightLayerSourceName: data[key]?.rightLayerSourceName || '',
      displayExtent: data[key]?.displayExtent || []
    }));
  } catch (err: any) {
    error.value = err?.message || 'Failed to load map sources';
  } finally {
    loading.value = false;
  }
};

const parseExtent = () => {
  const raw = form.value.extentText || '';
  const parts = raw
    .split(/[,\s]+/)
    .map((v) => v.trim())
    .filter(Boolean)
    .map((v) => Number(v));
  if (parts.length !== 4 || parts.some((v) => Number.isNaN(v))) {
    return null;
  }
  return parts as number[];
};

const submit = async () => {
  const extent = parseExtent();
  if (!form.value.sourceKey.trim()) {
    snackbarText.value = t('Special Case Key Required');
    snackbar.value = true;
    return;
  }
  if (!form.value.leftLayerSourceName.trim() || !form.value.rightLayerSourceName.trim()) {
    snackbarText.value = t('Layer Required');
    snackbar.value = true;
    return;
  }
  if (!extent) {
    snackbarText.value = t('Extent Invalid');
    snackbar.value = true;
    return;
  }
  try {
    await mapApi.createMapSource({
      sourceKey: form.value.sourceKey.trim(),
      leftLayerSourceName: form.value.leftLayerSourceName.trim(),
      rightLayerSourceName: form.value.rightLayerSourceName.trim(),
      displayExtent: extent
    });
    snackbarText.value = t('Create Success');
    snackbar.value = true;
    form.value = { sourceKey: '', leftLayerSourceName: '', rightLayerSourceName: '', extentText: '' };
    await loadSources();
  } catch (err: any) {
    snackbarText.value = err?.response?.data?.message || err?.message || t('Create Failed');
    snackbar.value = true;
  }
};

onMounted(loadSources);
</script>

<template>
  <v-row>
    <v-col cols="12" lg="5">
      <v-card variant="outlined" class="pa-4">
        <h3 class="text-h4 mb-4">{{ $t('Special Case Management') }}</h3>
        <v-text-field v-model="form.sourceKey" :label="$t('Special Case Key')" variant="outlined" />
        <v-text-field v-model="form.leftLayerSourceName" :label="$t('Left Layer')" variant="outlined" />
        <v-text-field v-model="form.rightLayerSourceName" :label="$t('Right Layer')" variant="outlined" />
        <v-text-field
          v-model="form.extentText"
          :label="$t('Display Extent')"
          variant="outlined"
          :placeholder="$t('Extent Placeholder')"
          persistent-placeholder
        />
        <v-btn color="primary" class="mt-2" @click="submit">{{ $t('Create') }}</v-btn>
      </v-card>
    </v-col>
    <v-col cols="12" lg="7">
      <v-card variant="outlined" class="pa-4">
        <h3 class="text-h4 mb-4">{{ $t('Special Case List') }}</h3>
        <v-alert v-if="error" type="error" variant="tonal" class="mb-3">{{ error }}</v-alert>
        <v-progress-linear v-if="loading" indeterminate color="primary" class="mb-3" />
        <v-table v-if="!loading">
          <thead>
            <tr>
              <th>{{ $t('Special Case Key') }}</th>
              <th>{{ $t('Left Layer') }}</th>
              <th>{{ $t('Right Layer') }}</th>
              <th>{{ $t('Display Extent') }}</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in sources" :key="item.key">
              <td>{{ item.key }}</td>
              <td>{{ item.leftLayerSourceName }}</td>
              <td>{{ item.rightLayerSourceName }}</td>
              <td>{{ item.displayExtent?.join(', ') }}</td>
            </tr>
          </tbody>
        </v-table>
      </v-card>
    </v-col>
  </v-row>

  <v-snackbar v-model="snackbar" variant="flat" location="top center" timeout="2000" color="primary" rounded="md">
    {{ snackbarText }}
  </v-snackbar>
</template>
