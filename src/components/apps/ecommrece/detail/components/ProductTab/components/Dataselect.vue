<script lang="ts" setup>
import { ref, watch, computed } from 'vue';
import 'v-calendar/dist/style.css';
import UiParentCard from '@/components/shared/UiParentCard.vue';
import { useI18n } from 'vue-i18n';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';

import {
    extractModelItems,
    attentionMechanisms,
    cnnBasedModels
} from '@/_mockApis/ecommerce/model-select';

const props = defineProps<{
    productType?: string;
}>();

const Store = useEcomStore();
const { t } = useI18n();

const extract = ref(extractModelItems);
const attention = ref(attentionMechanisms);
const cnnBased = ref(cnnBasedModels);

const selectedExtractModelItems = ref(null);
const selectedAttentionMechanisms = ref(null);
const selectedCnnBasedModels = ref(null);
const additionalRequirement = ref('');

const isProfessional = computed(() => props.productType === 'professional');

watch(isProfessional, (val) => {
    if (!val) {
        Store.ModelFormValidation(true);
    }
}, { immediate: true });

const validateForm = () => {
    if (!isProfessional.value) {
        Store.ModelFormValidation(true);
        return;
    }
    const selections = [
        selectedAttentionMechanisms.value,
        selectedCnnBasedModels.value,
        selectedExtractModelItems.value
    ];
    const numberOfSelections = selections.filter(value => value != null).length;
    const formValid = numberOfSelections === 1;
    Store.ModelFormValidation(formValid);
};

const syncSelection = () => {
    if (selectedAttentionMechanisms.value) {
        Store.setSelectedModel('attention', selectedAttentionMechanisms.value);
        return;
    }
    if (selectedCnnBasedModels.value) {
        Store.setSelectedModel('cnn', selectedCnnBasedModels.value);
        return;
    }
    if (selectedExtractModelItems.value) {
        Store.setSelectedModel('extract', selectedExtractModelItems.value);
        return;
    }
    Store.clearSelectedModel();
};

watch([selectedAttentionMechanisms, selectedCnnBasedModels, selectedExtractModelItems], () => {
    validateForm();
    syncSelection();
});

watch(additionalRequirement, (val) => {
    Store.setAdditionalRequirement(val || '');
});

validateForm();
</script>


<template>
    <v-row>
        <v-col cols="12" v-if="isProfessional">
            <UiParentCard :title="t('Select Model')">
                <v-row>
                    <v-col cols="12" lg="6">
                        <v-label class="mb-2 font-weight-medium">{{ t('Based Model') }}</v-label>
                        <v-autocomplete v-model="selectedAttentionMechanisms"
                            :disabled="selectedCnnBasedModels !== null || selectedExtractModelItems !== null"
                            variant="outlined" color="primary" label="Outlined" hide-details :items="attention"
                            :clearable="true" @click:clear="selectedAttentionMechanisms = null"></v-autocomplete>
                    </v-col>
                    <v-col cols="12" lg="6">
                        <v-label class="mb-2 font-weight-medium">{{ t('CNN-based Model') }}</v-label>
                        <v-autocomplete v-model="selectedCnnBasedModels"
                            :disabled="selectedAttentionMechanisms !== null || selectedExtractModelItems !== null"
                            variant="outlined" color="primary" label="Outlined" hide-details :items="cnnBased"
                            :clearable="true" @click:clear="selectedCnnBasedModels = null"></v-autocomplete>
                    </v-col>
                    <v-divider></v-divider>
                    <v-col cols="12" lg="6">
                        <v-label class="mb-2 font-weight-medium">{{ $t('Specify Extraction Model') }}</v-label>
                        <v-autocomplete v-model="selectedExtractModelItems"
                            :disabled="selectedAttentionMechanisms !== null || selectedCnnBasedModels !== null"
                            variant="outlined" color="primary" label="Outlined" hide-details :items="extract"
                            :clearable="true" @click:clear="selectedExtractModelItems = null"></v-autocomplete>
                    </v-col>
                </v-row>
            </UiParentCard>
        </v-col>
        <v-col cols="12">
            <UiParentCard :title="t('Additional Information')">
                <v-row class="pb-6">
                    <v-col cols="12" lg="12">
                        <v-textarea
                          v-model="additionalRequirement"
                          filled
                          auto-grow
                          :label="t('Other Requirement')"
                          variant="outlined"
                          rows="5"
                          color="primary"
                        ></v-textarea>
                    </v-col>
                </v-row>
            </UiParentCard>
        </v-col>
    </v-row>
</template>
