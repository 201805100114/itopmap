import { ref } from 'vue'
import {
    getArea,
} from 'ol/sphere';
import {
    Polygon
} from 'ol/geom';

// composables/useFormatArea.ts
export function useFormatArea() {
    function formatArea(polygon: Polygon) { // 这里替换为具体的类型
        const area = getArea(polygon);
        let output: string;
        if (area > 10000) {
            output = Math.round((area / 1000000) * 100) / 100 + ' km²';
        } else if (area === 0) {
            output = '';
        } else {
            output = Math.round(area * 100) / 100 + ' m²';
        }
        return output;
    }

    return { formatArea };
}
