import axios from '@/utils/axios';
// @ts-ignore
import { ApiResponse } from './types/user';

export async function loginWithCode(code: string, state: string): Promise<ApiResponse<{ jwt: string }>> {
  const res = await axios.get('/signin', {
    params: { code, state }
  });
  return res.data;
}

export async function logout(): Promise<ApiResponse> {
  const res = await axios.post('/logout');
  return res.data;
}
