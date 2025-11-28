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
      path: '/roiworkspace',
      component: () => import('@/views/apps/roiworkspace/ItopMapOrderEntry.vue')
    },
    // 产品详情
    {
      name: 'Product Customize',
      path: '/ecommerce/product/detail/:id',
      component: () => import('@/views/apps/ecommerce/ProductDetails.vue')
    },
    // 购物车
    {
      name: 'Product Checkout',
      path: '/ecommerce/checkout',
      component: () => import('@/views/apps/ecommerce/ProductCheckout.vue')
    },
    // Products List
    {
      name: 'Product Listing',
      path: '/ecommerce/productlist',
      component: () => import('@/views/apps/eCommerce/ProductList.vue')
    },
    // 商城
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
      component: () => import('@/views/apps/account-profile/profile/UserProfileTab.vue')
    },
    //订单中心
    {
      name: 'Billing',
      path: '/profile/BillingTab',
      component: () => import('@/views/apps/account-profile/profile/BillingTab.vue')
    },
    //账户安全
    {
      name: 'SecurityTab',
      path: '/profile/SecurityTab',
      component: () => import('@/views/apps/account-profile/profile/SecurityTab.vue')
    },
    //通知
    {
      name: 'NoticeTab',
      path: '/profile/NoticeTab',
      component: () => import('@/views/apps/account-profile/profile/NoticeTab.vue')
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
    }  
  ]
};
export default MainRoutes;
