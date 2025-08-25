
# 🧑‍💻 Guía Técnica para Desarrolladores

## Stack
- FastAPI 0.110+ (Python 3.11)
- SQLAlchemy Async
- httpx
- Vue 3 + Vite + Axios
- Docker Compose
- pytest, vitest

## Entornos
- `.env` con claves y URLs internas
- Prefijo `/api/v1` (versionado)

## Estructura sugerida
```
backend/
  common/
  products/
    app/ (routers, models, schemas, db, main)
  inventory/
    app/
frontend/
  src/
docs/
```

## Estándares
- **JSON:API**: `type`, `id`, `attributes`, `links`, `meta`
- **Errores**: `errors[]` con `status`, `title`, `detail`
- **Content-Type**: `application/vnd.api+json` (respuestas)

## Logging
- Estructurado en JSON
- Middleware `X-Request-ID`

## Seguridad
- `X-API-Key` entre servicios (rotación)
- CORS restringido en prod
- Sin datos sensibles en logs

## Retries & Timeouts
- httpx con backoff exponencial (0.2s, 0.4s, 0.8s) y timeout 2s
