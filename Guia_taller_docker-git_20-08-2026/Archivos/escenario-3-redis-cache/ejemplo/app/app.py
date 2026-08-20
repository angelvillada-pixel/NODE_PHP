from flask import Flask, jsonify
import redis
import os
import json
import time

app = Flask(__name__)

r = redis.Redis(
    host=os.getenv('REDIS_HOST', 'redis'),
    port=int(os.getenv('REDIS_PORT', 6379)),
    decode_responses=True
)

@app.route('/health')
def health():
    try:
        r.ping()
        return jsonify({'status': 'ok', 'redis': 'connected'})
    except Exception as e:
        return jsonify({'status': 'error', 'redis': str(e)}), 503

@app.route('/contador')
def contador():
    """Incrementa un contador usando Redis INCR."""
    valor = r.incr('visitas')
    return jsonify({'visitas': valor})

@app.route('/datos')
def datos():
    """Ejemplo de cache-aside: primero busca en Redis, si no hay va al origen."""
    cache_key = 'datos:ejemplo'
    cached = r.get(cache_key)
    if cached:
        data = json.loads(cached)
        data['desde_cache'] = True
        return jsonify(data)
    # Simula consulta lenta al origen
    time.sleep(0.5)
    data = {
        'mensaje': 'Datos frescos del origen',
        'timestamp': time.time(),
        'desde_cache': False
    }
    r.setex(cache_key, 30, json.dumps({k: v for k, v in data.items() if k != 'desde_cache'}))
    return jsonify(data)

@app.route('/cache/limpiar')
def limpiar_cache():
    """Limpia el cache de datos."""
    r.delete('datos:ejemplo')
    return jsonify({'message': 'Cache limpiado'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
