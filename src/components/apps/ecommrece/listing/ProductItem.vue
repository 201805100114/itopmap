<script setup lang="ts">
import { ref, defineEmits } from 'vue';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import { useI18n } from 'vue-i18n';
import { BasketIcon, DiscountCheckIcon } from 'vue-tabler-icons';
const { t } = useI18n();
const props = defineProps({
  name: String,
  image: String,
  desc: String,
  rating: Number,
  popularity: Number,
  salePrice: Number,
  offerPrice: Number,
  goto: Number || String || Object || Array
});

const rate = ref(props.rating);

const emit = defineEmits(['handlecart']);

const store = useEcomStore();
const successsnackbar = ref(false);
const handleAddToCart = () => {
  if (store.isModelFormValid && store.isRoiFormValid) {
    emit('handlecart', (successsnackbar.value = true))
  } else {
    ;
  }
};

</script>

<template>
  <v-card variant="outlined" class="hover rounded white withbg overflow-hidden" aspect-ratio="1">
    <router-link :to="`/ecommerce/product/detail/${goto}`" class="router-link-active">
      <img alt="product" :src="image" class="w-50 mx-auto d-flex justify-content-center mt-3" />

      <v-card-item class="pa-0">
        <!-- 商品标题 -->
        <v-card-title>
          <v-spacer />
          <div class="text-center text-h4">{{ $t(name!) }}</div>
          <v-spacer />
        </v-card-title>

        <v-card-text>
          <!-- 商品简介 -->
          <p class="text-medium-emphasis descriptionH overflow-hidden text-truncate">{{ $t(desc!) }}</p>
          <!-- 评分 -->
          <div class="text-medium-emphasis align-center d-flex gap-2">
            <v-rating color="warning" half-increments size="small" v-model="rate" density="compact"> </v-rating>
            <small>({{ rating }}+)</small>
          </div>
          <div class="text-caption text-medium-emphasis text-end mb-3 views-line">
            {{ $t('Views') }} {{ popularity ?? 0 }}
          </div>
          <!-- 价格 -->
          <div class="d-flex align-center gap-2">
            <DiscountCheckIcon size="18" v-if="typeof offerPrice !== 'undefined'" />
            <h4 class="text-h4">¥{{ offerPrice }}</h4>
            <!-- todo：这里需要设置一个标志，有salePrice的时候才显示 -->
            <p class="text-decoration-line-through text-medium-emphasis">¥{{ salePrice }}</p>
            <!-- 购买按钮 -->
            <v-btn color="primary" class="ml-auto" size="small" @click="handleAddToCart">
              <BasketIcon size="18" />
            </v-btn>
          </div>
        </v-card-text>
        <!-- 加入购物车提示 -->
        <v-snackbar variant="flat" location="top center" color="success" rounded="md" class="text-white"
          v-model="successsnackbar">
          已加入购物车
        </v-snackbar>
      </v-card-item>
    </router-link>
  </v-card>
</template>

<style scoped>
.router-link-active {
  text-decoration: none;
  color: black;
}

.views-line {
  white-space: nowrap;
}
</style>
