
# 🛠️ Runbook / Operaciones

## Arranque
- `docker compose up --build`

## Salud
- `/docs` y `/openapi.json`
- Endpoints `/health` (opcional) para probes

## Logs
- `docker compose logs -f products`
- `docker compose logs -f inventory`

## Copias de seguridad
- `pg_dump` de volúmenes `products-db` e `inventory-db`

## Incidentes
- Caída de Products -> Inventory responde 503
- Stock insuficiente -> 409
- DB down -> 500 + alerta
