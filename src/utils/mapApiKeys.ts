import axios from '@/utils/axios';

const DEFAULT_MAPTILER_KEY = 'Cu3bL37pjXVABGgRSQIg';
const DEFAULT_BING_KEY = 'Ap6C9v07RcZwF0c2xvFpgd6XPXzy6Azh_xLIGzzC-u7thP3C7vuRKB0-rNNXN_4M';

let _maptilerKey = DEFAULT_MAPTILER_KEY;
let _bingKey = DEFAULT_BING_KEY;
let _fetched = false;

export function getMaptilerKey(): string {
  return _maptilerKey;
}

export function getBingKey(): string {
  return _bingKey;
}

export async function fetchApiKeys(): Promise<void> {
  if (_fetched) return;
  try {
    const res = await axios.get('/api-key-config');
    const data = res?.data?.data ?? res?.data ?? {};
    _maptilerKey = data?.maptilerKey || DEFAULT_MAPTILER_KEY;
    _bingKey = data?.bingKey || DEFAULT_BING_KEY;
  } catch {
    // keep defaults
  } finally {
    _fetched = true;
  }
}

export function clearApiKeyCache(): void {
  _maptilerKey = DEFAULT_MAPTILER_KEY;
  _bingKey = DEFAULT_BING_KEY;
  _fetched = false;
}
