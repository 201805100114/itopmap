const AuthRoutes = {
  path: '/auth',
  component: () => import('@/layouts/blank/BlankLayout.vue'),
  meta: {
    requiresAuth: false
  },
  children: [
    {
      name: 'Callback',
      path: '/auth/callback',
      component: () => import('@/views/authentication/callback/CallBack.vue')
    },
    {
      name: 'Error 404',
      path: '/pages/error',
      component: () => import('@/views/pages/maintenance/error/Error404.vue')
    }
  ]
};

export default AuthRoutes;
