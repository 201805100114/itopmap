import axios from '@/utils/axios';

export async function getMapSources(): Promise<{ status: string; data: Record<string, any> }> {
  const res = await axios.get('/map-sources');
  return res.data;
}

export async function createMapSource(payload: {
  sourceKey: string;
  leftLayerSourceName: string;
  rightLayerSourceName: string;
  displayExtent: number[];
}): Promise<{ status: string; data: Record<string, any> }> {
  const res = await axios.post('/map-sources', payload);
  return res.data;
}
