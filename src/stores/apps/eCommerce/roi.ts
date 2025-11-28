import { defineStore } from 'pinia';

import type { Feature } from 'ol';

// types
import type { UserSubmittedOrderRoiAreaState } from '@/types/ecommerce/index';

export const useEcommerceRoiStore = defineStore({
  id: 'roi',
  state: () => ({
    feature: null as Feature | null,
    userSubmittedOrderRoiArea: '',
  }),
  getters: {
    getUserSubmittedOrderRoiArea: (state: UserSubmittedOrderRoiAreaState) => state.userSubmittedOrderRoiArea,
  },
  actions: {
    setFeature(feature: Feature) {
      this.feature = feature;
    },
    updateUserSubmittedOrderRoiArea(updatedRoiArea: string) {
      this.userSubmittedOrderRoiArea = updatedRoiArea;
    }
  },
});
