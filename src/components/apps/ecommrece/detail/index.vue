<script setup>
import { ref, onMounted, computed } from 'vue';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import { useRoute, useRouter } from 'vue-router';
import Productimg from './components/Productimg.vue';
import ProductTab from './components/ProductTab/index.vue';
import FloatingCart from '../cart/FloatingCart.vue';

const store = useEcomStore();
const route = useRoute();
const router = useRouter();
const snackbar = ref(false);
const snackbarText = ref('');
// 定义响应式引用
const startYear = ref(2000);
const endYear = ref(new Date().getFullYear()); // 获取当前年份
const selectedYear = ref(null);
// 计算属性
const label = computed(() => selectedYear.value ? '' : '选择产品年份');
// 计算属性来生成年份范围
const yearRange = computed(() => {
  let years = [];
  for (let year = startYear.value; year <= endYear.value; year++) {
    years.push(year);
  }
  return years.reverse();
})

onMounted(async () => {
  await store.fetchProducts();
  const productId = Number(route.params.id);
  if (!Number.isNaN(productId)) {
    await store.recordProductView(productId);
  }
});

const getProduct = computed(() => {
  const productId = Number(route.params.id);
  return store.products.find((p) => p.id === productId);
});

const handleAddToCart = () => {
  const isStandard = getProduct.value && getProduct.value.type === 'standard';
  if ((isStandard || store.isModelFormValid) && store.isRoiFormValid) {
    const deepProductCopy = JSON.parse(JSON.stringify(getProduct.value));
    store.AddToCart(deepProductCopy);
  } else {
    snackbarText.value = "请先完成参数选择";
    snackbar.value = true;
  }
};

const handlePlaceOrder = () => {
  const isStandard = getProduct.value && getProduct.value.type === 'standard';
  if ((isStandard || store.isModelFormValid) && store.isRoiFormValid) {
    store.AddToCart(getProduct.value);
    router.push('/ecommerce/checkout');
  } else {
    snackbarText.value = "请先完成参数选择";
    snackbar.value = true;
  }
};
</script>
<template>
  <div v-if="getProduct">
    <v-row>
      <v-col lg="4" sm="12">
        <Productimg :images="getProduct.images || []" />
      </v-col>

      <v-col lg="8" sm="12">
        <v-row>
          <div class="d-flex align-top">
            <div>
              <h3 class="text-h3 my-2 mb-3 ms-3">{{ $t(getProduct.name) }}
                <!-- 产品状态： -->
                <v-chip color="info" variant="outlined" size="small"> {{ $t(getProduct.state) }}</v-chip>
              </h3>
            </div>
          </div>
        </v-row>
        <v-divider class="my-3"></v-divider>
        <v-row>
          <v-col lg="12">
            <div class="d-flex align-center gap-2">
              <h2 class="text-h2 text-primary">￥{{ getProduct.offerPrice }}</h2>
              <v-chip color="secondary" size="x-large">
                <p>{{ $t('Original Price') }}</p>
                <p class="text-decoration-line-through text-medium-emphasis">￥{{ getProduct.salePrice }}</p>
              </v-chip>
            </div>
          </v-col>

          <!-- 产品描述 -->
          <v-col lg="12">
            <p class="text-left v-col-lg-12 px-0 text-h5">{{ $t(getProduct.description) }}</p>
          </v-col>
          <v-col lg="6">
            <tr>
              <td>
                <p class="text-left text-subtitle-1" style="font-weight: 600;">{{ $t('Category') }}：</p>
              </td>
              <td>
                <p>{{ $t(getProduct.categories) }}</p>
              </td>
            </tr>
          </v-col>

          <!-- 评分 -->
          <v-col lg="12" class="pb-0 pt-0">
            <div class="d-flex align-items-center gap-2">
              <!-- 通过增加 margin-top 来下调文本 -->
              <p class="text-left text-title-1 mb-0" style="font-weight: 600; margin-top: 12px;">{{ $t('Product Rating')
              }}：</p>
              <v-rating color="primary" half-increment v-model="getProduct.rating"></v-rating>
              <p style="margin-top: 11px">({{ getProduct.rating }}+)</p>
            </div>
          </v-col>

          <!-- 年份选择 -->
          <v-col lg="12">
            <v-select variant="outlined" :menu-props="{ maxHeight: 280 }"
              style="width: 220px; " :label="$t('label')" :items="yearRange"
              v-model="selectedYear">
            </v-select>
          </v-col>
          <v-col lg="6">
            <v-btn block color="primary" @click="handleAddToCart">
              <p style="font-weight: bold;">{{ $t('Add to Cart') }}</p>
            </v-btn>
          </v-col>
          <v-col lg="6">
            <v-btn block color="secondary" @click="handlePlaceOrder">
              <p style="font-weight: bold;">{{ $t('Order Now') }}</p>
            </v-btn>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
    <ProductTab />
    <FloatingCart />
    <v-snackbar v-model="snackbar" variant="flat" location="top center" timeout="2000" color="#EF5350" rounded="md"
      class="text-white">
      {{ snackbarText }}
      <template v-slot:actions>
        <v-btn color="pink" variant="text" @click="snackbar = false">
          关闭
        </v-btn>
      </template>
    </v-snackbar>
  </div>
</template>
