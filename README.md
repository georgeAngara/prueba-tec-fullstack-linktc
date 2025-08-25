<p align="center">
  <img src="https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png" alt="Imagen 1" width="250"/>
  <img src="https://miro.medium.com/v2/resize:fit:720/format:webp/1*HmSrTrFC77lvKTzo3YdD3w.png" alt="Imagen 2" width="150"/>
  <img src="https://cdn.iconscout.com/icon/free/png-512/free-ver-punto-js-icon-svg-png-download-3030285.png?f=webp&w=256" alt="Imagen 3" width="100"/>
</p>

# JSON:API — FastAPI (Microservicios) + Vue 3 + Docker

Este proyetco implementa **dos microservicios** (Productos e Inventario) que siguen **JSON:API**, autenticación por **API Key** entre servicios, **reintentos y timeouts** en comunicación, **logs estructurados**, **versionado v1**, **tests** (pytest / vitest), y **frontend** en Vue 3 que consume la API.

## 📂 Estructura
- `backend/` → Microservicios de productos e inventarios.
- `frontend/` → Aplicación Vue.js para consumir la API.
- `docs/` → Documentación técnica y diagramas.
- `examples.http` → Ejemplos de requests para probar la API (usar con la extensión REST Client en VS Code).

## 📚 Documentación
- [Arquitectura](docs/architecture.md)
- [Componentes y contratos JSON:API](docs/components-and-contracts.md)
- [Guía para desarrolladores](docs/developer-guide.md)
- [Guía de API con ejemplos](docs/api-guide.md)
- [Pruebas](docs/testing.md)
- [Operaciones / Runbook](docs/operations-runbook.md)
- [Roadmap de escalabilidad](docs/scaling-roadmap.md)


## ▶️ Cómo empezar
1. Clona el repositorio y entra en la carpeta del proyecto.
2. Copia .env.example a .env y ajusta claves si quieres:
   ```bash
   cp .env.example .env
   ```
4. Levanta los servicios con Docker Compose:
   ```bash
   docker-compose up --build
   ```
5. Accede a:
   - Backend productos (Swagger) → [http://localhost:8000/docs](http://localhost:8000/docs)
   - Backend inventarios (Swagger) → [http://localhost:8001/docs](http://localhost:8001/docs)
   - Frontend Vue.js → [http://localhost:8080](http://localhost:8080)

## 📦 Servicios

- `products`: CRUD de productos con paginación (JSON:API).
- `inventory`: Cantidad disponible por `product_id`, operación de compra (decremento) y **evento** (log) cuando cambia el inventario. Valida existencia del producto llamando al servicio `products` (con API Key, reintentos y timeouts).
- `frontend`: Vue 3 que lista productos, muestra detalle, consulta inventario y ejecuta compra.

## 📋 Decisiones técnicas

- **DB:** PostgreSQL para `products` e `inventory` por durabilidad y consistencia (escalable, ACID). En Compose se provisionan dos instancias separadas para independencia de fallos.
- **JSON:API:** Respuestas bajo `application/vnd.api+json`: `data`, `type`, `id`, `attributes`, `links`, `meta` (paginación).
- **Auth interna:** Header `X-API-Key`. Cada servicio valida la clave entrante para rutas "internas".
- **Versionado:** Rutas bajo `/api/v1/...`.
- **Logs:** JSON con `python-json-logger`; request id correlacionado (`X-Request-ID`). 
- **Reintentos/timeouts:** `httpx.AsyncClient` con backoff exponencial simple.
- **Swagger/OpenAPI:** auto generado por FastAPI en `/docs` y `/openapi.json`.
- **Pruebas:** pytest + httpx para backend; vitest + Vue Test Utils para frontend.

## 🧪 Pruebas
- **Backend (pytest)**: creación y lectura de producto; endpoint de inventario y comunicación entre servicios (de manera simple). Puedes extender escenarios (404, 503, 409 stock insuficiente).
- **Frontend (vitest)**: ejemplo de prueba; estructura lista para montar tests de componentes y mocks de API.
## 🧱 Escalabilidad futura (ideas)
- API Gateway (e.g., Traefik/Kong) con rate limiting y auth externa.
- Mensajería para eventos (Kafka/RabbitMQ) en lugar de logs.
- Cache de lectura (Redis) para inventario "hot".
- Observabilidad: Prometheus + Grafana, tracing (OpenTelemetry).
- Migraciones con Alembic.

---
> Documentación y ejemplos incluidos para facilitar la colaboración de futuros desarrolladores 🚀
