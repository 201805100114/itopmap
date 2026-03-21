const DEFAULT_GEOSERVER_BASE_URL = 'http://159.75.168.204/geoserver';

const normalizeBaseUrl = (url) => String(url || DEFAULT_GEOSERVER_BASE_URL).replace(/\/+$/, '');
const normalizeAdminUrl = (url) => String(url || '').trim().replace(/\/+$/, '');

let geoserverBaseUrl = normalizeBaseUrl(import.meta.env.VITE_GEOSERVER_BASE_URL);
let geoserverAdminUrl = '';

export const setGeoserverBaseUrl = (url) => {
  if (!url) return;
  geoserverBaseUrl = normalizeBaseUrl(url);
  if (!geoserverAdminUrl) {
    geoserverAdminUrl = `${geoserverBaseUrl}/web`;
  }
};

export const setGeoserverAdminUrl = (url) => {
  geoserverAdminUrl = normalizeAdminUrl(url);
};

geoserverBaseUrl = 'http://159.75.168.204/geoserver'
if (!geoserverAdminUrl) {
  geoserverAdminUrl = `${geoserverBaseUrl}/web`;
}

export const getGeoserverBaseUrl = () => geoserverBaseUrl;
export const getGeoserverAdminUrl = () => geoserverAdminUrl || `${geoserverBaseUrl}/web`;

export const buildGeoserverUrl = (path = '') => {
  const safePath = String(path || '').replace(/^\/+/, '');
  return safePath ? `${geoserverBaseUrl}/${safePath}` : geoserverBaseUrl;
};

export const getWorkspaceNamespaceUrl = (workspace) => buildGeoserverUrl(workspace);

export const getWorkspaceOwsUrl = (workspace) => `${buildGeoserverUrl(`${workspace}/ows`)}?`;

export const getWmtsUrl = () => buildGeoserverUrl('gwc/service/wmts');
