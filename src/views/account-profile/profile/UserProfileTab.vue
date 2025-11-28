<template>
  <v-row>
    <v-col cols="12" lg="4">
      <v-card variant="flat">
        <v-card variant="outlined">
          <div class="pa-6">
            <h5 class="text-subtitle-1">{{ $t('Account avatar') }}</h5>
          </div>
          <v-divider></v-divider>
          <v-card-text class="text-center">
            <img :src="account.avatar" width="100" class="rounded-full" />
            <p class="text-subtitle-2 text-disabled font-weight-medium my-4">{{ $t('Upload/Change Avatar') }}</p>
            <v-btn color="primary" size="small">{{ $t('Upload Avatar') }}</v-btn>
          </v-card-text>
        </v-card>
      </v-card>
    </v-col>
    <v-col cols="12" lg="8">
      <v-card variant="flat">
        <v-card variant="outlined">
          <div class="px-5 py-6">
            <h5 class="text-subtitle-1">{{ $t('Edit Account Details') }}</h5>
          </div>
          <v-divider></v-divider>
          <v-card-text>
            <v-row>
              <v-col cols="12">
                <v-text-field type="text" v-model="account.displayName" :label="$t('Name')" color="primary"
                  variant="outlined" :rules="nameRules"></v-text-field>
              </v-col>
              <v-col cols="12">
                <v-text-field type="email" v-model="account.email" :label="$t('Email Address')" color="primary"
                  variant="outlined" :rules="emailRules"></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="text" v-model="account.affiliation" :label="$t('Company')" color="primary" variant="outlined"
                ></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="text" v-model="account.location" :label="$t('City')" color="primary" variant="outlined"
                ></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="text" v-model="account.phone" :label="$t('Phone Number')" color="primary"
                variant="outlined"></v-text-field>
              </v-col>
            </v-row>
            <v-btn color="primary" class="mt-5" @click="updateUserInfo" :loading="isUpdating">
              {{ isUpdating ? $t('Updating...') : $t('Change Details') }}
              <template v-slot:loader>
                <v-progress-circular indeterminate size="20"></v-progress-circular>
              </template>
            </v-btn>
          </v-card-text>
        </v-card>
      </v-card>
    </v-col>
  </v-row>
  <v-snackbar v-model="showSuccess" :timeout="2000" color="success" location="bottom right">
    {{ $t('Details updated successfully') }}
  </v-snackbar>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { useI18n } from 'vue-i18n';
import { userApi } from '@/api';

const { t } = useI18n();

const emailRules = ref([
  (v: string) => !v || /.+@.+\..+/.test(v) || t('E-mail must be valid')
]);

const nameRules = ref([
  (v: string) => !!v || t('Name is required')
]);

const account: any = ref({});

// 当前服务器是否在处理更新用户操作。
const isUpdating = ref(false);
// 当前更新操作是否成功。
const showSuccess = ref(false);

// 更新已登录用户的信息。
const updateUserInfo = async () => {
    isUpdating.value = true;
    try {
      const res = await userApi.updateUserInfo({
        // @ts-ignore
        displayName: account.value.displayName,
        phone: account.value.phone,
        location: account.value.location,
        affiliation: account.value.affiliation,
      });
      if (true) {
        // 由于更新接口未返回用户信息，重新获取最新用户数据
        const userRes = await userApi.getUserInfo();
        if (userRes.status === 'ok' && userRes.user.data) {
          account.value = userRes.user.data;
        }
        showSuccess.value = true;
        setTimeout(() => showSuccess.value = false, 2000);
      }
    } catch (error) {
      console.error('更新用户信息失败', error);
    } finally {
      isUpdating.value = false;
    }
  };

onMounted(async () => {
  const res = await userApi.getUserInfo();
  if (res.status === 'ok' && res.user) {
    account.value = {
      ...res.user.data,
      // @ts-ignore
      affiliation: res.user.data.affiliation || '',
      // @ts-ignore
      location: res.user.data.location || '',
      // @ts-ignore
      phone: res.user.data.phone || '',
      // @ts-ignore
      displayName: res.user.data.displayName || ''
    };
  }
});
</script>
