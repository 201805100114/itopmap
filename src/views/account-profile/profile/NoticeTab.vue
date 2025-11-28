<script setup lang="ts">
import { ref } from 'vue';
import { useI18n } from 'vue-i18n';

const email1 = ref(true);
const email2 = ref(false);
const email3 = ref(false);

const { t } = useI18n();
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
              <v-btn color="primary">{{ $t('Update') }}</v-btn>
              <v-btn color="error" variant="text" class="ml-2">{{ $t('Clear') }}</v-btn>
            </div>
          </v-card-text>
        </v-card>
      </v-card>
    </v-col>
  </v-row>
</template>
