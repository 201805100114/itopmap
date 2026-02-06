import { WFS, GeoJSON } from 'ol/format';
import Feature from 'ol/Feature';
import Polygon from 'ol/geom/Polygon';
import { fromLonLat } from 'ol/proj';
import { getWorkspaceNamespaceUrl, getWorkspaceOwsUrl } from './geoserver';

export default class searchWfs {
  constructor(filter) {
    this.filter = filter; //传入要增删改的图层数据
  }

  // ...

  createMockFeatures() {
    const polygons = [
      {
        title: '\u672c\u5730\u793a\u4f8b\u4e00',
        desc_: '\u540e\u7aef\u672a\u5c31\u7eea\u65f6\u7684\u6a21\u62dfROI',
        router: '/examples/landcover1',
        coords: [
          [104.03, 30.63],
          [104.05, 30.63],
          [104.05, 30.65],
          [104.03, 30.65],
          [104.03, 30.63],
        ],
      },
      {
        title: '\u672c\u5730\u793a\u4f8b\u4e8c',
        desc_: '\u4ec5\u7528\u4e8e\u524d\u7aef\u5c55\u793a\u4e0e\u4ea4\u4e92\u6d4b\u8bd5',
        router: '/examples/landcover2',
        coords: [
          [104.02, 30.60],
          [104.04, 30.60],
          [104.04, 30.62],
          [104.02, 30.62],
          [104.02, 30.60],
        ],
      },
      {
        title: '\u672c\u5730\u793a\u4f8b\u4e09',
        desc_: '\u53ef\u66ff\u6362\u4e3a\u771f\u5b9eWFS\u6570\u636e',
        router: '/examples/landcover3',
        coords: [
          [104.06, 30.64],
          [104.08, 30.64],
          [104.08, 30.66],
          [104.06, 30.66],
          [104.06, 30.64],
        ],
      },
    ];

    return polygons.map((item) => {
      const projected = item.coords.map((lngLat) => fromLonLat(lngLat));
      const feature = new Feature({
        geometry: new Polygon([projected]),
      });
      feature.setProperties({
        feat_type: 'roi',
        title: item.title,
        desc_: item.desc_,
        router: item.router,
      });
      return feature;
    });
  }


  async requestData(callback) {
    try {
      let featureRequest = new WFS().writeGetFeature({
        srsName: 'EPSG:3857',
        featureNS: getWorkspaceNamespaceUrl('users'),
        featurePrefix: 'users',
        featureTypes: [
          'users:roi01',
          'users:roi02',
          'users:roi03',
          'users:roi04',
          'users:roi05',
          'users:roi06',
          'users:roi08',
          'users:roi09',
          'users:roi10',
          'users:roi_merge01'
        ],
        outputFormat: 'application/json'
      });

      const response = await fetch(getWorkspaceOwsUrl('users'), {
        method: 'POST',
        body: new XMLSerializer().serializeToString(featureRequest)
      });

      if (!response.ok) {
        throw new Error(`请求失败: ${response.statusText}`);
      }

      const data = await response.json();
      // 添加以下代码将GeoJSON转换为OpenLayers Feature
      const format = new GeoJSON();
      const features = format.readFeatures(data, {
        featureProjection: 'EPSG:3857'
      });
      // 调用回调函数处理features
      if (typeof callback === 'function') {
        callback(features);
      }
      return features; // 返回features以便其他地方使用
    } catch (error) {
      console.warn('WFS???????????ROI???', error);
      const mockFeatures = this.createMockFeatures();
      if (typeof callback === 'function') {
        callback(mockFeatures);
      }
      return mockFeatures;
    }
  }
}
