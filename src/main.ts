import { createApp } from 'vue';
import { createPinia } from 'pinia';
import App from './App.vue';
import { router } from './router';
import vuetify from './plugins/vuetify';
import '@/scss/style.scss';
import PerfectScrollbar from 'vue3-perfect-scrollbar';
import VueApexCharts from 'vue3-apexcharts';
import VueTablerIcons from 'vue-tabler-icons';
import { fakeBackend } from '@/utils/helpers/fake-backend';
import VCalendar from 'v-calendar';
import VueRecaptcha from 'vue3-recaptcha-v2';
import Maska from 'maska';
import print from 'vue3-print-nb';
import Vue3EasyDataTable from 'vue3-easy-data-table';
import { createI18n } from 'vue-i18n';
import messages from '@/utils/locales/messages';
import TawkMessengerVue from '@tawk.to/tawk-messenger-vue-3';
import axios from '@/utils/axios';
import { setGeoserverAdminUrl, setGeoserverBaseUrl } from '@/utils/geobackend/geoserver';
import { initGlobalMapHub } from '@/utils/mapHub';
import "vue3-openlayers/vue3-openlayers.css";
import OpenLayersMap, {
  type Vue3OpenlayersGlobalOptions,
} from "vue3-openlayers";
import {Interactions} from 'vue3-openlayers'
const TawkMessenger = TawkMessengerVue as any;

// 创建 i18n 实例，配置国际化选项
const i18n = createI18n({
  legacy: false,
  locale: 'zh', // 默认语言
  messages: messages, // 消息文件
  silentTranslationWarn: true, // 关闭翻译警告
  silentFallbackWarn: true // 关闭回退警告
});

const app = createApp(App)

// 初始化全局地图总线（挂在 window 上）
initGlobalMapHub();

// 编辑器组件
import VMdPreview from "@kangc/v-md-editor/lib/preview";
import '@kangc/v-md-editor/lib/style/preview.css';
import githubTheme from "@kangc/v-md-editor/lib/theme/github";
import '@kangc/v-md-editor/lib/theme/style/github.css';
import hljs from 'highlight.js';

VMdPreview.use(githubTheme, {
  Hljs: hljs,
});

// 配置Tawk
app.use(TawkMessenger, {
  propertyId: '6401f3224247f20fefe3c6bb',
  widgetId: '1gqjprga3'
});

// Enable mock only when explicitly requested.
if (import.meta.env.VITE_ENABLE_MOCK === 'true') {
  import('./_mockApis');
  fakeBackend();
}

async function initGeoserverConfig() {
  try {
    const res = await axios.get('/geoserver-config');
    const data = res.data?.data ?? res.data;
    if (data?.baseUrl) {
      setGeoserverBaseUrl(data.baseUrl);
    }
    if (data?.adminUrl) {
      setGeoserverAdminUrl(data.adminUrl);
    }
  } catch (error) {
    console.warn('Failed to load geoserver config:', error);
  }
}

void initGeoserverConfig();

app.use(router);
app.use(VMdPreview);
app.component('EasyDataTable', Vue3EasyDataTable);
app.use(PerfectScrollbar);
app.use(createPinia());
app.use(VCalendar, {});
app.use(VueTablerIcons);
app.use(print);
app.use(VueRecaptcha, {
  siteKey: '6LdzqbcaAAAAALrGEZWGEZWQHIHUhzJZc8O-KSTdTTh_', // reCAPTCHA 站点密钥
  alterDomain: false // 默认: false
});
app.use(i18n);
app.use(Maska);
app.use(VueApexCharts);
app.use(vuetify);

const options: Vue3OpenlayersGlobalOptions = {
  debug: true,
};
app.use(OpenLayersMap , options);
app.use(Interactions); 

app.mount('#app');

export default i18n;
