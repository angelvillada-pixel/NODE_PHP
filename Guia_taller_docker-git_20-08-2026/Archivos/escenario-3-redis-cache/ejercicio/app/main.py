from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
import redis
import psycopg2
import psycopg2.extras
import os
import json
import time

app = FastAPI(title="Ejercicio 3 — FastAPI + Redis + PostgreSQL")

# --- Conexiones ---
def get_redis():
    return redis.Redis(
        host=os.getenv("REDIS_HOST", "redis"),
        port=int(os.getenv("REDIS_PORT", 6379)),
        decode_responses=True
    )

def get_db():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        port=int(os.getenv("DB_PORT", 5432)),
        user=os.getenv("DB_USER", "cacheuser"),
        password=os.getenv("DB_PASSWORD", "cachepassword"),
        database=os.getenv("DB_NAME", "cachedb")
    )

# --- Rate limiting simple con Redis ---
RATE_LIMIT = int(os.getenv("RATE_LIMIT", 60))  # requests per minute

@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    r = get_redis()
    ip = request.client.host
    key = f"rate:{ip}"
    try:
        count = r.incr(key)
        if count == 1:
            r.expire(key, 60)
        if count > RATE_LIMIT:
            return JSONResponse(
                status_code=429,
                content={"error": "Demasiadas solicitudes. Intenta de nuevo en 1 minuto."}
            )
    except Exception:
        pass  # Si Redis no está disponible, no bloqueamos
    return await call_next(request)


# --- Endpoints ---

@app.get("/health")
def health():
    """Verifica conexión con Redis y PostgreSQL."""
    status = {"api": "ok", "redis": "unknown", "database": "unknown"}
    try:
        r = get_redis()
        r.ping()
        status["redis"] = "connected"
    except Exception as e:
        status["redis"] = f"error: {e}"
    try:
        conn = get_db()
        conn.close()
        status["database"] = "connected"
    except Exception as e:
        status["database"] = f"error: {e}"
    return status


@app.get("/contador")
def contador():
    """Incrementa y retorna un contador persistido en Redis."""
    r = get_redis()
    valor = r.incr("contador:global")
    return {"contador": valor}


@app.delete("/contador")
def reset_contador():
    """Reinicia el contador global."""
    r = get_redis()
    r.delete("contador:global")
    return {"message": "Contador reiniciado"}


@app.get("/usuarios")
def listar_usuarios():
    """
    Cache-aside: devuelve usuarios desde Redis si existe cache,
    si no consulta PostgreSQL y almacena en cache por 60 segundos.
    """
    r = get_redis()
    cache_key = "cache:usuarios"
    cached = r.get(cache_key)
    if cached:
        return {"data": json.loads(cached), "desde_cache": True}

    try:
        conn = get_db()
        cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        cur.execute("SELECT * FROM usuarios ORDER BY id")
        rows = [dict(row) for row in cur.fetchall()]
        # Serializar fechas a string
        for row in rows:
            for k, v in row.items():
                if hasattr(v, 'isoformat'):
                    row[k] = v.isoformat()
        conn.close()
        r.setex(cache_key, 60, json.dumps(rows))
        return {"data": rows, "desde_cache": False}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/cache/invalidar")
def invalidar_cache():
    """Invalida el cache de usuarios."""
    r = get_redis()
    deleted = r.delete("cache:usuarios")
    return {"message": "Cache invalidado", "keys_deleted": deleted}
