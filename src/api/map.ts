import axios from '@/utils/axios';

export async function getMapSources(): Promise<{ status: string; data: Record<string, any> }> {
  const res = await axios.get('/map-sources');
  return res.data;
}
