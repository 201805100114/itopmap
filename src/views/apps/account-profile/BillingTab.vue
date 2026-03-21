<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { useI18n } from 'vue-i18n';
import axios from '@/utils/axios';

const textTaxID = ref('');
const textCompanyaddress = ref('');
const textPhone = ref('');
const textBank = ref('');
const textBankaccount = ref('');
const orders = ref([] as Array<any>);
const saving = ref(false);

const { t } = useI18n();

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
  } catch (error) {
    console.error('Failed to load billing info', error);
  }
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

onMounted(fetchBilling);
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
              <tr v-for="history in orders" :key="history.id || history.productName">
                <td>{{ $t(history.productName) }}</td>
                <td>{{ $t(history.purchasedAt) }}</td>
                <td>{{ $t(history.paymentType) }}</td>
                <td>{{ $t(history.price) }}</td>
                <td>{{ $t(history.status) }}</td>
                <td>
                  <v-btn
                    v-if="history.canDownloadResult"
                    size="small"
                    variant="tonal"
                    color="primary"
                    @click="downloadResultZip(history)"
                  >
                    {{ $t('Download Result Zip') }}
                  </v-btn>
                  <span v-else class="text-medium-emphasis">-</span>
                </td>
              </tr>
            </tbody>
          </v-table>
        </v-card>
      </v-card>
    </v-col>
  </v-row>
</template>
