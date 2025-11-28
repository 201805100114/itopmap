<script setup>
import { ref, watch} from 'vue';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import { useRoute,useRouter } from 'vue-router';
import { Carousel, Slide, Navigation } from 'vue3-carousel';
import 'vue3-carousel/dist/carousel.css';

import product1 from '@/assets/images/e-commerce/customproduct.png';
import product2 from '@/assets/images/e-commerce/urbanwater.png';
import product3 from '@/assets/images/e-commerce/urbangreenspace.png';
import product4 from '@/assets/images/e-commerce/building.jpg';
import product5 from '@/assets/images/e-commerce/road.png';
import product6 from '@/assets/images/e-commerce/urbanvacantland.png';
import product7 from '@/assets/images/e-commerce/agriculturalplots.png';
import product8 from '@/assets/images/e-commerce/tobaccoplants.png';

const store = useEcomStore();
const route = useRoute();
const router = useRouter();
const slideShow = [
  {
    image: product1,
    id: 1,
    productId: '1'
  },
  {
    image: product2,
    id: 2,
    productId: '2'
  },
  {
    image: product3,
    id: 3,
    productId: '3'
  },
  {
    image: product4,
    id: 4,
    productId: '4'
  },
  {
    image: product5,
    id: 5,
    productId: '5'
  },
  {
    image: product6,
    id: 6,
    productId: '6'
  },
  {
    image: product7,
    id: 7,
    productId: '7'
  },
  {
    image: product8,
    id: 8,
    productId: '8'
  }
];

// 监听currentSlide的变化并更新产品信息
const currentSlide = ref(route.params.id - 1);
watch(currentSlide, (newVal) => {
  const newProduct = slideShow[newVal];
  store.updateid (newProduct.productId);
  router.push(`/ecommerce/product/detail/${newProduct.productId}`);
});
function slideTo(val) {
  currentSlide.value = val;
}
</script>

<template>
  <div>
    <Carousel id="gallery" :items-to-show="1" :wrap-around="false" v-model="currentSlide">
      <Slide v-for="(slide, i) in slideShow" :key="i">
        <div class="carousel__item" >
          <img alt="product" :src="slide.image" class="w-100 rounded-md" />
        </div>
      </Slide>

      <template #addons>
        <Navigation />
      </template>
    </Carousel>

    <Carousel
      id="thumbnails"
      :currentSlide="currentSlide"
      :transition="500"
      :items-to-show="6"
      :wrap-around="true"
      v-model="currentSlide"
      ref="carousel"
    >
      <Slide v-for="(slide, i) in slideShow" :key="i"  >
        <div class="carousel__item cursor-pointer" @click="slideTo(slide.id - 1)" >
          <img alt="product" :src="slide.image" class="w-100" />
        </div>
      </Slide>

      <template #addons>
        <Navigation />
      </template>
    </Carousel>
  </div>
</template>
<style lang="scss">
#thumbnails {
  .carousel__slide {
    border: 2px solid transparent;
    line-height: 0px;
  }
  .carousel__slide--active {
    border: 2px solid rgb(var(--v-theme-primary));
  }
}
</style>
