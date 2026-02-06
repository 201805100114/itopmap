<script setup lang="ts">
import { ref } from 'vue';

import BaseBreadcrumb from '@/components/shared/BaseBreadcrumb.vue';
import UiParentCard from '@/components/shared/UiParentCard.vue';
import { useI18n } from 'vue-i18n';

const { t } = useI18n();

const page = ref({ title: '关于我们' });
const breadcrumbs = ref([
  {
    text: '仪表盘',
    disabled: false,
    href: '#'
  },
  {
    text: '关于我们',
    disabled: true,
    href: '#'
  }
]);

type timestamp = {
  id: number;
  time: string;
  color: string;
  title: {
    title: string;
    subtitle: string;
  };
  content?: string;
  avatars?: string[];
};

// timeline data
const timestamps = ref<timestamp[]>([
  {
    id: 7,
    time: "2023.06",
    color: 'secondary',
    title:{
      title: "重新设计了网站UI，集成个人用户信息管理功能",
      subtitle: "Web App"
    }
  },
  {
    id: 6,
    time: "2023.03",
    color: 'primary',
    title:{
      title: "网站用户注册功能，集成微信登录功能",
      subtitle: "Web App"
    }
  },
  {
    id: 5,
    time: "2022.09",
    color: 'secondary',
    title:{
      title: "若干遥感信息提取案例添加",
      subtitle: "Web App"
    }
  },
  {
    id: 4,
    time: "2022.06",
    color: 'primary',
    title:{
      title: "基于VUE重新架构了新版网站，并重新梳理了网站模块的逻辑",
      subtitle: "Web App"
    }
  },
  {
    id: 2,
    time: "2022.03",
    color: "secondary",
    title: {
      title:"获得成都市科技局创新创业项目资助",
      subtitle: "Project",
    },
  },
  {
    id: 1,
    time: "2021.11",
    color: "primary",
    title: {
      title:"建立老版iTopMap网站，发布了一系列面向城市的遥感数据产品",
      subtitle: "Web App",
    },
    avatars: [
      "https://avataaars.io/?avatarStyle=Circle&topType=ShortHairTheCaesar&accessoriesType=Sunglasses&hairColor=Blonde&facialHairType=BeardLight&facialHairColor=Blonde&clotheType=Hoodie&clotheColor=Gray02&eyeType=Squint&eyebrowType=FlatNatural&mouthType=Twinkle&skinColor=Pale",
      "https://avataaars.io/?avatarStyle=Circle&topType=ShortHairFrizzle&accessoriesType=Prescription02&hairColor=Black&facialHairType=MoustacheMagnum&facialHairColor=BrownDark&clotheType=BlazerSweater&clotheColor=Black&eyeType=Default&eyebrowType=FlatNatural&mouthType=Default&skinColor=Tanned",
      "https://avataaars.io/?avatarStyle=Circle&topType=ShortHairShortCurly&accessoriesType=Prescription01&hairColor=Auburn&facialHairType=Blank&clotheType=ShirtScoopNeck&clotheColor=Black&eyeType=Wink&eyebrowType=RaisedExcitedNatural&mouthType=Smile&skinColor=Pale",
      "https://avataaars.io/?avatarStyle=Circle&topType=LongHairMiaWallace&accessoriesType=Sunglasses&hairColor=BlondeGolden&facialHairType=Blank&clotheType=BlazerSweater&eyeType=Surprised&eyebrowType=RaisedExcited&mouthType=Smile&skinColor=Pale",
    ]
  }
]);
</script>

<template>
  <BaseBreadcrumb :title="page.title" :breadcrumbs="breadcrumbs"></BaseBreadcrumb>
  <v-row>
    <v-col cols="12" md="12">
      <UiParentCard :title="t('Timeline')">
        <v-timeline side="end" align="start">
          <v-timeline-item size="x-small" :dot-color="item.color" no-gutters v-for="(item, index) in timestamps"
            :key="index">
            <div class="d-flex">
              <!-- 时间 -->
              <strong class="mr-4">{{ item.time }}</strong>
              <div>
                <!-- 标题 -->
                <strong>{{ item.title.title }}</strong>
                <!-- 副标题 -->
                <div class="text-caption">{{ item.title.subtitle }}</div>
                <!-- 人员 -->
                <v-avatar v-for="(avatar, avatarIndex) in item.avatars" :key="avatarIndex">
                  <v-img :src="avatar"></v-img>
                </v-avatar>
                <!-- 内容 -->
                <div> {{ item.content }} </div>
              </div>
            </div>
          </v-timeline-item>
        </v-timeline>
      </UiParentCard>
    </v-col>
  </v-row>
</template>