import axios from '@/utils/axios';
// @ts-ignore
import { UserInfo, ApiResponse } from './types/user';

export async function getUserInfo(): Promise<ApiResponse<UserInfo>> {
  const res = await axios.get<ApiResponse<UserInfo>>('/get-account');
  return res.data;
}

export async function updateUserInfo(data: Partial<UserInfo>): Promise<ApiResponse> {
  const res = await axios.put<ApiResponse>('/get-account', data);
  return res.data;
}
