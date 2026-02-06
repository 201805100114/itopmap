import { WFS, GeoJSON } from 'ol/format';
import { getWorkspaceNamespaceUrl, getWorkspaceOwsUrl } from './geoserver';

export default class searchWfs {
  constructor(filter) {
    this.filter = filter; //传入要增删改的图层数据
  }

  // ... 其他代码保持不变 ...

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
      console.error(error);
      throw error;
    }
  }
}
