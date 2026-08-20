# Ejercicio 2 — API REST Node.js + PostgreSQL

## Descripción
API CRUD completa construida con Express.js y PostgreSQL, con pgAdmin para gestión visual de la base de datos.

## Servicios

| Servicio | Imagen | Puerto |
|----------|--------|--------|
| db | postgres:15-alpine | 5432 |
| api | node:18-alpine (build) | 3000 |
| pgadmin | dpage/pgadmin4:latest | 5050 |

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | /health | Estado de la API y conexión DB |
| GET | /usuarios | Lista todos los usuarios |
| GET | /usuarios/:id | Obtiene un usuario por ID |
| POST | /usuarios | Crea un nuevo usuario |
| PUT | /usuarios/:id | Actualiza un usuario existente |
| DELETE | /usuarios/:id | Elimina un usuario |

## Uso rápido

```bash
# Levantar todos los servicios
make start

# Verificar salud
make test
# o manualmente:
curl http://localhost:3000/health

# Crear usuario
curl -X POST http://localhost:3000/usuarios \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Ana Lopez","email":"ana@ejemplo.com"}'

# Actualizar usuario
curl -X PUT http://localhost:3000/usuarios/1 \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Ana Maria Lopez"}'

# Eliminar usuario
curl -X DELETE http://localhost:3000/usuarios/3

# Apagar y limpiar
make clean
```

## Variables de entorno (.env)

```
DB_HOST=db
DB_PORT=5432
DB_USER=apiuser
DB_PASSWORD=apipassword123
DB_NAME=apidb
PORT=3000
PGADMIN_EMAIL=admin@sena.edu.co
PGADMIN_PASSWORD=admin123
```

## Acceso a pgAdmin
- URL: http://localhost:5050
- Email: admin@sena.edu.co
- Password: admin123

Al conectar un servidor en pgAdmin usar host `db`, puerto `5432` y las credenciales del .env.

## Estructura

```
ejercicio/
├── src/
│   ├── server.js        # API Express con CRUD completo
│   └── package.json
├── init-scripts/
│   └── 01-init.sql      # Schema y datos iniciales
├── .env
├── Dockerfile
├── docker-compose.yml
├── Makefile
└── README.md
```
