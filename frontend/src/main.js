import { createApp, reactive } from 'vue'
import App from './App.vue'
const state = reactive({
  productsApi: import.meta.env.VITE_PRODUCTS_API,
  inventoryApi: import.meta.env.VITE_INVENTORY_API
})
const app = createApp(App)
app.provide('state', state)
app.mount('#app')
