import { defineStore } from 'pinia';

import type { Feature } from 'ol';
import GeoJSON from 'ol/format/GeoJSON';

// types
import type { UserSubmittedOrderRoiAreaState } from '@/types/ecommerce/index';

export const useEcommerceRoiStore = defineStore({
  id: 'roi',
  state: () => ({
    feature: null as Feature | null,
    roiGeojson: '',
    userSubmittedOrderRoiArea: '',
  }),
  getters: {
    getUserSubmittedOrderRoiArea: (state: UserSubmittedOrderRoiAreaState) => state.userSubmittedOrderRoiArea,
  },
  actions: {
    setFeature(feature: Feature) {
      this.feature = feature;
      try {
        const formatter = new GeoJSON();
        this.roiGeojson = formatter.writeFeature(feature, {
          featureProjection: 'EPSG:3857',
          dataProjection: 'EPSG:4326'
        });
      } catch (error) {
        this.roiGeojson = '';
      }
    },
    setRoiGeojson(geojson: string) {
      this.roiGeojson = geojson || '';
    },
    clearFeature() {
      this.feature = null;
      this.roiGeojson = '';
    },
    updateUserSubmittedOrderRoiArea(updatedRoiArea: string) {
      this.userSubmittedOrderRoiArea = updatedRoiArea;
    }
  },
});
