import axios from '@/utils/axios';

export type OrderPayload = {
  items: Array<Record<string, any>>;
  paymentMethod?: string;
  roiGeojson?: string;
  roiArea?: string | null;
  dateRange?: any;
  modelSelection?: any;
  additionalRequirement?: string;
  total?: number;
  source?: string;
};

export async function createOrder(payload: OrderPayload) {
  const res = await axios.post('/orders', payload);
  return res.data;
}

export async function listOrders() {
  const res = await axios.get('/orders');
  return res.data;
}
