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
            <v-avatar v-if="!account.avatar" size="100" class="mx-auto mb-2">
              <v-icon icon="mdi-account" size="48"></v-icon>
            </v-avatar>
            <img v-else :src="account.avatar" width="100" class="rounded-full" />
            <p class="text-subtitle-2 text-disabled font-weight-medium my-4">{{ $t('Upload/Change Avatar') }}</p>
            <input ref="fileInput" type="file" class="d-none" accept="image/png,image/jpeg" @change="onFileChange" />
            <v-btn color="primary" size="small" @click="triggerFile">{{ $t('Upload Avatar') }}</v-btn>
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
            <v-alert v-if="!isLoading && !hasData" type="info" variant="tonal" class="mb-4">
              {{ $t('No user data returned. Please complete your profile and save.') }}
            </v-alert>
            <v-row>
              <v-col cols="12">
                <v-text-field type="text" v-model="account.displayName" :label="$t('Name')" color="primary"
                  variant="outlined" :rules="nameRules" :disabled="isLoading"></v-text-field>
              </v-col>
              <v-col cols="12">
                <v-text-field type="email" v-model="account.email" :label="$t('Email Address')" color="primary"
                  variant="outlined" :rules="emailRules" :disabled="isLoading"></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="text" v-model="account.affiliation" :label="$t('Company')" color="primary" variant="outlined"
                :disabled="isLoading"></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="text" v-model="account.location" :label="$t('City')" color="primary" variant="outlined"
                :disabled="isLoading"></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="text" v-model="account.phone" :label="$t('Phone Number')" color="primary"
                variant="outlined" :disabled="isLoading"></v-text-field>
              </v-col>
            </v-row>
            <v-btn color="primary" class="mt-5" @click="updateUserInfo" :loading="isUpdating" :disabled="isLoading">
              {{ isUpdating ? $t('Updating...') : $t('Change Details') }}
              <template v-slot:loader>
                <v-progress-circular indeterminate size="20"></v-progress-circular>
              </template>
            </v-btn>
          </v-card-text>
        </v-card>
      </v-card>
    </v-col>
  
  <v-dialog v-model="showCropper" max-width="420">
    <v-card>
      <v-card-title>{{ $t('Upload Avatar') }}</v-card-title>
      <v-card-text>
        <div class="d-flex justify-center">
          <canvas
            ref="cropCanvas"
            class="avatar-crop-canvas"
            @pointerdown="onPointerDown"
            @pointermove="onPointerMove"
            @pointerup="onPointerUp"
            @pointerleave="onPointerUp"
          ></canvas>
        </div>
        <v-slider
          v-model="cropScale"
          :min="minScale"
          :max="maxScale"
          step="0.01"
          class="mt-4"
          @update:modelValue="onScaleChange"
        ></v-slider>
        <v-alert v-if="uploadError" type="error" density="compact" variant="tonal">{{ uploadError }}</v-alert>
      </v-card-text>
      <v-card-actions class="justify-end">
        <v-btn variant="text" @click="showCropper = false">{{ $t('Cancel') }}</v-btn>
        <v-btn color="primary" :loading="uploading" @click="uploadCroppedAvatar">{{ $t('Confirm') }}</v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</v-row>
  <v-snackbar v-model="showSuccess" :timeout="2000" color="success" location="bottom right">
    {{ $t('Details updated successfully') }}
  </v-snackbar>
</template>

<script setup lang="ts">
import { onMounted, ref, nextTick } from 'vue';
import { useI18n } from 'vue-i18n';
import { userApi } from '@/api';
import serverconfig from '@/serverconfig';
import axios from '@/utils/axios';

const { t } = useI18n();

const emailRules = ref([
  (v: string) => !v || /.+@.+\..+/.test(v) || t('E-mail must be valid')
]);

const nameRules = ref([
  (v: string) => !!v || t('Name is required')
]);

const defaultAccount = {
  avatar: '',
  displayName: '',
  email: '',
  affiliation: '',
  location: '',
  phone: ''
};

