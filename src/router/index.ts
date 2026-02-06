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

router.beforeEach((to, from, next) => {
  const publicPages = ['/auth/login', '/roiworkspace', '/articles/Articlepage', '/aboutus/timeline'];
  const isPublicRoute =
    publicPages.includes(to.path) ||
    /^\/examples\/[^/]+$/.test(to.path);
  const authRequired = !isPublicRoute;
  const token = localStorage.getItem('token');

  if (authRequired && !token) {
    return next('/auth/login');
  }
  next();
});


