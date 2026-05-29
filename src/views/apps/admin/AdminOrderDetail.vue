<template>
  <v-row>
    <v-col cols="12">
      <v-btn variant="text" color="primary" @click="router.push('/admin/orders')">返回列表</v-btn>
    </v-col>
    <v-col cols="12">
      <v-card variant="outlined">
        <v-card-title class="text-h5">订单详情</v-card-title>
        <v-card-text>
          <v-progress-linear v-if="loading" indeterminate color="primary" class="mb-4" />
          <v-row v-if="order">
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">订单号</div>
              <div class="text-body-1">{{ order.id }}</div>
            </v-col>
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">用户</div>
              <div class="text-body-1">{{ order.user?.displayName || order.user?.username || '-' }}</div>
            </v-col>
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">支付方式</div>
              <div class="text-body-1">{{ order.paymentMethod || '-' }}</div>
            </v-col>
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">总价</div>
              <div class="text-body-1">{{ order.total ?? '-' }}</div>
            </v-col>
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">状态</div>
              <div class="text-body-1">{{ order.status || '-' }}</div>
              <div class="status-actions mt-3">
                <v-select
                  v-model="selectedStatus"
                  :items="statusOptions"
                  item-title="title"
                  item-value="value"
                  density="compact"
                  variant="outlined"
                  hide-details
                  class="status-select"
                />
                <v-btn
                  size="small"
                  color="primary"
                  variant="flat"
                  class="status-btn"
                  :loading="updating"
                  :disabled="updating"
                  @click="updateStatus"
                >
                  更新状态
                </v-btn>
              </div>
              <div class="text-subtitle-2 text-medium-emphasis mt-4 mb-1">结果压缩包</div>
              <div class="zip-upload-field mt-2">
                <input
                  ref="zipInputRef"
                  class="zip-upload-input"
                  type="file"
                  accept=".zip,application/zip"
                  @change="handleZipFileChange"
                />
              </div>
              <div class="text-caption text-medium-emphasis mt-2">
                {{ selectedZipFile?.name || '未选择压缩包' }}
              </div>
              <v-alert v-if="uploadError" type="error" variant="tonal" density="compact" class="mt-2">
                {{ uploadError }}
              </v-alert>
              <div class="d-flex flex-wrap gap-2 mt-3">
                <v-btn
                  size="small"
                  color="primary"
                  variant="flat"
                  :loading="uploadingZip"
                  :disabled="uploadingZip || !selectedZipFile"
                  @click="uploadResultZip"
                >
                  上传压缩包
                </v-btn>
                <v-btn
                  size="small"
                  variant="tonal"
                  color="primary"
                  :disabled="!order.hasResultZip"
                  @click="downloadResultZip"
                >
                  下载当前压缩包
                </v-btn>
              </div>
              <div class="text-caption text-medium-emphasis mt-2">
                {{ order.resultZipName || '暂未上传结果压缩包' }}
              </div>
            </v-col>
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">提交时间</div>
              <div class="text-body-1">{{ order.createdAt ? new Date(order.createdAt).toLocaleString() : '-' }}</div>
            </v-col>
            <v-col cols="12">
              <v-divider class="my-4" />
            </v-col>
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">商品</div>
              <div class="text-body-1">{{ itemsText || '-' }}</div>
            </v-col>
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">ROI面积</div>
              <div class="text-body-1">{{ order.roiArea || '-' }}</div>
              <v-btn
                class="mt-2"
                size="small"
                variant="tonal"
                color="primary"
                :disabled="!order.roiGeojson"
                @click="downloadRoi"
              >
                下载ROI文件
              </v-btn>
            </v-col>
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">时间范围</div>
              <div class="text-body-1">
                {{ order.dateRange?.start || '-' }} ~ {{ order.dateRange?.end || '-' }}
              </div>
            </v-col>
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">模型选择</div>
              <div class="text-body-1">{{ order.modelSelection?.type || '-' }} {{ order.modelSelection?.value || '' }}</div>
            </v-col>
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">收货信息</div>
              <div class="text-body-1">
                {{ order.shipping?.name || '-' }} / {{ order.shipping?.phone || '-' }} / {{ order.shipping?.address || '-' }}
              </div>
            </v-col>
            <v-col cols="12" md="6">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">发票信息</div>
              <div class="text-body-1">
                {{ order.invoice?.title || '-' }} / {{ order.invoice?.taxId || '-' }}
              </div>
            </v-col>
            <v-col cols="12">
              <div class="text-subtitle-2 text-medium-emphasis mb-1">附加需求</div>
              <div class="text-body-1">{{ order.additionalRequirement || '-' }}</div>
            </v-col>
          </v-row>
          <div v-else-if="!loading" class="text-medium-emphasis">未找到订单</div>
        </v-card-text>
      </v-card>
    </v-col>
  </v-row>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import axios from '@/utils/axios';

