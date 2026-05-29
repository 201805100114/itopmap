<script setup lang="ts">
import { ref, onMounted, onUnmounted, computed } from 'vue';
import { useI18n } from 'vue-i18n';
import axios from '@/utils/axios';

const textTaxID = ref('');
const textCompanyaddress = ref('');
const textPhone = ref('');
const textBank = ref('');
const textBankaccount = ref('');
const orders = ref([] as Array<any>);
const saving = ref(false);
const expandedOrder = ref<number | null>(null);

const { t } = useI18n();

let pollTimer: ReturnType<typeof setInterval> | null = null;

const fetchBilling = async () => {
  try {
    const res = await axios.get('/billing');
    const data = res.data?.data ?? {};
    const invoice = data.invoice ?? {};
    textTaxID.value = invoice.taxId ?? '';
    textCompanyaddress.value = invoice.companyAddress ?? '';
    textPhone.value = invoice.phone ?? '';
    textBank.value = invoice.bankName ?? '';
    textBankaccount.value = invoice.bankAccount ?? '';
    orders.value = data.orders ?? [];
    startPollingIfNeeded();
  } catch (error) {
    console.error('Failed to load billing info', error);
  }
};

const hasActiveProcessing = computed(() => {
  return orders.value.some((o: any) => o.status === 'processing');
});

const startPollingIfNeeded = () => {
  if (hasActiveProcessing.value && !pollTimer) {
    pollTimer = setInterval(fetchBilling, 3000);
  } else if (!hasActiveProcessing.value && pollTimer) {
    clearInterval(pollTimer);
    pollTimer = null;
  }
};

const toggleOrderDetail = (orderId: number) => {
  expandedOrder.value = expandedOrder.value === orderId ? null : orderId;
};

const handleConfirm = async () => {
  try {
    saving.value = true;
    const res = await axios.put('/billing', {
      taxId: textTaxID.value,
      companyAddress: textCompanyaddress.value,
      phone: textPhone.value,
      bankName: textBank.value,
      bankAccount: textBankaccount.value
    });
    const invoice = res.data?.data?.invoice ?? {};
    textTaxID.value = invoice.taxId ?? textTaxID.value;
    textCompanyaddress.value = invoice.companyAddress ?? textCompanyaddress.value;
    textPhone.value = invoice.phone ?? textPhone.value;
    textBank.value = invoice.bankName ?? textBank.value;
    textBankaccount.value = invoice.bankAccount ?? textBankaccount.value;
  } catch (error) {
    console.error('Failed to update billing info', error);
  } finally {
    saving.value = false;
  }
};

