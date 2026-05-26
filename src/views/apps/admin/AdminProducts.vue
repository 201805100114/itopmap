<script setup>
import { ref, onMounted } from 'vue';
import axios from '@/utils/axios';
import { useI18n } from 'vue-i18n';

const { t } = useI18n();
const products = ref([]);
const loading = ref(false);
const error = ref('');

const dialog = ref(false);
const isEdit = ref(false);
const form = ref({
  id: 0,
  name: '',
  displayName: '',
  description: '',
  salePrice: null,
  offerPrice: null,
  rating: null,
  popularity: null,
  image: '',
  state: '',
  categories: '',
  markdownPath: '',
  type: 'standard'
});

const snackbar = ref(false);
const snackbarText = ref('');

const loadProducts = async () => {
  loading.value = true;
  error.value = '';
  try {
    const res = await axios.get('/admin/products');
    const data = res && res.data ? (res.data.data || res.data) : [];
    products.value = data || [];
  } catch (err) {
    error.value = (err && err.message) || 'Failed to load products';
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
    name: '',
    displayName: '',
    description: '',
    salePrice: null,
    offerPrice: null,
    rating: null,
    popularity: null,
    image: '',
    state: '',
    categories: '',
    markdownPath: '',
    type: 'standard'
  };
  dialog.value = true;
};

const resolveProductDisplayName = (item) => {
  const explicitTitle = (item && (item.displayName || item.title)) || '';
  if (explicitTitle) return explicitTitle;

  const rawName = (item && item.name) || '';
  if (!rawName) return '';

  const translated = t(rawName);
  return translated !== rawName ? translated : rawName;
};

const resolveProductDescription = (item) => {
  const rawDescription = (item && item.description) || '';
  if (!rawDescription) return '';

  const translated = t(rawDescription);
  return translated !== rawDescription ? translated : rawDescription;
};

const openEdit = (item) => {
  isEdit.value = true;
  const imageStr = (item && Array.isArray(item.images) && item.images.length)
    ? item.images.join(',')
    : (item?.image || '');
  form.value = {
    ...item,
    name: item?.name || '',
    displayName: resolveProductDisplayName(item),
    description: resolveProductDescription(item),
    image: imageStr
  };
  dialog.value = true;
};

const submit = async () => {
  if (!form.value.displayName || !form.value.displayName.trim()) {
    snackbarText.value = t('Product Name Required');
    snackbar.value = true;
    return;
  }
  const rawName = (form.value.name || '').trim();
  const displayName = form.value.displayName.trim();
  const rawNameTranslated = rawName ? t(rawName) : '';
  const isRawNameI18nKey = !!rawName && rawNameTranslated !== rawName;
  const displayUnchangedFromI18n = isRawNameI18nKey && displayName === rawNameTranslated;
  const rawDescription = (isEdit.value ? products.value.find((p) => p.id === form.value.id)?.description : '') || '';
  const rawDescriptionTranslated = rawDescription ? t(rawDescription) : '';
  const isRawDescriptionI18nKey = !!rawDescription && rawDescriptionTranslated !== rawDescription;
  const inputDescription = (form.value.description || '').trim();
  const descriptionUnchangedFromI18n = isRawDescriptionI18nKey && inputDescription === rawDescriptionTranslated;

  const payload = {
    name: displayUnchangedFromI18n ? rawName : displayName,
    description: descriptionUnchangedFromI18n ? rawDescription : (form.value.description || ''),
    salePrice: toNumber(form.value.salePrice),
    offerPrice: toNumber(form.value.offerPrice),
    rating: toNumber(form.value.rating),
    popularity: toNumber(form.value.popularity),
    image: form.value.image || '',
    state: form.value.state || '',
    categories: form.value.categories || '',
    markdownPath: form.value.markdownPath || '',
    type: form.value.type || 'standard'
  };
  try {
    if (isEdit.value) {
      await axios.put(`/admin/products/${form.value.id}`, payload);
    } else {
      await axios.post('/admin/products', payload);
    }
    dialog.value = false;
    snackbarText.value = t('Save Success');
    snackbar.value = true;
    await loadProducts();
  } catch (err) {
    const responseMessage =
      err && err.response && err.response.data && err.response.data.message
        ? err.response.data.message
        : '';
    snackbarText.value = responseMessage || (err && err.message) || t('Save Failed');
    snackbar.value = true;
  }
};

onMounted(loadProducts);
</script>

<template>
  <v-card variant="outlined" class="pa-4">
    <div class="d-flex align-center justify-space-between mb-4">
      <h3 class="text-h4">{{ $t('Product Management') }}</h3>
      <v-btn color="primary" @click="openCreate">{{ $t('Add Product') }}</v-btn>
    </div>
    <v-alert v-if="error" type="error" variant="tonal" class="mb-3">{{ error }}</v-alert>
    <v-progress-linear v-if="loading" indeterminate color="primary" class="mb-3" />
    <v-table v-if="!loading">
      <thead>
        <tr>
          <th>{{ $t('Product Name') }}</th>
          <th>{{ $t('Type') }}</th>
          <th>{{ $t('Offer Price') }}</th>
          <th>{{ $t('Sale Price') }}</th>
          <th>{{ $t('Rating') }}</th>
          <th>{{ $t('Popularity') }}</th>
          <th>{{ $t('Actions') }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="item in products" :key="item.id">
          <td class="text-truncate" style="max-width: 220px">{{ resolveProductDisplayName(item) }}</td>
          <td>{{ (item && item.type) === 'professional' ? $t('Professional') : $t('Standard') }}</td>
          <td>{{ displayValue(item.offerPrice) }}</td>
          <td>{{ displayValue(item.salePrice) }}</td>
          <td>{{ displayValue(item.rating) }}</td>
          <td>{{ displayValue(item.popularity) }}</td>
          <td>
            <v-btn size="small" variant="outlined" color="primary" @click="openEdit(item)">
              {{ $t('Edit') }}
            </v-btn>
          </td>
        </tr>
      </tbody>
    </v-table>
  </v-card>

  <v-dialog v-model="dialog" max-width="720">
    <v-card>
      <v-card-title class="text-h5">
        {{ isEdit ? $t('Edit Product') : $t('Add Product') }}
      </v-card-title>
      <v-card-text>
        <v-row>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.displayName" :label="$t('Product Name')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-select v-model="form.type" :label="$t('Product Type')" variant="outlined"
              :items="[{ title: $t('Standard'), value: 'standard' }, { title: $t('Professional'), value: 'professional' }]" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.state" :label="$t('State')" variant="outlined" />
          </v-col>
          <v-col cols="12">
            <v-text-field v-model="form.description" :label="$t('Product Description')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.offerPrice" :label="$t('Offer Price')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.salePrice" :label="$t('Sale Price')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.rating" :label="$t('Rating')" variant="outlined" />
          </v-col>
          <v-col cols="12" md="6">
            <v-text-field v-model="form.popularity" :label="$t('Popularity')" variant="outlined" />
          </v-col>
          <v-col cols="12">
            <v-textarea v-model="form.image" :label="$t('Image URLs')" variant="outlined" :hint="$t('Comma-separated multiple image URLs, e.g. /images/a.jpg,/images/b.jpg')" persistent-hint />
          </v-col>
          <v-col cols="12">
            <v-text-field v-model="form.categories" :label="$t('Categories')" variant="outlined" />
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
