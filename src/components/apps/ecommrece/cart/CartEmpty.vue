<script setup lang="ts">
// assets
</script>

<template>
  <v-row class="justify-center">
    <v-col class="text-center" lg="6">
      <h1 class="text-h1">{{$t('Cart is Empty')}}</h1>
      <p>{{ $t('Shopping Cart Tips') }}</p>
      <v-btn class="mt-3" to="/ecommerce/products" variant="flat" color="primary">{{ $t('Go Back to Shopping') }}</v-btn>
    </v-col>
  </v-row>
</template>
