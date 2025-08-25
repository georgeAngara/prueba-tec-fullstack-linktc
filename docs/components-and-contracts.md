
# 🧩 Componentes

## Products
- CRUD `/api/v1/products`
- Paginación con `meta.page` y `links`
- `application/vnd.api+json`

## Inventory
- `GET /api/v1/inventories/{product_id}`
- `PATCH /api/v1/inventories/{product_id}`
- `POST /api/v1/inventories/{product_id}/purchase`
- Llama a Products con `X-API-Key`, 3 reintentos, timeout 2s
- Emite evento (log) cuando cambia el inventario

## Ejemplos JSON:API

### Producto (GET)
```json
{
  "data": {
    "type": "products",
    "id": "3e9c...",
    "attributes": {
      "name": "Gorra Azul",
      "description": "Gorra deportiva",
      "price": 15.99,
      "active": true,
      "created_at": "2024-01-01T10:00:00Z"
    },
    "links": { "self": "/api/v1/products/3e9c..." }
  }
}
```

### Error JSON:API
```json
{
  "errors": [
    { "status": "404", "title": "Not Found", "detail": "Product not found", "source": { "pointer": "/data/id" } }
  ]
}
```

### Paginación
```json
{
  "data": [ ... ],
  "links": { "self": "...", "next": "...", "prev": null },
  "meta": { "page": { "number": 1, "size": 10, "total": 23, "pages": 3 } }
}
```
