<script lang="ts" setup>
import {
    ref,
    computed
} from 'vue';
import 'v-calendar/dist/style.css';
// common components
import UiParentCard from '@/components/shared/UiParentCard.vue';
import { useI18n } from 'vue-i18n';
// icons
import { LockIcon,LinkIcon } from 'vue-tabler-icons';
import { currentDrawingRoiArea } from '@/stores/form';

// 导入地图组件
import RoiDrawer from '@/components/shared/RoiDrawer.vue';

const { t } = useI18n();

// theme breadcrumb
const page = ref({
    title: 'Multi Column Forms'
});
const breadcrumbs = ref([{
        text: 'Dashboard',
        disabled: false,
        href: '#'
    },
    {
        text: 'Multi Column Forms',
        disabled: true,
        href: '#'
    }
]);

const checkbox1 = ref(true);
const checkbox2 = ref(false);
const checkbox3 = ref(false);
const checkbox4 = ref(true);
const checkbox5 = ref(false);
const checkbox6 = ref(true);
const checkbox7 = ref(false);

const selectedTargets = ref(null);

const extractTargetItems = ref(["绿地", "水体", "道路", "建筑", "农业地块", "变化检测（建筑）", "生态价值GEP", "影像分类", "自定义/其他"]);

const extractModelItems = ref(["最优精度", "UNet", "DeepLab V3+", "DLinkNet", "PSPNet", "HRNet", "Swin-Transformer", "自定义/其他"]);

const extractImageItems = ref(["默认高分影像", "国产高分影像", "自定义/其他"]);

const attentionMechanisms = ref(["Self-Attention","Dot-Product Attention","Scaled Dot-Product Attention","Additive Attention","Luong Attention"]);

const cnnBasedModels = ref(["LeNet-5","AlexNet","VGG","Inception (GoogLeNet)","ResNet","DenseNet","MobileNet","EfficientNet"]);

const remoteSensingSources = ["Landsat", "Sentinel","MODIS","ASTER","WorldView", "QuickBird","GeoEye","SPOT","Pleiades","Hyperspectral Imaging"];
// 读取roi面积信息
const formStore = currentDrawingRoiArea();
const userSubmittedOrderRoiArea = computed(() => formStore.getUserSubmittedOrderRoiArea);
const roiAreaValue = ref(userSubmittedOrderRoiArea.value)

</script>

