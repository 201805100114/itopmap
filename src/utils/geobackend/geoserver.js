const DEFAULT_GEOSERVER_BASE_URL = 'http://localhost/geoserver';

const normalizeBaseUrl = (url) => String(url || DEFAULT_GEOSERVER_BASE_URL).replace(/\/+$/, '');

let geoserverBaseUrl = normalizeBaseUrl(import.meta.env.VITE_GEOSERVER_BASE_URL);

export const setGeoserverBaseUrl = (url) => {
  if (!url) return;
  geoserverBaseUrl = normalizeBaseUrl(url);
};

export const getGeoserverBaseUrl = () => geoserverBaseUrl;

export const buildGeoserverUrl = (path = '') => {
  const safePath = String(path || '').replace(/^\/+/, '');
  return safePath ? `${geoserverBaseUrl}/${safePath}` : geoserverBaseUrl;
};

export const getWorkspaceNamespaceUrl = (workspace) => buildGeoserverUrl(workspace);

export const getWorkspaceOwsUrl = (workspace) => `${buildGeoserverUrl(`${workspace}/ows`)}?`;

export const getWmtsUrl = () => buildGeoserverUrl('gwc/service/wmts');
