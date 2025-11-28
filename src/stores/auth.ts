import { defineStore } from 'pinia';
import { router } from '@/router';
import { getCurrentInstance } from 'vue';
import serverconfig from '../serverconfig';

const baseUrl = `${import.meta.env.VITE_API_URL}/users`;

export const useAuthStore = defineStore({
  id: 'auth',
  state: () => ({
    // 从本地存储初始化状态以使用户保持登录状态
    // @ts-ignore
  }),
  actions: {
  }
});
