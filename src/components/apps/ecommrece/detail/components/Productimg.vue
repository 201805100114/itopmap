<script setup>
import { ref, watch, computed } from 'vue';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import { useRoute, useRouter } from 'vue-router';
import { Carousel, Slide, Navigation } from 'vue3-carousel';
import { useDisplay } from 'vuetify';
import { useCustomizerStore } from '@/stores/customizer';
import 'vue3-carousel/dist/carousel.css';

const product1 = '/assets/images/e-commerce/road.png';
const product2 = '/assets/images/e-commerce/urbanwater.png';
const product3 = '/assets/images/e-commerce/urbangreenspace.png';
const product4 = '/assets/images/e-commerce/building.jpg';
const product5 = '/assets/images/e-commerce/customproduct.png';
const product6 = '/assets/images/e-commerce/urbanvacantland.png';
const product7 = '/assets/images/e-commerce/agriculturalplots.png';
const product8 = '/assets/images/e-commerce/tobaccoplants.png';

const store = useEcomStore();
const route = useRoute();
const router = useRouter();
const { xs, sm, md } = useDisplay();
const customizer = useCustomizerStore();
const carouselKey = ref(0);
const thumbsToShow = computed(() => {
  if (xs.value) return 3;
  if (sm.value) return 4;
  if (md.value) return 5;
  return 6;
});

watch(
  () => customizer.boxed,
  () => {
    carouselKey.value += 1;
  }
);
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
  store.updateid(newProduct.productId);
  router.push(`/ecommerce/product/detail/${newProduct.productId}`);
});
function slideTo(val) {
  currentSlide.value = val;
}
</script>

<template>
  <div class="product-carousel">
    <Carousel
      id="gallery"
      :key="`gallery-${carouselKey}`"
      :items-to-show="1"
      :wrap-around="false"
      v-model="currentSlide"
    >
      <Slide v-for="(slide, i) in slideShow" :key="i">
        <div class="carousel__item">
          <img alt="product" :src="slide.image" class="w-100 rounded-md" />
        </div>
      </Slide>

      <template #addons>
        <Navigation />
      </template>
    </Carousel>

    <Carousel
      id="thumbnails"
      :key="`thumbnails-${carouselKey}`"
      :currentSlide="currentSlide"
      :transition="500"
      :items-to-show="thumbsToShow"
      :wrap-around="true"
      v-model="currentSlide"
      ref="carousel"
    >
      <Slide v-for="(slide, i) in slideShow" :key="i">
        <div class="carousel__item cursor-pointer" @click="slideTo(slide.id - 1)">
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
.product-carousel {
  width: 100%;
  min-width: 0;
}

#gallery,
#thumbnails {
  width: 100%;
}

#gallery .carousel__viewport,
#thumbnails .carousel__viewport {
  overflow: hidden;
}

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