const route = useRoute();
const router = useRouter();
const loading = ref(false);
const order = ref<any>(null);
const updating = ref(false);
const uploadingZip = ref(false);
const selectedStatus = ref('');
const selectedZipFile = ref<File | null>(null);
const zipInputRef = ref<HTMLInputElement | null>(null);
const uploadError = ref('');
const ZIP_MAX_SIZE = 200 * 1024 * 1024;
const statusOptions = [
  { title: '已提交', value: 'submitted' },
  { title: '处理中', value: 'processing' },
  { title: '已完成', value: 'completed' },
  { title: '已取消', value: 'cancelled' }
];

const fetchDetail = async () => {
  try {
    loading.value = true;
    const res = await axios.get(`/admin/orders/${route.params.id}`);
    order.value = res.data?.data ?? null;
    selectedStatus.value = order.value?.status || 'submitted';
  } catch (error) {
    console.error('Failed to load order detail', error);
  } finally {
    loading.value = false;
  }
};

const itemsText = computed(() => {
  const items = order.value?.items || [];
  if (!Array.isArray(items)) return '';
  return items
    .map((item: any) => item?.name || item?.productName || item?.title || '')
    .filter(Boolean)
    .join(', ');
});

const updateStatus = async () => {
  if (!selectedStatus.value) return;
  try {
    updating.value = true;
    const res = await axios.put(`/admin/orders/${route.params.id}/result-zip`, { status: selectedStatus.value });
    order.value = res.data?.data ?? order.value;
    selectedStatus.value = order.value?.status || selectedStatus.value;
  } catch (error) {
    console.error('Failed to update order status', error);
  } finally {
    updating.value = false;
  }
};

const handleZipFileChange = (event: Event) => {
  uploadError.value = '';
  const target = event.target as HTMLInputElement | null;
  const file = target?.files?.[0] || null;
  if (!file) {
    selectedZipFile.value = null;
    return;
  }
  const lowerName = file.name.toLowerCase();
  if (!lowerName.endsWith('.zip')) {
    uploadError.value = '仅支持上传 .zip 压缩包。';
    selectedZipFile.value = null;
    if (target) target.value = '';
    return;
  }
  if (file.size > ZIP_MAX_SIZE) {
    uploadError.value = '压缩包过大，请控制在 200MB 以内。';
    selectedZipFile.value = null;
    if (target) target.value = '';
    return;
  }
  selectedZipFile.value = file;
};

const uploadResultZip = async () => {
  if (!selectedZipFile.value) return;
  try {
    uploadError.value = '';
    uploadingZip.value = true;
    const formData = new FormData();
    formData.append('file', selectedZipFile.value);
    const res = await axios.post(`/admin/orders/${route.params.id}/result-zip`, formData, { timeout: 300000 });
    order.value = res.data?.data ?? order.value;
    selectedZipFile.value = null;
    if (zipInputRef.value) {
      zipInputRef.value.value = '';
    }
  } catch (error) {
    console.error('Failed to upload result zip', error);
    const status = (error as any)?.response?.status;
    const message =
      (error as any)?.response?.data?.message ||
      (error as any)?.response?.data?.error ||
      (error as any)?.message ||
      '上传失败';
    if (status === 413) {
      uploadError.value = '压缩包过大，请控制在 200MB 以内。';
    } else if ((error as any)?.code === 'ERR_NETWORK') {
      uploadError.value = '网络连接中断，请检查后端服务是否在线并重试。';
    } else {
      uploadError.value = message;
    }
  } finally {
    uploadingZip.value = false;
  }
};

const downloadResultZip = async () => {
  try {
    const res = await axios.get(`/admin/orders/${route.params.id}/result-zip`, {
      responseType: 'blob'
    });
    const blob = new Blob([res.data], { type: 'application/zip' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = order.value?.resultZipName || `order-${order.value?.id || 'result'}.zip`;
    link.click();
    URL.revokeObjectURL(url);
  } catch (error) {
    console.error('Failed to download result zip', error);
  }
};

const downloadRoi = () => {
  const content = order.value?.roiGeojson;
  if (!content) return;
  const blob = new Blob([content], { type: 'application/geo+json' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = `roi-order-${order.value?.id || 'detail'}.geojson`;
  link.click();
  URL.revokeObjectURL(url);
};

onMounted(fetchDetail);
</script>

<style scoped>
.status-actions {
  display: grid;
  grid-template-columns: minmax(160px, 220px) max-content;
  gap: 12px;
  align-items: center;
}

.gap-2 {
  gap: 8px;
}

.zip-upload-field {
  border: 1px solid rgba(0, 0, 0, 0.23);
  border-radius: 10px;
  padding: 10px 12px;
}

.zip-upload-input {
  width: 100%;
}

.status-select :deep(.v-field) {
  border-radius: 10px;
}

.status-btn {
  border-radius: 10px;
  height: 40px;
  min-width: 72px;
  width: auto;
  justify-self: start;
  padding: 0 10px;
  text-transform: none;
}

@media (max-width: 600px) {
  .status-actions {
    grid-template-columns: 1fr;
  }
  .status-btn {
    width: 100%;
  }
}
</style>
