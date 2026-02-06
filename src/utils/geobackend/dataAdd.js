// 以下接口为验证WFS的接口，在GeoServer上的命名并不规范，生产环境考虑在Geoserver优化命名方式。
import { WFS } from 'ol/format';
import { MultiPolygon } from 'ol/geom';
import { Polygon } from 'ol/geom';
import { getWorkspaceNamespaceUrl, getWorkspaceOwsUrl } from './geoserver';

export default class useWfs {
  constructor(feature) {
    this.feature = feature; //传入要增删改的图层数据
  }

  //添加图层到数据库和服务器 *添加要素至后端是添加到roi_merge01图层当中*
  async wfsAdd() {
    try {
      let WFSTSerializer = new WFS();
      let geometry = this.feature.getGeometry();
      if (geometry.getType() === 'Polygon') {
        let multiPolygon = new MultiPolygon([geometry.getCoordinates()]);
        this.feature.setGeometry(multiPolygon);
      }
      this.feature.setGeometryName('geom');

      let featObject = WFSTSerializer.writeTransaction([this.feature], null, null, {
        featureType: 'roi_merge01',
        featurePrefix: 'users',
        featureNS: getWorkspaceNamespaceUrl('users'),
        srsName: 'EPSG:3857'
      });

      let serializer = new XMLSerializer();
      let featString = serializer.serializeToString(featObject);
      let request = new XMLHttpRequest();

      const response = await this.wfsSend(request, featString);
      console.log('请求成功', response);
    } catch (error) {
      console.error(error);
    }
  }

  //删除数据
  wfsDelete() {
    let WFSTSerializer = new WFS();
    let featObject = WFSTSerializer.writeTransaction(null, null, [this.feature], {
      featureType: 'TestLoading:testgeoserverwfs', //图层名
      featurePrefix: 'TestLoading',
      featureNS: getWorkspaceNamespaceUrl('TestLoading'), //命名空间uri
      srsName: 'EPSG:4326'
    });
    //创建请求
    let serializer = new XMLSerializer();
    let featString = serializer.serializeToString(featObject);
    let request = new XMLHttpRequest();
    this.wfsSend(request, featString);
  }

  //修改数据
  wfsModify() {
    let WFSTSerializer = new WFS();
    let featObject = WFSTSerializer.writeTransaction(null, [this.feature], null, {
      featureType: 'TestLoading:testgeoserverwfs',
      featurePrefix: 'TestLoading:testgeoserverwfs',
      featureNS: getWorkspaceNamespaceUrl('TestLoading'),
      srsName: 'EPSG:4326'
    });
    //创建请求
    let serializer = new XMLSerializer();
    let featString = serializer.serializeToString(featObject);
    let request = new XMLHttpRequest();
    this.wfsSend(request, featString);
  }

  //发送数据请求
  wfsSend(request, featString) {
    return new Promise((resolve, reject) => {
      request.open('POST', getWorkspaceOwsUrl('users'));
      request.setRequestHeader('Content-Type', 'text/xml');
      request.send(featString);
      request.onreadystatechange = function () {
        if (request.readyState === 4) {
          if (request.status === 200) {
            resolve(request.responseText);
          } else {
            reject(new Error(`请求失败: ${request.statusText}`));
          }
        }
      };
    });
  }
}
