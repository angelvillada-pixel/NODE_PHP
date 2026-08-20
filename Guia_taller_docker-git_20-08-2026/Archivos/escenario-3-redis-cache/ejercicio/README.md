# Ejercicio 3 — FastAPI + Redis + PostgreSQL con Cache-Aside

## Descripcion
API con patron cache-aside usando Redis para cachear consultas a PostgreSQL, rate limiting por IP, e interfaz visual con Redis Commander.

## Servicios

| Servicio | Imagen | Puerto |
|----------|--------|--------|
| redis | redis:7-alpine | 6379 (interno) |
| db | postgres:15-alpine | 5432 (interno) |
| api | python:3.11-slim (build) | 8000 |
| redis-commander | rediscommander | 8082 |

## Endpoints

| Metodo | Ruta | Descripcion |
|--------|------|-------------|
| GET | /health | Estado de Redis y PostgreSQL |
| GET | /contador | Incrementa contador en Redis |
| DELETE | /contador | Reinicia el contador |
| GET | /usuarios | Lista usuarios (cache-aside, 60s TTL) |
| POST | /cache/invalidar | Invalida cache de usuarios |
| GET | /docs | Documentacion automatica Swagger UI |

## Uso rapido

```bash
# Produccion
docker-compose up --build -d

# Desarrollo (con hot-reload y puertos expuestos)
docker-compose up --build -d

# Verificar
curl http://localhost:8000/health

# Probar contador
curl http://localhost:8000/contador
curl http://localhost:8000/contador

# Probar cache
curl http://localhost:8000/usuarios    # desde_cache: false
curl http://localhost:8000/usuarios    # desde_cache: true

# Invalidar cache
curl -X POST http://localhost:8000/cache/invalidar

# Apagar
docker-compose down -v
```

## Accesos
- API Swagger UI: http://localhost:8000/docs
- Redis Commander: http://localhost:8082

## Patron Cache-Aside
1. La app consulta Redis primero
2. Si hay datos en cache, los retorna directamente (rapido)
3. Si no hay cache, consulta PostgreSQL
4. Almacena el resultado en Redis con TTL de 60 segundos
5. Retorna los datos al cliente

## Rate Limiting
- 60 requests por minuto por IP (configurable via RATE_LIMIT)
- En desarrollo se sube a 1000 requests/minuto via docker-compose.override.yml
- Responde HTTP 429 cuando se supera el limite
