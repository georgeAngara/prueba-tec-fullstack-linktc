
# 📖 Guía de API

Variables:
- `HOST_PRODUCTS=http://localhost:8001/api/v1`
- `HOST_INVENTORY=http://localhost:8002/api/v1`

## curl
```bash
# Crear producto
curl -s -X POST "$HOST_PRODUCTS/products" -H "Content-Type: application/json" -H "Accept: application/vnd.api+json"   -d '{ "name":"Gorra Azul", "description":"Gorra deportiva", "price":15.99, "active":true }' | jq .

# Listar
curl -s "$HOST_PRODUCTS/products?page_number=1&page_size=5" -H "Accept: application/vnd.api+json" | jq .

# Obtener inventario
curl -s "$HOST_INVENTORY/inventories/<id>" -H "Accept: application/vnd.api+json" | jq .

# Set inventario
curl -s -X PATCH "$HOST_INVENTORY/inventories/<id>" -H "Content-Type: application/json" -H "Accept: application/vnd.api+json"   -d '{ "quantity": 12 }' | jq .

# Compra
curl -s -X POST "$HOST_INVENTORY/inventories/<id>/purchase" -H "Content-Type: application/json" -H "Accept: application/vnd.api+json"   -d '{ "quantity": 2 }' | jq .
```
