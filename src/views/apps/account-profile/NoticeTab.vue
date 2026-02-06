<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { useI18n } from 'vue-i18n';
import axios from '@/utils/axios';

const email1 = ref(true);
const email2 = ref(false);
const email3 = ref(false);
const saving = ref(false);

const { t } = useI18n();

const fetchSettings = async () => {
  try {
    const res = await axios.get('/notifications');
    const data = res.data?.data ?? {};
    email1.value = Boolean(data.emailNotification);
    email2.value = Boolean(data.productAndSystemUpdate);
    email3.value = Boolean(data.userSurvey);
  } catch (error) {
    console.error('Failed to load notification settings', error);
  }
};

const persistSettings = async () => {
  try {
    saving.value = true;
    await axios.put('/notifications', {
      emailNotification: email1.value,
      productAndSystemUpdate: email2.value,
      userSurvey: email3.value
    });
  } catch (error) {
    console.error('Failed to update notification settings', error);
  } finally {
    saving.value = false;
  }
};

const handleUpdate = () => persistSettings();
const handleClear = () => {
  email1.value = false;
  email2.value = false;
  email3.value = false;
  persistSettings();
};

onMounted(fetchSettings);
</script>

<template>
  <v-row>
    <v-col cols="12">
      <v-card variant="flat">
        <v-card variant="outlined">
          <div class="pa-5">
            <h5 class="text-subtitle-1 mt-1">{{ $t('Email Setting') }}</h5>
          </div>
          <v-divider></v-divider>
          <v-card-text>
            <h5 class="text-subtitle-1 mb-5">{{ $t('Set Email Notification') }}</h5>
            <v-switch color="primary" v-model="email1" hide-details class="wrap-label" density="compact">
              <template v-slot:label>
                <span class="text-truncate">{{ $t('Email Notification') }}</span>
              </template></v-switch>

            <v-switch color="primary" v-model="email2" hide-details class="wrap-label" density="compact">
              <template v-slot:label>
                <span class="text-truncate">{{ $t('Product and System Update') }}</span>
              </template>
            </v-switch>

            <v-switch color="primary" v-model="email3" hide-details class="wrap-label" density="compact">
              <template v-slot:label>
                <span class="text-truncate">{{ $t('User Survey') }}</span>
              </template>
            </v-switch>

            <v-divider class="my-5"></v-divider>
            <div class="text-right">
              <v-btn color="primary" :loading="saving" :disabled="saving" @click="handleUpdate">{{ $t('Update') }}</v-btn>
              <v-btn color="error" variant="text" class="ml-2" :disabled="saving" @click="handleClear">{{ $t('Clear') }}</v-btn>
            </div>
          </v-card-text>
        </v-card>
      </v-card>
    </v-col>
  </v-row>
</template>
