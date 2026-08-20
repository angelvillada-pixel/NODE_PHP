# Comandos Docker Útiles — Cheatsheet

## Levantar servicios
```bash
docker-compose up -d
docker-compose up --build -d
```

## Ver estado
```bash
docker-compose ps
docker-compose logs -f [servicio]
```

## Gestión
```bash
docker-compose stop
docker-compose down
docker-compose down -v   # elimina volúmenes
```

## Inspección
```bash
docker-compose exec [servicio] sh
docker-compose exec db psql -U postgres
docker-compose exec redis redis-cli
```

## Limpieza
```bash
docker system prune -f
docker volume prune -f
docker-compose down --rmi all -v
```
