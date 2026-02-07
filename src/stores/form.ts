import { defineStore } from 'pinia';
// types
import type { UserSubmittedOrderRoiAreaState } from '@/types/ecommerce/index';

export const currentDrawingRoiArea = defineStore({
  id: 'form',
  state: (): UserSubmittedOrderRoiAreaState => ({
    userSubmittedOrderRoiArea: null,// 用户在itopmap入口(ItopMapOrderEntry.vue)地图绘制的ROI的面积
  }),
  getters: {
    getUserSubmittedOrderRoiArea: (state: UserSubmittedOrderRoiAreaState) => state.userSubmittedOrderRoiArea,
  },
  actions: {
    updateUserSubmittedOrderRoiArea(updatedRoiArea: string | null) {
      this.userSubmittedOrderRoiArea = updatedRoiArea;
    }
  },
});
