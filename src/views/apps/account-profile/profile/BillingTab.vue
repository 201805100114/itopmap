<script setup lang="ts">
import { ref } from 'vue';

import visaImg from '@/assets/images/pages/Visa.png';
import alipayImg from '@/assets/images/pages/Alipay.png';
import wechatImg from '@/assets/images/pages/Wechat.png';
import { useI18n } from 'vue-i18n';

// icons
import { ArrowNarrowRightIcon } from 'vue-tabler-icons';
const textTaxID = ref('1251 xxxx xxxx xxxx 7H');
const textCompanyaddress = ref('成都理工大学');
const textPhone = ref('0288xxxxxx');
const textBank = ref('中国建设银行');
const textBankaccount = ref('5100 xxxx xxxx xxxx 1849');

const { t } = useI18n();

// const 支付方式 = ref([
//   {
//     img: visaImg,
//     name: '信用卡',
//     excode: '5269 07XX XXXX 8110',
//     default: true,
//     divider: true
//   },
//   {
//     img: alipayImg,
//     name: '支付宝',
//     excode: '177 07XX XXXX',
//     default: false,
//     divider: false
//   },
//   {
//     img: wechatImg,
//     name: '微信',
//     excode: '177 07XX XXXX',
//     default: false,
//     divider: true
//   }
// ]);

const 订单记录 = ref([
  {
    产品名称: '城市绿地',
    购买时间: '2023年 4月 21日',
    支付类型: '微信',
    价格:'319.67',
    订单状态:'已支付'
    
  },
  {
    产品名称: '城市水体',
    购买时间: '2023年 4月 03日',
    支付类型: '银行卡',
    价格:'128.34',
    订单状态:'已支付'
    
  },
  {
    产品名称: '城市建筑',
    购买时间: '2023年 3月 21日',
    支付类型: '微信',
    价格:'354.32',
    订单状态:'已支付'
    
  },
  {
    产品名称: '农业地块',
    购买时间: '2023年 2月 12日',
    支付类型: '支付宝',
    价格:'283.54',
    订单状态:'已支付'
    
  }
]);
</script>

<template>
  <v-row>
    <v-col cols="12">
      <v-card variant="flat">
        <v-card variant="outlined">
          <div class="px-5 py-6">
            <h5 class="text-subtitle-1">{{ $t('Invoice Information') }}</h5>
          </div>
          <v-divider></v-divider>
          <v-card-text>
            <v-row>
              <v-col cols="12">
                <v-text-field type="text" v-model="textTaxID" :label="t('Tax ID')" color="primary" variant="outlined"
                  persistent-hint></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="email" v-model="textCompanyaddress" :label="t('Company Address')" color="primary"
                  variant="outlined" hide-details></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="text" v-model="textPhone" :label="t('Telephone Number')" color="primary"
                  variant="outlined" hide-details></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="text" v-model="textBank" :label="t('Bank Name')" color="primary" variant="outlined"
                  hide-details></v-text-field>
              </v-col>
              <v-col cols="12" lg="6">
                <v-text-field type="text" v-model="textBankaccount" :label="t('Bank Account')" color="primary"
                  variant="outlined" hide-details></v-text-field>
              </v-col>
            </v-row>
            <v-btn color="primary" class="mt-5">{{ $t('Confirm') }}</v-btn>
          </v-card-text>
        </v-card>
      </v-card>
    </v-col>

    <!-- <v-col cols="12">
      <v-card variant="flat">
        <v-card variant="outlined">
          <v-list>
            <v-list-item class="d-sm-flex d-block">
              <template v-slot:title>
                <h5 class="text-subtitle-1 mt-1 mb-3 mb-sm-0">支付方式</h5>
              </template>
              <template v-slot:append>
                <v-btn size="small" color="primary"> 添加新的支付方式 </v-btn>
              </template>
            </v-list-item>
          </v-list>
          <v-divider></v-divider>
          <v-card-text>
            <v-list lines="two">
              <template v-for="(method, i) in 支付方式">
                <v-list-item class="px-0">
                  <template v-slot:prepend>
                    <img :src="method.img" :alt="method.img" width="60" class="mr-3" />
                  </template>
                  <template v-slot:title>
                    <div class="d-none d-sm-block">
                      <h5 class="text-subtitle-1 mt-1">{{ method.name }}</h5>
                      <span class="text-subtitle-2 text-disabled font-weight-medium">账户号码： {{ method.excode }}</span>
                    </div>
                  </template>
                  <template v-slot:append>
                    <div class="d-sm-flex align-center mt-3">
                      <v-chip color="primary" size="small" variant="tonal" v-if="method.default"> 默认支付 </v-chip>
                      <v-chip color="secondary" size="small" variant="tonal" v-else> 设置为默认支付 </v-chip>
                      <v-divider vertical class="mx-4"></v-divider>
                      <v-btn size="small" color="primary">编辑</v-btn>
                    </div>
                  </template>
                </v-list-item>
                <v-divider v-if="method.divider"></v-divider>
              </template>
            </v-list>
          </v-card-text>
        </v-card>
      </v-card>
    </v-col> -->

    <v-col cols="12">
      <v-card variant="flat">
        <v-card variant="outlined">
          <div class="pa-5">
            <h5 class="text-subtitle-1 mt-1">{{ $t('Order History') }}</h5>
          </div>

          <v-divider></v-divider>

          <v-table class="text-no-wrap">
            <thead>
              <tr>
                <th class="text-left">{{ $t('Product Name') }}</th>
                <th class="text-left">{{ $t('Time of purchase') }}</th>
                <th class="text-left">{{ $t('Payment Type') }}</th>
                <th class="text-left">{{ $t('Price') }}</th>
                <th class="text-left">{{ $t('Order Status') }}</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="history in 订单记录" :key="history.产品名称">
                <td>{{ $t(history.产品名称) }}</td>
                <td>{{ $t(history.购买时间) }}</td>
                <td>{{ $t(history.支付类型) }}</td>
                <td>{{ $t(history.价格) }}</td>
                <td>{{ $t(history.订单状态) }}</td>
              </tr>
            </tbody>
          </v-table>
        </v-card>
      </v-card>
    </v-col>
  </v-row>
</template>