const downloadResultZip = async (history: any) => {
  if (!history?.id || !history?.canDownloadResult) return;
  try {
    const res = await axios.get(`/orders/${history.id}/result-zip`, {
      responseType: 'blob'
    });
    const blob = new Blob([res.data], { type: 'application/zip' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = history.resultZipName || `order-${history.id}.zip`;
    link.click();
    URL.revokeObjectURL(url);
  } catch (error) {
    console.error('Failed to download result zip', error);
  }
};

const stageIcon = (step: any) => {
  if (step.status === 'error') return 'mdi-alert-circle';
  return 'mdi-check-circle';
};

const stageColor = (step: any) => {
  if (step.status === 'error') return 'error';
  return 'success';
};

const formatTime = (ts: string) => {
  if (!ts) return '';
  return new Date(ts).toLocaleTimeString();
};

onMounted(fetchBilling);
onUnmounted(() => {
  if (pollTimer) {
    clearInterval(pollTimer);
    pollTimer = null;
  }
});
</script>

<template>
  <v-row>
    <v-col cols="12">
      <v-card variant="flat">
        <v-card variant="outlined">
          <div class="px-5 py-6">
            <h5 class="text-subtitle-1">{{ $t('Invoice Information') }}</h5>
          </div>
          <v-divider></v-divider>
          <v-card-text>
            <v-row>
              <v-col cols="12">
                <v-text-field
                  type="text"
                  v-model="textTaxID"
                  :label="t('Tax ID')"
                  color="primary"
                  variant="outlined"
                  persistent-hint
                ></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field
                  type="email"
                  v-model="textCompanyaddress"
                  :label="t('Company Address')"
                  color="primary"
                  variant="outlined"
                  hide-details
                ></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field
                  type="text"
                  v-model="textPhone"
                  :label="t('Telephone Number')"
                  color="primary"
                  variant="outlined"
                  hide-details
                ></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field
                  type="text"
                  v-model="textBank"
                  :label="t('Bank Name')"
                  color="primary"
                  variant="outlined"
                  hide-details
                ></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field
                  type="text"
                  v-model="textBankaccount"
                  :label="t('Bank Account')"
                  color="primary"
                  variant="outlined"
                  hide-details
                ></v-text-field>
              </v-col>
            </v-row>
            <v-btn color="primary" class="mt-5" :loading="saving" :disabled="saving" @click="handleConfirm">
              {{ $t('Confirm') }}
            </v-btn>
          </v-card-text>
        </v-card>
      </v-card>
    </v-col>

    <v-col cols="12">
      <v-card variant="flat">
        <v-card variant="outlined">
          <div class="pa-5">
            <h5 class="text-subtitle-1 mt-1">{{ $t('Order History') }}</h5>
          </div>
          <v-divider></v-divider>

          <v-table class="text-no-wrap">
            <thead>
              <tr>
                <th class="text-left">{{ $t('Product Name') }}</th>
                <th class="text-left">{{ $t('Time of purchase') }}</th>
                <th class="text-left">{{ $t('Payment Type') }}</th>
                <th class="text-left">{{ $t('Price') }}</th>
                <th class="text-left">{{ $t('Order Status') }}</th>
                <th class="text-left">{{ $t('Actions') }}</th>
              </tr>
            </thead>
            <tbody>
              <template v-for="history in orders" :key="history.id || history.productName">
                <tr>
                  <td>{{ $t(history.productName) }}</td>
                  <td>{{ $t(history.purchasedAt) }}</td>
                  <td>{{ $t(history.paymentType) }}</td>
                  <td>{{ $t(history.price) }}</td>
                  <td>
                    <v-chip v-if="history.status === 'completed'" size="small" color="success" variant="tonal">{{ $t('Completed') }}</v-chip>
                    <v-chip v-else-if="history.status === 'processing'" size="small" color="warning" variant="tonal">{{ $t('Processing') }}</v-chip>
                    <v-chip v-else-if="history.status === 'cancelled'" size="small" color="error" variant="tonal">{{ $t('Cancelled') }}</v-chip>
                    <v-chip v-else size="small" variant="tonal">{{ $t('Submitted') }}</v-chip>
                  </td>
                  <td>
                    <div class="d-flex align-center gap-1">
                      <v-btn
                        v-if="history.canDownloadResult"
                        size="small"
                        variant="tonal"
                        color="primary"
                        @click="downloadResultZip(history)"
                      >
                        {{ $t('Download Result') }}
                      </v-btn>
                      <v-btn
                        size="small"
                        variant="text"
                        icon="mdi-chevron-down"
                        :class="{ 'rotate-180': expandedOrder === history.id }"
                        @click="toggleOrderDetail(history.id)"
                      />
                    </div>
                  </td>
                </tr>
                <tr v-if="expandedOrder === history.id">
                  <td :colspan="6" class="pa-4">
                    <div v-if="history.processingSteps && history.processingSteps.length > 0">
                      <div class="d-flex align-center mb-3">
                        <span class="text-subtitle-2 mr-3">{{ $t('Processing Progress') }}</span>
                        <v-progress-circular
                          v-if="history.status === 'processing'"
                          indeterminate
                          size="18"
                          width="2"
                          color="warning"
                          class="mr-2"
                        />
                        <v-chip size="x-small" :color="history.processingProgress === 100 ? 'success' : 'warning'">
                          {{ history.processingProgress }}%
                        </v-chip>
                      </div>
                      <v-timeline density="compact" side="end" truncate-line="start">
                        <v-timeline-item
                          v-for="(step, idx) in history.processingSteps"
                          :key="idx"
                          :dot-color="stageColor(step)"
                          :icon="stageIcon(step)"
                          size="x-small"
                        >
                          <div class="d-flex flex-column">
                            <span class="text-body-2 font-weight-medium">{{ step.stage || step.description }}</span>
                            <span class="text-caption text-medium-emphasis">{{ formatTime(step.timestamp) }}</span>
                          </div>
                        </v-timeline-item>
                      </v-timeline>
                    </div>
                    <div v-else-if="history.status === 'processing' || history.status === 'submitted'" class="text-center py-4">
                      <v-progress-circular v-if="history.status === 'processing'" indeterminate color="warning" class="mb-2" />
                      <p class="text-medium-emphasis text-body-2">
                        {{ history.status === 'processing' ? $t('Processing your order, please wait...') : $t('Order submitted, waiting for processing') }}
                      </p>
                    </div>
                    <div v-else class="text-center py-4">
                      <p class="text-medium-emphasis text-body-2">{{ $t('No processing details available') }}</p>
                    </div>
                  </td>
                </tr>
              </template>
            </tbody>
          </v-table>
        </v-card>
      </v-card>
    </v-col>
  </v-row>
</template>

<style scoped>
.rotate-180 {
  transform: rotate(180deg);
}
</style>
