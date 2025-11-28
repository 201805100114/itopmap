import { createRouter, createWebHistory } from 'vue-router';
import MainRoutes from './MainRoutes';
import AuthRoutes from './AuthRoutes';
// import backend from '@/backend/backend'; // 导入 backend

export const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/:pathMatch(.*)*',
      component: () => import('@/views/pages/maintenance/error/Error404.vue')
    },
    // @ts-ignore
    MainRoutes,
    AuthRoutes
  ]
});

router.beforeEach(async (to, from, next) => {
  // 如果用户未登录并试图访问一个受限页面，重定向至登录页面
  const publicPages = ['/auth/login','/auth/register','/auth/forgot-pwd','/roiworkspace','/main/home'];
  const authRequired = !publicPages.includes(to.path);

  let account;
  try {
    // 获取账户信息
    //account = await backend.getAccount();
  } catch (error) {
    console.error('Failed to get account:', error);
    // 如果获取账户信息失败，你可以选择重定向至登录页面，或者做其他处理
    // if (authRequired) {
    //   next();
    // }
  }

  if (to.matched.some((record) => record.meta.requiresAuth)) {
    // 如果账户状态不是 'ok' 或者没有用户数据，重定向至登录页面
    if (authRequired) {
      // return next('/auth/login');
      next()
    } else next();
  } else {
    next();
  }
});

