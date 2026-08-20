# Ejercicio 1 — WordPress + MariaDB + phpMyAdmin

## Descripción
Stack WordPress completo con MariaDB (en lugar de MySQL), phpMyAdmin para administración
y variables de entorno en archivo `.env`.

## Cómo levantar el stack

```bash
# 1. Copiar variables de entorno
cp .env.example .env   # (o editar .env directamente)

# 2. Levantar servicios
docker-compose up -d

# 3. Acceder
#    WordPress:   http://localhost:8080
#    phpMyAdmin:  http://localhost:8081
```

## Detener
```bash
docker-compose down
docker-compose down -v   # elimina también los volúmenes
```

## Servicios
| Servicio | Puerto | Imagen |
|---|---|---|
| WordPress | 8080 | wordpress:latest |
| MariaDB | interno | mariadb:10.11 |
| phpMyAdmin | 8081 | phpmyadmin/phpmyadmin:latest |

## Volúmenes
- `mi_wordpress_data` — datos de MariaDB
- `wp_data` — archivos de WordPress

## Red
- `mi_red_wordpress` (bridge)
