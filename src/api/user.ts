import axios from '@/utils/axios';
// @ts-ignore
import { UserInfo, ApiResponse } from './types/user';

export async function getUserInfo(): Promise<ApiResponse<UserInfo>> {
  const res = await axios.get<ApiResponse<UserInfo>>('/get-account');
  const data: any = res.data;
  if (data?.user?.data) return data;
  if (data?.data) {
    return { status: data.status ?? 'ok', user: { data: data.data } } as any;
  }
  return data;
}

export async function updateUserInfo(data: Partial<UserInfo>): Promise<ApiResponse> {
  const res = await axios.put<ApiResponse>('/get-account', data);
  const body: any = res.data;
  if (body?.user?.data) return body;
  if (body?.data) {
    return { status: body.status ?? 'ok', user: { data: body.data } } as any;
  }
  return body;
}

export async function changePassword(data: { oldPassword: string; newPassword: string }): Promise<ApiResponse> {
  const res = await axios.post<ApiResponse>('/change-password', data);
  return res.data;
}
