const AuthRoutes = {
  path: '/auth',
  component: () => import('@/layouts/blank/BlankLayout.vue'),
  meta: {
    requiresAuth: false
  },
  children: [
    {
      name: 'Login',
      path: '/auth/login',
      component: () => import('@/views/authentication/auth-layout/Login1.vue')
    },
    {
      name: 'Register',
      path: '/auth/register',
      component: () => import('@/views/authentication/auth-layout/Register1.vue')
    },
    {
      name: 'Forgot Password',
      path: '/auth/forgot-pwd',
      component: () => import('@/views/authentication/auth-layout/ForgotPwd1.vue')
    },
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
