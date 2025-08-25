<script setup>
import { ref, watch, onMounted } from 'vue'
import { createApi } from '../api'
const props = defineProps({
  product: { type: Object, required: true },
  inventoryApi: { type: String, required: true }
})
const emit = defineEmits(['purchased'])
const api = createApi(props.inventoryApi)
const qty = ref(0)
const buyAmount = ref(1)
const loading = ref(false)
const error = ref('')
async function load() {
  loading.value = true; error.value = ''
  try {
    const r = await api.get(`/inventories/${props.product.id}`)
    qty.value = r.data.data.attributes.quantity
  } catch (e) { error.value = e.message }
  finally { loading.value = false }
}
async function purchase() {
  loading.value = true; error.value = ''
  try {
    await api.post(`/inventories/${props.product.id}/purchase`, { quantity: Number(buyAmount.value) })
    await load(); emit('purchased')
  } catch (e) { error.value = e.message }
  finally { loading.value = false }
}
onMounted(load)
watch(() => props.product.id, load)
</script>
<template>
  <div class="card">
    <h2>{{ product.name }}</h2>
    <p>{{ product.description }}</p>
    <p><strong>Precio:</strong> $ {{ product.price }}</p>
    <p><strong>Disponible:</strong> {{ qty }}</p>
    <div style="display:flex; gap:.5rem; align-items:center;">
      <input type="number" v-model="buyAmount" min="1" />
      <button :disabled="loading" @click="purchase">Comprar</button>
    </div>
    <div v-if="loading">Procesando...</div>
    <div v-if="error" style="color:red">{{ error }}</div>
  </div>
</template>
