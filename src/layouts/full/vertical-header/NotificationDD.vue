<script setup lang="ts">
import { ref } from 'vue';
import { BuildingStoreIcon, SendIcon, MailboxIcon, PhotoIcon } from 'vue-tabler-icons';
import { useI18n } from 'vue-i18n';

const notificationDD = ref(['所有通知', '最新', '未读', '其他']);
const selectNotify = ref(['所有通知']);
const { t } = useI18n();
</script>

<template>
  <!-- ---------------------------------------------- -->
  <!-- notifications DD -->
  <!-- ---------------------------------------------- -->
  <div class="pa-4">
    <div class="d-flex align-center justify-space-between mb-3">
      <h6 class="text-subtitle-1">
        {{ $t('All Notification') }}
        <v-chip color="warning" variant="flat" size="small" class="ml-2 text-white">01</v-chip>
      </h6>
      <a href="#" class="text-decoration-underline text-primary text-subtitle-2">{{ $t('Mark All as Readed') }}</a>
    </div>
    <v-select :items="notificationDD" v-model="selectNotify" color="primary" variant="outlined" density="default"
      hide-details></v-select>
  </div>
  <v-divider></v-divider>
  <perfect-scrollbar style="height: calc(100vh - 300px); max-height: 650px">
    <v-list class="py-0" lines="three">
      <v-list-item value="" active-color="secondary">
        <template v-slot:prepend>
          <v-avatar size="40" class="mr-3 py-2">
            <img src="https://itopmap.com/static/media/user-round.13b5a31b.svg" width="40" alt="Julia" />
          </v-avatar>
        </template>
        <div class="d-inline-flex align-center justify-space-between w-100">
          <h6 class="text-subtitle-1 font-weight-regular">{{ $t('John Dior') }}</h6>
          <span class="text-subtitle-2 text-medium-emphasis">{{ $t('Two minutes ago') }}</span>
        </div>

        <p class="text-subtitle-2 text-medium-emphasis mt-1">
          {{ $t('A Fact') }}
        </p>
        <div class="mt-3">
          <v-chip size="small" :text="t('Unread')" color="error" variant="tonal" class="mr-2" />
          <v-chip size="small" :text="t('Latest')" color="warning" variant="tonal" />
        </div>
      </v-list-item>
      <v-divider></v-divider>
      <v-list-item value="" active-color="secondary">
        <template v-slot:prepend>
          <v-avatar size="40" variant="flat" color="lightsuccess" class="mr-3 py-2 text-success">
            <BuildingStoreIcon size="20" />
          </v-avatar>
        </template>
        <div class="d-inline-flex align-center justify-space-between w-100">
          <h6 class="text-subtitle-1">{{ $t('Store Verification completed') }}</h6>
          <span class="text-subtitle-2 text-medium-emphasis">{{ $t('Two minutes ago') }}</span>
        </div>

        <p class="text-subtitle-2 text-medium-emphasis mt-1">{{ $t('We have successfully received your request') }}</p>
        <div class="mt-3">
          <v-chip size="small" color="error" :text="t('Unread')" variant="tonal" />
        </div>
      </v-list-item>
      <v-divider></v-divider>
      <v-list-item value="" active-color="secondary">
        <template v-slot:prepend>
          <v-avatar size="40" variant="flat" color="lightprimary" class="mr-3 py-2 text-primary">
            <MailboxIcon size="20" />
          </v-avatar>
        </template>
        <div class="d-inline-flex align-center justify-space-between w-100">
          <h6 class="text-subtitle-1">{{ $t('Check your Email') }}</h6>
          <span class="text-subtitle-2 text-medium-emphasis">{{ $t('Two minutes ago') }}</span>
        </div>

        <p class="text-subtitle-2 text-medium-emphasis mt-1">
          {{t('A Special Gift')}}
        </p>
        <div class="mt-3">
          <v-btn color="primary" variant="flat">
            <template v-slot:append>
              <SendIcon size="20" />
            </template>
            {{ $t('Mail') }}
          </v-btn>
        </div>
      </v-list-item>
      <v-divider></v-divider>
      <v-list-item value="" active-color="secondary">
        <template v-slot:prepend>
          <v-avatar size="40" class="mr-3 py-2">
            <img src="https://itopmap.com/static/media/user-round.13b5a31b.svg" width="40" alt="Julia" />
          </v-avatar>
        </template>
        <div class="d-inline-flex align-center justify-space-between w-100">
          <h6 class="text-subtitle-1">{{ $t('John Dior') }}</h6>
          <span class="text-subtitle-2 text-medium-emphasis">{{ $t('Two minutes ago') }}</span>
        </div>

        <p class="text-subtitle-2 mt-1">
          <span class="font-weight-medium">{{ t('On January 21, 2020') }}</span>
          <span class="text-medium-emphasis">{{ t('Two files were uploaded') }}</span>
        </p>
        <div class="mt-3 bg-lightsecondary rounded pa-5 d-flex align-center">
          <PhotoIcon size="20" />
          <span class="ml-2 text-subtitle-1">{{ $t('Presentation images.jpg') }}</span>
        </div>
      </v-list-item>
      <v-divider></v-divider>
      <v-list-item value="" active-color="secondary">
        <template v-slot:prepend>
          <v-avatar size="40" class="mr-3 py-2">
            <img src="https://itopmap.com/static/media/user-round.13b5a31b.svg" width="40" alt="Julia" />
          </v-avatar>
        </template>
        <div class="d-inline-flex align-center justify-space-between w-100">
          <h6 class="text-subtitle-1">{{ $t('John Dior') }}</h6>
          <span class="text-subtitle-2 text-medium-emphasis">{{ $t('Two minutes ago') }}</span>
        </div>

        <p class="text-subtitle-2 mt-1 text-medium-emphasis mb-3">
          {{ $t('A Fact') }}
        </p>
        <v-chip size="small" color="success" :text="t('Confirm the Account')" />
      </v-list-item>
    </v-list>
  </perfect-scrollbar>
  <v-divider></v-divider>
  <div class="pa-2 text-center">
    <v-btn color="primary" variant="text">{{ $t('Read All') }}</v-btn>
  </div>
</template>
