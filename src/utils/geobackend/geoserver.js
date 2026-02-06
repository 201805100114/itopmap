const DEFAULT_GEOSERVER_BASE_URL = 'http://localhost/geoserver';

const normalizeBaseUrl = (url) => String(url || DEFAULT_GEOSERVER_BASE_URL).replace(/\/+$/, '');

export const GEOSERVER_BASE_URL = normalizeBaseUrl(import.meta.env.VITE_GEOSERVER_BASE_URL);

export const buildGeoserverUrl = (path = '') => {
  const safePath = String(path || '').replace(/^\/+/, '');
  return safePath ? `${GEOSERVER_BASE_URL}/${safePath}` : GEOSERVER_BASE_URL;
};

export const getWorkspaceNamespaceUrl = (workspace) => buildGeoserverUrl(workspace);

export const getWorkspaceOwsUrl = (workspace) => `${buildGeoserverUrl(`${workspace}/ows`)}?`;

export const getWmtsUrl = () => buildGeoserverUrl('gwc/service/wmts');
