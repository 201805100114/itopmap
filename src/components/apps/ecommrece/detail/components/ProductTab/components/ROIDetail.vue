<script lang="ts" setup>
import { ref, computed, watch, onUnmounted, onMounted } from 'vue';
import 'v-calendar/dist/style.css';
import UiParentCard from '@/components/shared/UiParentCard.vue';
import { useI18n } from 'vue-i18n';
// icons
import { LockIcon } from 'vue-tabler-icons';
import { currentDrawingRoiArea } from '@/stores/form';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import { useEcommerceRoiStore } from '@/stores/apps/eCommerce/roi';
import type { dataRange } from '@/types/ecommerce/index';

// 读取roi面积信息
const store = useEcomStore();
const { t } = useI18n();
const formStore = currentDrawingRoiArea();
const roiStore = useEcommerceRoiStore();
const userSubmittedOrderRoiArea = computed(() => formStore.getUserSubmittedOrderRoiArea);
const dateRange = ref<dataRange | null>(null); // 用于存储日期范围
const roiFile = ref<File[]>([]);

onUnmounted(() => {
    stopWatch();
});

const validateForm = () => {
    const isRoiValid = userSubmittedOrderRoiArea.value != null;
    const isDateRangeValid = dateRange.value !== null && dateRange.value.start != null && dateRange.value.end != null;
    const formValid = isRoiValid && isDateRangeValid;
    store.RoiFormValidation(formValid);
};

// 保存 watcher 的停止函数
const stopWatch = watch(
    [userSubmittedOrderRoiArea, dateRange],
    validateForm,
    { immediate: true }
);

// 观察 ROI 面积和日期范围的变化
watch([userSubmittedOrderRoiArea, dateRange], validateForm, { immediate: true });
validateForm();

const setDefaultRoiFile = () => {
    if (!roiStore.roiGeojson) {
        roiFile.value = [];
        return;
    }
    try {
        const file = new File([roiStore.roiGeojson], 'roi.geojson', { type: 'application/geo+json' });
        roiFile.value = [file];
    } catch (error) {
        roiFile.value = [];
    }
};

onMounted(() => {
    setDefaultRoiFile();
});

watch(
    () => roiStore.roiGeojson,
    () => setDefaultRoiFile()
);

watch(roiFile, (files) => {
    if (files && files.length > 1) {
        roiFile.value = files.slice(0, 1);
    }
    if (!files || files.length === 0) {
        roiStore.setRoiGeojson('');
        return;
    }
    const file = files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
        const text = typeof reader.result === 'string' ? reader.result : '';
        roiStore.setRoiGeojson(text);
    };
    reader.onerror = () => {
        roiStore.setRoiGeojson('');
    };
    reader.readAsText(file);
});

watch(dateRange, (val) => {
    store.setSelectedDateRange(val);
});

const downloadRoi = () => {
    if (!roiStore.roiGeojson) return;
    const blob = new Blob([roiStore.roiGeojson], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'roi.json';
    link.click();
    URL.revokeObjectURL(url);
};
</script>

<template>
    <v-row>
        <v-col cols="12">
            <UiParentCard :title="t('Select Data')">
                <v-row>
                    <!-- 上传ROI文件 -->
                    <v-col cols="12" lg="6">
                        <v-label class="mb-2 font-weight-medium">{{ $t('Upload Area') }}</v-label>
                        <v-file-input
                          v-model="roiFile"
                          :label="t('Upload File')"
                          variant="outlined"
                          density="default"
                          accept=".geojson,application/geo+json,application/json"
                          multiple
                        >
                        </v-file-input>
                        <div class="mt-2">
                          <v-btn size="small" variant="tonal" color="primary" :disabled="!roiStore.roiGeojson" @click="downloadRoi">
                            {{ $t('Download ROI') }}
                          </v-btn>
                        </div>
                    </v-col>
                    <!-- 展示提取面积 -->
                    <v-col cols="12" lg="6">
                        <v-label class="mb-2 font-weight-medium">{{ $t('Extraction Area') }}</v-label>
                        <v-text-field :hint="t('Computed from ROI')" :model-value='userSubmittedOrderRoiArea'
                            persistent-hint variant="outlined" color="primary" readonly>
                            <template v-slot:append-inner>
                                <LockIcon stroke-width="1.5" size="22" />
                            </template>
                        </v-text-field>
                    </v-col>
                    <!-- 选择日期范围 -->
                    <v-col cols="12" lg="6" align-self="center">
                        <v-label class="mb-2 font-weight-medium">{{ $t('Select Date Range') }}</v-label>
                        <v-date-picker v-model="dateRange" is-expanded is-range />
                    </v-col>
                </v-row>
            </UiParentCard>
        </v-col>
    </v-row>
</template>

<style lang="scss">
.half-screen-height {
    height: 75vh;
    overflow: hidden;
}
</style>