<template>
<!-- ----------------------------------------------------- -->
<!-- Multi Column Forms -->
<!-- ----------------------------------------------------- -->
<v-row>
    <!-- 2 Columns Form Layout -->
    <v-col cols="12">
        <UiParentCard :title="t('1 Select Data')">
            <v-row>
                <v-col cols="12" lg="12">
                    <RoiDrawer />
                </v-col>
                <!-- column 1-1 -->
                <v-col cols="12" lg="6">
                    <v-label class="mb-2 font-weight-medium">{{ $t('Upload Extraction Area') }}</v-label>
                    <v-file-input :label="t('Upload ROI file (supports kml, geojson, shp format, packaged as zip format)')" variant="outlined" density="default"></v-file-input>
                </v-col>
                <!-- column 1-2 -->
                <v-col cols="12" lg="6">
                    <v-label class="mb-2 font-weight-medium">{{ $t('Extraction Area (Square Kilometers)') }}</v-label>
                    <v-text-field :hint="t('Computed from ROI range')" :model-value='roiAreaValue' persistent-hint variant="outlined" placeholder="Enter email" color="primary">
                        <template v-slot:append-inner>
                            <LockIcon stroke-width="1.5" size="22" />
                        </template>
                    </v-text-field>
                </v-col>
                <!-- column 2-1 -->
                <v-col cols="12" lg="6">
                    <v-label class="mb-2 font-weight-medium">{{ $t('Select Remote Sensing Imagery Source') }}</v-label>
                    <v-autocomplete variant="outlined" color="primary" label="Outlined" multiple hide-details closable-chips :items = "remoteSensingSources">
                        <template v-slot:chip>
                            <v-chip label color="secondary" size="large" class="mb-1 text-subtitle-1 font-weight-regular"></v-chip>
                        </template>
                    </v-autocomplete>
                </v-col>
                <!-- column 2-2 -->
                <v-col cols="12" lg="6">
                    <v-label class="mb-2 font-weight-medium">{{ $t('Specify Remote Sensing Imagery Source') }}</v-label>
                    <v-text-field persistent-hint variant="outlined" :placeholder="t('Specify common image sources if the system does not have the required one')" color="primary">
                        <template v-slot:append-inner>
                            <LockIcon stroke-width="1.5" size="22" />
                        </template>
                    </v-text-field>
                </v-col>
                <!-- column 3-1 -->
                <v-col cols="12" lg="6">
                    <v-label class="mb-2 font-weight-medium">{{ $t('Select Date Range: Start → End') }}</v-label>
                    <v-date-picker is-expanded is-range />
                </v-col>
                <!-- column 5 -->
                <v-col cols="12" lg="6">
                    <v-label class="mb-2 font-weight-medium">Language</v-label>
                    <div class="d-flex gap-3">
                        <v-checkbox density="compact" v-model="checkbox1" hide-details color="primary" label="English" class="flex-grow-0"></v-checkbox>
                        <v-checkbox density="compact" v-model="checkbox2" hide-details color="primary" label="French" class="flex-grow-0"></v-checkbox>
                        <v-checkbox density="compact" v-model="checkbox3" hide-details color="primary" label="Dutch" class="flex-grow-0"></v-checkbox>
                    </div>
                </v-col>
            </v-row>
        </UiParentCard>
    </v-col>

    <!-- 2 Columns Horizontal Form Layout -->
    <v-col cols="12">
        <UiParentCard :title="t('2 Extraction Requirements')">
            <v-row>
                <!-- column 2-1 -->
                <v-col cols="12" lg="6">
                    <v-label class="mb-2 font-weight-medium">{{ $t('Select Product') }}</v-label>
                    <v-autocomplete variant="outlined" color="primary" label="Outlined" multiple hide-details closable-chips>
                        <template v-slot:chip>
                            <v-chip label color="secondary" size="large" class="mb-1 text-subtitle-1 font-weight-regular"></v-chip>
                        </template>
                    </v-autocomplete>
                </v-col>
                <!-- column 2-2 -->
                <v-col cols="12" lg="6">
                    <v-label class="mb-2 font-weight-medium">{{ $t('Specify Extraction Target') }}</v-label>
                    <v-autocomplete persistent-hint variant="outlined" :placeholder="t('Specify common image sources if the system does not have the required one')" color="primary" multiple :items="extractTargetItems">
                        <template v-slot:append-inner>
                            <LockIcon stroke-width="1.5" size="22" />
                        </template>
                    </v-autocomplete>
                </v-col>
            </v-row>
        </UiParentCard>
    </v-col>

    <!-- 3 Columns Form Layout -->
    <v-col cols="12">
        <UiParentCard :title="t('3 Select Model')">
            <v-row>
                <!-- column 2-1 -->
                <v-col cols="12" lg="6">
                    <v-label class="mb-2 font-weight-medium">{{ $t('Select Attention Mechanism-based Model') }}</v-label>
                    <v-autocomplete variant="outlined" color="primary" label="Outlined" multiple hide-details closable-chips :items = "attentionMechanisms">
                        <template v-slot:chip>
                            <v-chip label color="secondary" size="large" class="mb-1 text-subtitle-1 font-weight-regular"></v-chip>
                        </template>
                    </v-autocomplete>
                </v-col>
                <!-- column 2-2 -->
                <v-col cols="12" lg="6">
                    <v-label class="mb-2 font-weight-medium">{{ $t('Select CNN-based Model') }}</v-label>
                    <v-autocomplete variant="outlined" color="primary" label="Outlined" multiple hide-details closable-chips :items="cnnBasedModels">
                        <template v-slot:chip>
                            <v-chip label color="secondary" size="large" class="mb-1 text-subtitle-1 font-weight-regular"></v-chip>
                        </template>
                    </v-autocomplete>
                </v-col>
                <v-divider></v-divider>
                <v-col cols="12" lg="6">
                    <v-label class="mb-2 font-weight-medium">{{ $t('Specify Extraction Model') }}</v-label>
                    <v-autocomplete persistent-hint variant="outlined" :placeholder="t('If the system does not have the required extraction model, specify a common extraction model')" color="primary" :items="extractModelItems">
                        <template v-slot:append-inner>
                            <LockIcon stroke-width="1.5" size="22" />
                        </template>
                    </v-autocomplete>
                </v-col>
            </v-row>
        </UiParentCard>
    </v-col>
    <!-- 3 Columns Form Layout -->
    <v-col cols="12">
        <UiParentCard :title="t('4 Additional Information')">
            <!-- Row 1 -->
            <v-row class="pb-6">
                <!-- column 1 -->
                <v-col cols="12" lg="12">
                    <v-textarea filled auto-grow :label="t('Please provide detailed description of your other requirements')" variant="outlined" rows="5" color="primary"></v-textarea>
                </v-col>
            </v-row>
        </UiParentCard>
    </v-col>
</v-row>
</template>
