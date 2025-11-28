<script setup lang="ts">
import { ref } from 'vue';
import { useI18n } from 'vue-i18n'; 

const { t } = useI18n();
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
                <v-text-field type="text" :label="t('Old Password')" color="primary" variant="outlined"
                  hide-details></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="email" :label="t('New Password')" color="primary" variant="outlined"
                  hide-details></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="text" :label="t('Confirm New Password')" color="primary" variant="outlined"
                  hide-details></v-text-field>
              </v-col>
            </v-row>
            <v-btn color="primary" class="mt-5">{{ $t('Change Password') }}</v-btn>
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
