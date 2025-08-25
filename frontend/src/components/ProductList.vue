<script setup>
import { ref, watch, onMounted } from 'vue'
import { createApi } from '../api'
const props = defineProps({ productsApi: { type: String, required: true } })
const emit = defineEmits(['select'])
const api = createApi(props.productsApi)
const items = ref([])
const page = ref(1)
const size = ref(5)
const totalPages = ref(1)
const loading = ref(false)
const error = ref('')
async function load() {
  loading.value = true; error.value = ''
  try {
    const r = await api.get(`/products?page_number=${page.value}&page_size=${size.value}`)
    items.value = r.data.data.map(d => ({ id: d.id, ...d.attributes }))
    totalPages.value = r.data.meta.page.pages
  } catch (e) { error.value = e.message }
  finally { loading.value = false }
}
onMounted(load)
watch([page, size], load)
</script>
<template>
  <div class="card">
    <h2>Productos</h2>
    <div v-if="loading">Cargando...</div>
    <div v-if="error" style="color:red">{{ error }}</div>
    <ul>
      <li v-for="p in items" :key="p.id" style="display:flex; justify-content:space-between; gap:.5rem; padding:.25rem 0;">
        <span>{{ p.name }} — $ {{ p.price }}</span>
        <button @click="$emit('select', p)">Ver</button>
      </li>
    </ul>
    <div style="display:flex; gap:.5rem; margin-top:.5rem;">
      <button :disabled="page<=1" @click="page--">Prev</button>
      <span>Página {{ page }} / {{ totalPages }}</span>
      <button :disabled="page>=totalPages" @click="page++">Next</button>
    </div>
  </div>
</template>
