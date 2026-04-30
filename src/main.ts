import { createApp } from 'vue';
import { createPinia } from 'pinia';
import App from './App.vue';
import { router } from './router';
import vuetify from './plugins/vuetify';
import '@/scss/style.scss';
import PerfectScrollbar from 'vue3-perfect-scrollbar';
import VueApexCharts from 'vue3-apexcharts';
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
import { fetchApiKeys } from '@/utils/mapApiKeys';
import 'vue3-openlayers/vue3-openlayers.css';
import OpenLayersMap, { type Vue3OpenlayersGlobalOptions } from 'vue3-openlayers';
import { Interactions } from 'vue3-openlayers';

import VMdPreview from '@kangc/v-md-editor/lib/preview';
import '@kangc/v-md-editor/lib/style/preview.css';
import githubTheme from '@kangc/v-md-editor/lib/theme/github';
import '@kangc/v-md-editor/lib/theme/style/github.css';
import hljs from 'highlight.js';

const TawkMessenger = TawkMessengerVue as any;

type BootWindow = Window & {
  __APP_BOOT_PROGRESS__?: (value: number) => void;
  __APP_BOOT_DONE__?: () => void;
};

const bootWindow = window as BootWindow;

const setBootProgress = (value: number) => {
  if (typeof bootWindow.__APP_BOOT_PROGRESS__ === 'function') {
    bootWindow.__APP_BOOT_PROGRESS__(value);
  }
};

const finishBootProgress = () => {
  if (typeof bootWindow.__APP_BOOT_DONE__ === 'function') {
    bootWindow.__APP_BOOT_DONE__();
  }
};

setBootProgress(10);

const i18n = createI18n({
  legacy: false,
  locale: 'zh',
  messages: messages,
  silentTranslationWarn: true,
  silentFallbackWarn: true
});

const app = createApp(App);
setBootProgress(24);

initGlobalMapHub();
setBootProgress(32);

VMdPreview.use(githubTheme, {
  Hljs: hljs
});
setBootProgress(44);

app.use(TawkMessenger, {
  propertyId: '6401f3224247f20fefe3c6bb',
  widgetId: '1gqjprga3'
});
setBootProgress(52);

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

void Promise.all([initGeoserverConfig(), fetchApiKeys()]).finally(() => {
  setBootProgress(78);
});

app.use(router);
app.use(VMdPreview);
app.component('EasyDataTable', Vue3EasyDataTable);
app.use(PerfectScrollbar);
app.use(createPinia());
app.use(VCalendar, {});
app.use(print);
app.use(VueRecaptcha, {
  siteKey: '6LdzqbcaAAAAALrGEZWGEZWQHIHUhzJZc8O-KSTdTTh_',
  alterDomain: false
});
app.use(i18n);
app.use(Maska);
app.use(VueApexCharts);
app.use(vuetify);
setBootProgress(86);

const options: Vue3OpenlayersGlobalOptions = {
  debug: true
};
app.use(OpenLayersMap, options);
app.use(Interactions);
setBootProgress(94);

app.mount('#app');
requestAnimationFrame(() => {
  window.setTimeout(() => finishBootProgress(), 80);
});

export default i18n;
