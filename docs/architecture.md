
# Arquitectura — Microshop JSON:API

## C1 — Contexto
```mermaid
flowchart LR
    user[Usuario Web] -->|HTTP/JSON:API| FE[Frontend Vue 3]
    FE -->|HTTP/JSON:API| Products["MS Products (FastAPI)"]
    FE -->|HTTP/JSON:API| Inventory["MS Inventory (FastAPI)"]
    Inventory -->|"HTTP (X-API-Key)"| Products
    Products -->|SQL| PDB[(PostgreSQL Products)]
    Inventory -->|SQL| IDB[(PostgreSQL Inventory)]
```

## C2 — Contenedores
```mermaid
flowchart TB
    subgraph Browser
      FE[Vue 3 + Axios + Vite]
    end
    subgraph Backend
      P[FastAPI Products] --> PDB[(Postgres Products)]
      I[FastAPI Inventory] --> IDB[(Postgres Inventory)]
      I -->|"httpx (retries/backoff/timeout)"| P
    end
    subgraph Infra
      DC[Docker Compose]
    end
    FE -->|HTTP| P
    FE -->|HTTP| I
```

## C3 — Componentes
```mermaid
flowchart LR
    subgraph Products
      P-R[Routers /api/v1/products] --> P-S[Service Layer]
      P-S --> P-DB[SQLAlchemy Async]
      P-R --> P-JA[JSON:API utils]
      P-R --> P-AU[Auth/CORS/ReqID]
    end
    subgraph Inventory
      I-R[Routers /api/v1/inventories] --> I-S[Service Layer]
      I-S --> I-HTTP[httpx Client]
      I-S --> I-DB[SQLAlchemy Async]
      I-R --> I-LOG[Event Logger]
    end
```

## Secuencia — Purchase
```mermaid
sequenceDiagram
    participant UI as Frontend
    participant INV as Inventory
    participant PROD as Products
    participant IDB as Inventory DB

    UI->>INV: POST /inventories/{id}/purchase { quantity }
    INV->>PROD: GET /products/{id} (X-API-Key)
    PRODx-->>INV: 200 / 404
    INV->>IDB: SELECT stock
    INV->>IDB: UPDATE stock - quantity
    INV-->>UI: 200 (nuevo stock) / 409 / 404 / 503
```

## Decisiones (ADR)
- JSON:API para homogeneidad de payloads y paginación estándar
- Autenticación interna con `X-API-Key`
- Aislamiento de datos: dos Postgres
- Resiliencia: httpx + retries/backoff + timeouts
- Logs JSON + `X-Request-ID`
