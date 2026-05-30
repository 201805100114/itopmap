const MainRoutes = {
  path: '/main',
  meta: {
    requiresAuth: true
  },
  redirect: '/',
  component: () => import('@/layouts/full/FullLayout.vue'),
  children: [
    {
      name: '',
      path: '/',
      redirect: '/roiworkspace',
    },
    {
      name: 'Starter',
      path: '/roiworkspaceold',
      component: () => import('@/views/apps/roiworkspace/ItopMapOrderEntryOld.vue')
    },
    // 产品详情
    {
      name: 'Product Customize',
      path: '/ecommerce/product/detail/:id',
      component: () => import('@/components/apps/ecommrece/detail/index.vue')
    },
    // 购物车
    {
      name: 'Product Checkout',
      path: '/ecommerce/checkout',
      component: () => import('@/views/apps/ecommerce/ProductCheckout.vue')
    },
    // 商城主页面
    {
      name: 'ecom Products',
      path: '/ecommerce/products',
      component: () => import('@/views/apps/eCommerce/ProductPage.vue')
    },
    // 关于我们-时间线
    {
      name: 'Timeline',
      path: '/aboutus/timeline',
      component: () => import('@/views/apps/timeline/Timeline.vue')
    },
    // 个人资料
    {
      name: 'UserProfile',
      path: '/profile/UserProfileTab',
      component: () => import('@/views/apps/account-profile/UserProfileTab.vue')
    },
    //订单中心
    {
      name: 'Billing',
      path: '/profile/BillingTab',
      component: () => import('@/views/apps/account-profile/BillingTab.vue')
    },
    //账户安全
    {
      name: 'SecurityTab',
      path: '/profile/SecurityTab',
      component: () => import('@/views/apps/account-profile/SecurityTab.vue')
    },
    //通知
    {
      name: 'NoticeTab',
      path: '/profile/NoticeTab',
      component: () => import('@/views/apps/account-profile/NoticeTab.vue')
    },
    //产品说明书主页
    {
      name: 'ArticleHome',
      path: '/articles/Articlepage',
      component: () => import('@/views/apps/articles/Articlepage.vue')
    },
    //文章内容
    {
      name: 'Article Content',
      path: '/articles/content/:id',
      component: () => import('@/views/apps/articles/ArticleDetails.vue')
    },
    //专题案例
    {
      path: '/examples/:mapIdentifiers',
      component: () => import('@/views/apps/examples/SwipMap.vue'),
      props: true
    },
    //新版地图界面
    {
      name: 'StarterNew',
      path: '/roiworkspace',
      component: () => import('@/views/apps/roiworkspace/ItopMapOrderEntryOld.vue')
    },
    {
      name: 'Admin Orders',
      path: '/admin/orders',
      component: () => import('@/views/apps/admin/AdminOrders.vue'),
      meta: { requiresAdmin: true }
    },
    {
      name: 'Admin Order Detail',
      path: '/admin/orders/:id',
      component: () => import('@/views/apps/admin/AdminOrderDetail.vue'),
      meta: { requiresAdmin: true }
    },
    {
      name: 'Admin Special Cases',
      path: '/admin/special-cases',
      component: () => import('@/views/apps/admin/AdminSpecialCases.vue'),
      meta: { requiresAdmin: true }
    },
    {
      name: 'Admin Products',
      path: '/admin/products',
      component: () => import('@/views/apps/admin/AdminProducts.vue'),
      meta: { requiresAdmin: true }
    },
    {
      name: 'Admin GeoServer',
      path: '/admin/geoserver',
      component: () => import('@/views/apps/admin/AdminGeoserverRedirect.vue'),
      meta: { requiresAdmin: true }
    },
    {
      name: 'Admin Articles',
      path: '/admin/articles',
      component: () => import('@/views/apps/admin/AdminArticles.vue'),
      meta: { requiresAdmin: true }
    },
    {
      name: 'Admin API Keys',
      path: '/admin/api-keys',
      component: () => import('@/views/apps/admin/AdminApiKeys.vue'),
      meta: { requiresAdmin: true }
    },
    {
      name: 'Admin File Manager',
      path: '/admin/files',
      component: () => import('@/views/apps/admin/AdminFileManager.vue'),
      meta: { requiresAdmin: true }
    },
    {
      name: 'Admin WeChat Config',
      path: '/admin/wechat-config',
      component: () => import('@/views/apps/admin/AdminWeChatConfig.vue'),
      meta: { requiresAdmin: true }
    }
  ]
};
export default MainRoutes;
