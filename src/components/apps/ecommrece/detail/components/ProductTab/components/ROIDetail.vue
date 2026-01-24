<script lang="ts" setup>
import { ref, computed, watch, onUnmounted } from 'vue';
import 'v-calendar/dist/style.css';
import UiParentCard from '@/components/shared/UiParentCard.vue';
import { useI18n } from 'vue-i18n';
// 导入地图组件
import RoiDrawer from '@/bcomponents/map/RoiDrawer.vue';
// icons
import { LockIcon } from 'vue-tabler-icons';
import { currentDrawingRoiArea } from '@/stores/form';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import type { dataRange } from '@/types/ecommerce/index';

// 读取roi面积信息
const store = useEcomStore();
const { t } = useI18n();
const formStore = currentDrawingRoiArea();
const userSubmittedOrderRoiArea = computed(() => formStore.getUserSubmittedOrderRoiArea);
const show = ref(true);
const dateRange = ref<dataRange | null>(null); // 用于存储日期范围
const id = store.CurrentProductID
console.log(id)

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

console.log(dateRange)
// 观察 ROI 面积和日期范围的变化
watch([userSubmittedOrderRoiArea, dateRange,], validateForm, { immediate: true });
validateForm();
</script>

<template>
    <v-row>
        <v-col cols="12">
            <UiParentCard :title="t('Select Data')">
                <v-row>
                    <!-- 上传ROI文件 -->
                    <v-col cols="12" lg="6">
                        <v-label class="mb-2 font-weight-medium">{{ $t('Upload Area') }}</v-label>
                        <v-file-input :label="t('Upload File')" variant="outlined" density="default">
                        </v-file-input>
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
                    <!-- TODO: 需要考虑存储日期的方式 -->
                    <!-- 选择日期范围 -->
                    <v-col cols="12" lg="6" align-self="center">
                        <v-label class="mb-2 font-weight-medium">{{ $t('Select Date Range') }}</v-label>
                        <v-date-picker v-model="dateRange" is-expanded is-range />
                    </v-col>
                    <v-col cols="12" lg="12">
                        <v-label class="mb-2 font-weight-medium">{{ $t('Target area Delineation') }}</v-label>
                        <RoiDrawer />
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