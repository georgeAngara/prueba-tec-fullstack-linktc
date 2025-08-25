<script setup>
import { inject, ref } from 'vue'
import ProductList from './components/ProductList.vue'
import ProductDetail from './components/ProductDetail.vue'
const state = inject('state')
const selected = ref(null)
const refreshKey = ref(0)
function onSelect(p) { selected.value = p }
function onPurchased() { refreshKey.value++ }
</script>
<template>
  <div style="max-width: 1000px; margin: 0 auto; padding: 1rem; font-family: system-ui;">
    <h1>Microshop</h1>
    <div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
      <ProductList :products-api="state.productsApi" @select="onSelect" />
      <ProductDetail v-if="selected" :key="refreshKey" :product="selected" :inventory-api="state.inventoryApi" @purchased="onPurchased" />
      <div v-else class="card">Selecciona un producto</div>
    </div>
  </div>
</template>
<style>
.card { padding: 1rem; border: 1px solid #ddd; border-radius: 12px; box-shadow: 0 1px 4px rgba(0,0,0,.05); }
button { padding: .5rem .75rem; border: 1px solid #ddd; border-radius: 10px; cursor: pointer; }
input { padding: .4rem .5rem; border: 1px solid #ddd; border-radius: 8px; width: 100px; }
</style>
