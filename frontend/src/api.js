import axios from 'axios'
export function createApi(baseURL) {
  const client = axios.create({ baseURL, timeout: 4000 })
  client.interceptors.response.use(
    res => res,
    err => {
      const msg = err?.response?.data?.errors?.[0]?.detail || err.message
      return Promise.reject(new Error(msg))
    }
  )
  return client
}
