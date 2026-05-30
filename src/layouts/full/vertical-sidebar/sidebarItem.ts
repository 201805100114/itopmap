import {
  BrandGravatarIcon,
  MenuIcon,
  CircleIcon,
  ClipboardIcon,
  ShapeIcon,
  CircleOffIcon,
  BoxMultipleIcon,
  BrandChromeIcon,
  HelpIcon,
  SitemapIcon,
  PhoneCallIcon,
  BasketIcon,
  UserCheckIcon
} from 'vue-tabler-icons';


export interface menu {
  header?: string;
  title?: string;
  icon?: any;
  to?: string;
  divider?: boolean;
  chip?: string;
  chipColor?: string;
  chipVariant?: string;
  chipIcon?: string;
  children?: menu[];
  disabled?: boolean;
  type?: string;
  subCaption?: string;
  adminOnly?: boolean;
}

const sidebarItem: menu[] = [
  { header: 'Console' },
  {
    title: 'iTopMap',
    icon: BrandChromeIcon,
    to: '/'
  },
  { divider: true },
  { header: '其他' },
  {
    title: 'Special Case',
    icon: MenuIcon,
    to: '#',
    children: [
      {
        title: 'UrbanGreenLand',
        icon: CircleIcon,
        to: '/examples/landcover1'
      },
      // {
      //   title: 'UrbanWater',
      //   icon: CircleIcon,
      //   to: '/examples/landcover2'
      // },
      {
        title: 'UrbanBuilding',
        icon: CircleIcon,
        to: '/examples/landcover3'
      },
      {
        title: 'UrbanRoad',
        icon: CircleIcon,
        to: '/examples/landcover4'
      },
      {
        title: 'AgriculturalPlot',
        icon: CircleIcon,
        to: '/examples/landcover5'
      },
      // {
      //   title: 'TobaccoPlant',
      //   icon: CircleIcon,
      //   to: '/examples/landcover10'
      // },
      // {
      //   title: 'UrbanSpace',
      //   icon: CircleIcon,
      //   to: '/examples/landcover11'
      // },
    ]
  },
  // {
  //   title: 'Other Case',
  //   icon: MenuIcon,
  //   to: '#',
  //   children: [
  //     {
  //       title: 'Ecological Value Products (GEP)',
  //       icon: CircleIcon,
  //       to: '/examples/landcover9'
  //     },
  //   ]
  // },
  { divider: true },

  {
    title: 'Create Order',
    icon: BasketIcon,
    to: '/ecommerce/',
    children: [
      // {
      //   title: 'Customize Order',
      //   icon: CircleIcon,
      //   to: '/ecommerce/product/detail/1'
      // },
      {
        title: 'Store',
        icon: CircleIcon,
        to: '/ecommerce/products'
      },
      {
        title: 'Cart',
        icon: CircleIcon,
        to: '/ecommerce/checkout'
      },
      
      // {
      //   title: 'Product List',
      //   icon: CircleIcon,
      //   to: '/ecommerce/productlist'
      // },
    ]
  },
  {
    title: 'Account Management',
    icon: UserCheckIcon,
    to: '#',
    children: [
      {
        title: 'Personal Information',
        icon: CircleIcon,
        to: '/profile/UserProfileTab'
      },
      {
        title: 'Order Center',
        icon: CircleIcon,
        to: '/profile/BillingTab'
      },
      {
        title: 'Account Security',
        icon: CircleIcon,
        to: '/profile/SecurityTab'
      },
      {
        title: 'Notifications',
        icon: CircleIcon,
        to: '/profile/NoticeTab'
      },
    ]
  },
  {
    title: 'Admin',
    icon: MenuIcon,
    to: '#',
    adminOnly: true,
    children: [
      {
        title: 'Order Management',
        icon: CircleIcon,
        to: '/admin/orders',
        adminOnly: true
      },
      {
        title: 'Special Case Management',
        icon: CircleIcon,
        to: '/admin/special-cases',
        adminOnly: true
      },
      {
        title: 'Product Management',
        icon: CircleIcon,
        to: '/admin/products',
        adminOnly: true
      },
      {
        title: 'GeoServer Management',
        icon: CircleIcon,
        to: '/admin/geoserver',
        adminOnly: true
      },
      {
        title: 'Article Management',
        icon: CircleIcon,
        to: '/admin/articles',
        adminOnly: true
      },
      {
        title: 'API Key Management',
        icon: CircleIcon,
        to: '/admin/api-keys',
        adminOnly: true
      },
      {
        title: 'File Management',
        icon: CircleIcon,
        to: '/admin/files',
        adminOnly: true
      },
      {
        title: 'WeChat Config Management',
        icon: CircleIcon,
        to: '/admin/wechat-config',
        adminOnly: true
      }
    ]
  },
  {
    title: 'Article Library',
    icon: ClipboardIcon,
    to: '#',
    children: [
      {
        title: 'ArticleHome',
        icon: CircleIcon,
        to: '/articles/Articlepage'
      },
    ]
  },

  { divider: true },

  // {
  //   title: 'Disabled Menu',
  //   icon: CircleOffIcon,
  //   disabled: true,
  //   to: ''
  // },
  // {
  //   title: 'Oval Chip',
  //   icon: CircleIcon,
  //   chip: '9',
  //   chipColor: 'primary',
  //   to: ''
  // },
  // {
  //   title: 'Avatar',
  //   icon: BrandGravatarIcon,
  //   chip: 'coded',
  //   chipColor: 'primary',
  //   chipIcon: 'mdi-account-circle',
  //   to: ''
  // },
  // {
  //   title: 'Outline',
  //   icon: ShapeIcon,
  //   chip: 'outline',
  //   chipColor: 'primary',
  //   chipVariant: 'outlined',
  //   to: ''
  // },
  // {
  //   title: 'Sub Caption',
  //   icon: BoxMultipleIcon,
  //   subCaption: 'caption title',
  //   to: ''
  // },

  { divider: true },

  {
    title: '关于我们',
    icon: PhoneCallIcon,
    to: '/aboutus/timeline',
  },
  // {
  //   title: 'Documentation',
  //   icon: HelpIcon,
  //   to: '/https://codedthemes.gitbook.io/berry-vuetify/',
  //   type: 'external'
  // },
  // {
  //   title: 'Road Map',
  //   icon: SitemapIcon,
  //   to: 'https://codedthemes.gitbook.io/berry-vuetify/roadmap',
  //   type: 'external'
  // }

];

export default sidebarItem;
