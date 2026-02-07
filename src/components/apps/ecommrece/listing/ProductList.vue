<script setup>
import { ref, shallowRef, onMounted, computed } from 'vue';
import ProductItemVue from './ProductItem.vue';
import { useEcomStore } from '@/stores/apps/eCommerce/eCommerce';
import { orderBy } from 'lodash';
import { useDisplay } from 'vuetify';
import ProductEmplty from './ProductEmplty.vue';
import ProductFilters from './ProductFilters.vue';
import FloatingCart from '../cart/FloatingCart.vue';
import { useI18n } from 'vue-i18n';
const { t } = useI18n();
const store = useEcomStore();

onMounted(() => {
  store.fetchProducts();
});

const getProducts = computed(() => {
  return store.products;
});

const sortbyname = shallowRef(['价格：高到低', '价格：低到高', '最受欢迎', '最新']);
const selected = ref('价格：低到高');
const searchValue = ref('');
const sDrawer = ref(false);

const getVisibleProduct = (products, sortBy, search, gender, category) => {
  // SORT BY
  if (sortBy === '最受欢迎') {
    products = orderBy(products, ['popularity'], ['desc']);
  }
  if (sortBy === '价格：高到低') {
    products = orderBy(products, ['salePrice'], ['desc']);
  }
  if (sortBy === '价格：低到高') {
    products = orderBy(products, ['salePrice'], ['asc']);
  }
  if (sortBy === '最新') {
    products = orderBy(products, ['created'], ['asc']);
  }
  if (gender) {
    products = products.filter((product) => {
      return product.gender.includes(gender);
    });
  }
  if (category !== 'all') {
    products = products.filter((product) => {
      return product.categories.includes(category);
    });
  }
  const searchTerm = (typeof search === 'string' ? search : search?.value || '').trim().toLowerCase();
  if (searchTerm) {
    products = products.filter((product) => {
      const rawName = (product.name || '').toString().toLowerCase();
      const translatedName = t(product.name || '').toString().toLowerCase();
      return rawName.includes(searchTerm) || translatedName.includes(searchTerm);
    });
  }

  return products;
};

const filteredProducts = computed(() => {
  return getVisibleProduct(getProducts.value, selected.value, searchValue, store.gender, store.category);
});
const toggleSide = ref(false);
const { lgAndUp } = useDisplay();
const handleToggle = () => {
  toggleSide.value = !toggleSide.value;
};
const handleMobileDrawer = () => {
  sDrawer.value = !sDrawer.value;
};

function AddCart(p) {
  store.AddToCart(p);
}
</script>

<template>
  <v-row class="align-center">
    <v-col lg="6" sm="6" cols="12">
      <div class="d-flex gap-2 align-center">
        <v-text-field
          variant="outlined"
          v-model="searchValue"
          prepend-inner-icon="mdi-magnify"
          persistent-placeholder
          :placeholder="$t('Search Product')"
          hide-details
          density="compact"
          color="primary"
        ></v-text-field>
        <div v-if="lgAndUp">
          <v-select :items="sortbyname" color="primary" variant="outlined" hide-details density="compact" v-model="selected"></v-select>
        </div>
      </div>
    </v-col>
  </v-row>
  <v-divider class="my-3 mb-6"></v-divider>
  <v-row>
    <v-col cols>
      <v-row v-if="filteredProducts.length >= 1">
        <v-col cols="12" sm="6" md="4" lg="3" xl="2" v-for="product in filteredProducts" :key="product.id">
          <ProductItemVue
            :name="product.name"
            :image="product.image"
            :desc="product.description"
            :salePrice="product.salePrice"
            :offerPrice="product.offerPrice"
            :rating="product.rating"
            :popularity="product.popularity"
            :goto="product.id"
            @handlecart="AddCart(product)"
          />
        </v-col>
      </v-row>
      <ProductEmplty v-else />
    </v-col>
  </v-row>
  <FloatingCart />
</template>
<style lang="scss">
.filterSidebar {
  max-width: 350px;
}
</style>
