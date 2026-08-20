# Evidencia 4 - Escenario 3: App con Cache Redis

**Fecha:** 20/08/2026
**Aprendiz:** Angel Villada | Ficha 3229209

## Lo que se realizo
- Ejemplo: Flask + Redis como cache
- Ejercicio: FastAPI + Redis + PostgreSQL
- Patron cache-aside implementado
- Contador de visitas por IP con Redis INCR
- Redis Commander como UI web
- docker-compose.override.yml para desarrollo
- Healthchecks en todos los servicios

## Endpoints
- GET / - estado del servicio
- GET /health
- GET /contador - contador por IP
- GET /usuarios - con cache Redis
- GET /cache/estadisticas
