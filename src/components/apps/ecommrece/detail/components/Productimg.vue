<script setup>
import { ref, computed, watch } from 'vue';
import { useDisplay } from 'vuetify';
import { useCustomizerStore } from '@/stores/customizer';
import { Carousel, Slide, Navigation } from 'vue3-carousel';
import 'vue3-carousel/dist/carousel.css';

const props = defineProps({
  images: {
    type: Array,
    default: () => []
  }
});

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

const slideShow = computed(() => {
  return props.images.map((url, index) => ({
    image: url,
    id: index
  }));
});

const currentSlide = ref(0);

function slideTo(val) {
  currentSlide.value = val;
}

const hasImages = computed(() => props.images && props.images.length > 0);
const showCarousel = computed(() => hasImages.value && props.images.length > 1);
</script>

<template>
  <div v-if="hasImages" class="product-carousel">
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

      <template v-if="showCarousel" #addons>
        <Navigation />
      </template>
    </Carousel>

    <Carousel
      v-if="showCarousel"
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
        <div class="carousel__item cursor-pointer" @click="slideTo(slide.id)">
          <img alt="product" :src="slide.image" class="w-100" />
        </div>
      </Slide>

      <template #addons>
        <Navigation />
      </template>
    </Carousel>
  </div>
  <div v-else class="d-flex align-center justify-center" style="min-height: 200px;">
    <p class="text-medium-emphasis">No Image</p>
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
