# Evidencia 2 - Escenario 1: WordPress + MariaDB + phpMyAdmin

**Fecha:** 20/08/2026
**Aprendiz:** Angel Villada | Ficha 3229209

## Lo que se realizo
- Se creo docker-compose.yml con MariaDB 10.11 (en lugar de MySQL)
- Se agrego phpMyAdmin en el puerto 8081
- Se uso archivo .env para las variables de entorno
- Se creo volumen nombrado mi_wordpress_data
- Se configuro red mi_red_wordpress

## Archivos creados
- ejemplo/docker-compose.yml (con MySQL)
- ejercicio/.env
- ejercicio/docker-compose.yml (con MariaDB + phpMyAdmin)
- ejercicio/README.md

## Comandos ejecutados
`ash
git checkout -b escenario-1-wordpress
git add .
git commit -m 'feat: agrega escenario 1 wordpress'
git push origin escenario-1-wordpress
`ash