const hasAnyUserData = (data: Record<string, any>) => {
  if (!data) return false;
  return ['displayName', 'email', 'affiliation', 'location', 'phone', 'avatar'].some((key) => {
    const value = data[key];
    if (value === null || value === undefined) return false;
    return String(value).trim().length > 0;
  });
};

const normalizeAvatarUrl = (url: string) => {
  if (!url) return '';
  if (/^https?:\/\//i.test(url)) return url;
  const base = (serverconfig as any)?.serverUrl?.replace(/\/$/, '') || '';
  if (!base) return url;
  return `${base}${url.startsWith('/') ? '' : '/'}${url}`;
};

const account: any = ref({ ...defaultAccount });

const fileInput = ref<HTMLInputElement | null>(null);
const showCropper = ref(false);
const cropCanvas = ref<HTMLCanvasElement | null>(null);
const cropImage = ref<HTMLImageElement | null>(null);
const cropScale = ref(1);
const minScale = ref(1);
const maxScale = ref(4);
const cropOffset = ref({ x: 0, y: 0 });
const dragging = ref(false);
const dragStart = ref({ x: 0, y: 0 });
const dragOrigin = ref({ x: 0, y: 0 });
const uploadError = ref('');
const uploading = ref(false);
let lastScale = 1;

const triggerFile = () => {
  fileInput.value?.click();
};

const clamp = (val: number, min: number, max: number) => Math.min(max, Math.max(min, val));

const drawCrop = () => {
  const canvas = cropCanvas.value;
  const img = cropImage.value;
  if (!canvas || !img) return;
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  const size = canvas.width;
  const scale = cropScale.value;
  const w = img.width * scale;
  const h = img.height * scale;
  let x = cropOffset.value.x;
  let y = cropOffset.value.y;
  const minX = size - w;
  const minY = size - h;
  x = clamp(x, minX, 0);
  y = clamp(y, minY, 0);
  cropOffset.value = { x, y };
  ctx.clearRect(0, 0, size, size);
  ctx.drawImage(img, x, y, w, h);
};

const setupCropper = async (img: HTMLImageElement) => {
  await nextTick();
  const canvas = cropCanvas.value;
  if (!canvas) return;
  const size = 320;
  canvas.width = size;
  canvas.height = size;
  const scale = Math.max(size / img.width, size / img.height);
  minScale.value = scale;
  cropScale.value = scale;
  lastScale = scale;
  const w = img.width * scale;
  const h = img.height * scale;
  cropOffset.value = { x: (size - w) / 2, y: (size - h) / 2 };
  drawCrop();
};

const onFileChange = (event: Event) => {
  uploadError.value = '';
  const input = event.target as HTMLInputElement;
  const file = input.files?.[0];
  if (!file) return;

  if (!['image/jpeg', 'image/png'].includes(file.type)) {
    uploadError.value = 'Only JPG/PNG allowed (<=2MB).';
    input.value = '';
    return;
  }
  if (file.size > 2 * 1024 * 1024) {
    uploadError.value = 'File too large (max 2MB).';
    input.value = '';
    return;
  }

  const url = URL.createObjectURL(file);
  const img = new Image();
  img.onload = () => {
    URL.revokeObjectURL(url);
    cropImage.value = img;
    showCropper.value = true;
    setupCropper(img);
  };
  img.onerror = () => {
    URL.revokeObjectURL(url);
    uploadError.value = 'Failed to load image.';
  };
  img.src = url;
  input.value = '';
};

const onPointerDown = (event: PointerEvent) => {
  dragging.value = true;
  dragStart.value = { x: event.clientX, y: event.clientY };
  dragOrigin.value = { ...cropOffset.value };
};

const onPointerMove = (event: PointerEvent) => {
  if (!dragging.value) return;
  const dx = event.clientX - dragStart.value.x;
  const dy = event.clientY - dragStart.value.y;
  cropOffset.value = { x: dragOrigin.value.x + dx, y: dragOrigin.value.y + dy };
  drawCrop();
};

const onPointerUp = () => {
  dragging.value = false;
};

const onScaleChange = (val: number) => {
  const canvas = cropCanvas.value;
  const img = cropImage.value;
  if (!canvas || !img) return;
  const size = canvas.width;
  const cx = (size / 2 - cropOffset.value.x) / lastScale;
  const cy = (size / 2 - cropOffset.value.y) / lastScale;
  cropScale.value = val;
  cropOffset.value = { x: size / 2 - cx * val, y: size / 2 - cy * val };
  lastScale = val;
  drawCrop();
};

const uploadCroppedAvatar = async () => {
  uploadError.value = '';
  const canvas = cropCanvas.value;
  if (!canvas) return;
  uploading.value = true;
  try {
    const blob: Blob | null = await new Promise((resolve) => canvas.toBlob(resolve, 'image/png', 0.92));
    if (!blob) {
      uploadError.value = 'Failed to generate image.';
      return;
    }
    if (blob.size > 2 * 1024 * 1024) {
      uploadError.value = 'Cropped image too large (max 2MB).';
      return;
    }
    const form = new FormData();
    form.append('file', blob, 'avatar.png');
    const res: any = await axios.post('/upload-avatar', form, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    const data = res?.data?.data || res?.data?.user?.data;
    if (data?.avatar) {
      account.value.avatar = normalizeAvatarUrl(data.avatar);
    }
    showCropper.value = false;
  } catch (err: any) {
    uploadError.value = err?.message || 'Upload failed.';
  } finally {
    uploading.value = false;
  }
};

const isLoading = ref(true);
const hasData = ref(true);

// 当前服务器是否在处理更新用户操作�?
const isUpdating = ref(false);
// 当前更新操作是否成功�?
const showSuccess = ref(false);

// 更新已登录用户的信息�?
const updateUserInfo = async () => {
    isUpdating.value = true;
    try {
      const res = await userApi.updateUserInfo({
        // @ts-ignore
        displayName: account.value.displayName,
        email: account.value.email,
        phone: account.value.phone,
        location: account.value.location,
        affiliation: account.value.affiliation,
      });
      if (true) {
        // 由于更新接口未返回用户信息，重新获取最新用户数�?
        const userRes = await userApi.getUserInfo();
        if (userRes.status === 'ok' && userRes.user && userRes.user.data) {
          const payload = userRes.user.data;
          account.value = {
            ...defaultAccount,
            ...payload,
            avatar: normalizeAvatarUrl(payload.avatar || ''),
            // @ts-ignore
            affiliation: payload.affiliation || '',
            // @ts-ignore
            location: payload.location || '',
            // @ts-ignore
            phone: payload.phone || '',
            // @ts-ignore
            displayName: payload.displayName || ''
          };
          hasData.value = hasAnyUserData(payload);
        } else {
          account.value = { ...defaultAccount };
          hasData.value = false;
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
  isLoading.value = true;
  try {
    const res = await userApi.getUserInfo();
    if (res.status === 'ok' && res.user && res.user.data) {
      const payload = res.user.data;
      account.value = {
        ...defaultAccount,
        ...payload,
        avatar: normalizeAvatarUrl(payload.avatar || ''),
        // @ts-ignore
        affiliation: payload.affiliation || '',
        // @ts-ignore
        location: payload.location || '',
        // @ts-ignore
        phone: payload.phone || '',
        // @ts-ignore
        displayName: payload.displayName || ''
      };
      hasData.value = hasAnyUserData(payload);
    } else {
      account.value = { ...defaultAccount };
      hasData.value = false;
    }
  } catch (error) {
    console.error('Failed to load user info', error);
    account.value = { ...defaultAccount };
    hasData.value = false;
  } finally {
    isLoading.value = false;
  }
});
</script>


<style lang="scss">
  .avatar-crop-canvas {
    width: 320px;
    height: 320px;
    border-radius: 8px;
    background: #f5f5f5;
    touch-action: none;
    cursor: grab;
  }
</style>
