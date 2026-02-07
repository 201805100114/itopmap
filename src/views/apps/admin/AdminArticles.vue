<script setup>
import { ref, onMounted } from 'vue';
import axios from '@/utils/axios';
import { useI18n } from 'vue-i18n';

const { t } = useI18n();
const articles = ref([]);
const loading = ref(false);
const error = ref('');

const dialog = ref(false);
const isEdit = ref(false);
const form = ref({
  id: 0,
  title: '',
  subtitle: '',
  author: '',
  authorimg: '',
  description: '',
  image: '',
  categories: '',
  keywords: '',
  created: '',
  markdownPath: '',
  visitors: 0
});

const snackbar = ref(false);
const snackbarText = ref('');

const loadArticles = async () => {
  loading.value = true;
  error.value = '';
  try {
    const res = await axios.get('/admin/articles');
    const data = res && res.data ? (res.data.data || res.data) : [];
    articles.value = data || [];
  } catch (err) {
    error.value = (err && err.message) || 'Failed to load articles';
  } finally {
    loading.value = false;
  }
};

const displayValue = (val) => {
  if (val === null || val === undefined || val === '') return '-';
  return val;
};

const toNumber = (val) => {
  if (val === null || val === undefined || val === '') return null;
  const num = Number(val);
  return Number.isNaN(num) ? null : num;
};

const openCreate = () => {
  isEdit.value = false;
  form.value = {
    id: 0,
    title: '',
    subtitle: '',
    author: '',
    authorimg: '',
    description: '',
    image: '',
    categories: '',
    keywords: '',
    created: '',
    markdownPath: '',
    visitors: 0
  };
  dialog.value = true;
};

const openEdit = (item) => {
  isEdit.value = true;
  form.value = {
    id: item.id,
    title: item.title || '',
    subtitle: item.subtitle || '',
    author: item.author || '',
    authorimg: item.authorimg || '',
    description: item.description || '',
    image: item.image || '',
    categories: item.categories || '',
    keywords: item.keywords || '',
    created: item.created || '',
    markdownPath: item.markdownPath || '',
    visitors: item.visitors || 0
  };
  dialog.value = true;
};

const submit = async () => {
  if (!form.value.title || !form.value.title.trim()) {
    snackbarText.value = t('Article Title Required');
    snackbar.value = true;
    return;
  }
  const payload = {
    title: form.value.title.trim(),
    subtitle: form.value.subtitle || '',
    author: form.value.author || '',
    authorimg: form.value.authorimg || '',
    description: form.value.description || '',
    image: form.value.image || '',
    categories: form.value.categories || '',
    keywords: form.value.keywords || '',
    created: form.value.created || '',
    markdownPath: form.value.markdownPath || '',
    visitors: toNumber(form.value.visitors)
  };
  try {
    if (isEdit.value) {
      await axios.put(`/admin/articles/${form.value.id}`, payload);
    } else {
      await axios.post('/admin/articles', payload);
    }
    dialog.value = false;
    snackbarText.value = t('Save Success');
    snackbar.value = true;
    await loadArticles();
  } catch (err) {
    const responseMessage =
      err && err.response && err.response.data && err.response.data.message
        ? err.response.data.message
        : '';
    snackbarText.value = responseMessage || (err && err.message) || t('Save Failed');
    snackbar.value = true;
  }
};

onMounted(loadArticles);
</script>

<template>
  <v-card variant="outlined" class="pa-4">
    <div class="d-flex align-center justify-space-between mb-4">
      <h3 class="text-h4">{{ $t('Article Management') }}</h3>
      <v-btn color="primary" @click="openCreate">{{ $t('Add Article') }}</v-btn>
    </div>
    <v-alert v-if="error" type="error" variant="tonal" class="mb-3">{{ error }}</v-alert>
    <v-progress-linear v-if="loading" indeterminate color="primary" class="mb-3" />
    <v-table v-if="!loading">
      <thead>
        <tr>
          <th>{{ $t('Article Title') }}</th>
          <th>{{ $t('Created Date') }}</th>
          <th>{{ $t('Visitors') }}</th>
          <th>{{ $t('Actions') }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="item in articles" :key="item.id">
          <td class="text-truncate" style="max-width: 240px">{{ item.title }}</td>
          <td>{{ displayValue(item.created) }}</td>
          <td>{{ displayValue(item.visitors) }}</td>
          <td>
            <v-btn size="small" variant="outlined" color="primary" @click="openEdit(item)">
              {{ $t('Edit') }}
            </v-btn>
          </td>
        </tr>
      </tbody>
    </v-table>
  </v-card>

  <v-dialog v-model="dialog" max-width="820">
    <v-card>
      <v-card-title class="text-h5">
        {{ isEdit ? $t('Edit Article') : $t('Add Article') }}
      </v-card-title>
      <v-card-text>
        <v-row>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.title" :label="$t('Article Title')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.subtitle" :label="$t('Article Subtitle')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.author" :label="$t('Author')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.authorimg" :label="$t('Author Image')" variant="outlined" />
          </v-col>
          <v-col cols="12">
            <v-text-field v-model="form.description" :label="$t('Article Description')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.image" :label="$t('Cover Image')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.created" :label="$t('Created Date')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.categories" :label="$t('Categories')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.keywords" :label="$t('Keywords')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.visitors" :label="$t('Visitors')" variant="outlined" />
          </v-col>
          <v-col cols="12">
            <v-text-field v-model="form.markdownPath" :label="$t('Markdown Path')" variant="outlined" />
          </v-col>
        </v-row>
      </v-card-text>
      <v-card-actions class="justify-end">
        <v-btn variant="text" @click="dialog = false">{{ $t('Cancel') }}</v-btn>
        <v-btn color="primary" @click="submit">{{ $t('Save') }}</v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>

  <v-snackbar v-model="snackbar" variant="flat" location="top center" timeout="2000" color="primary" rounded="md">
    {{ snackbarText }}
  </v-snackbar>
</template>
