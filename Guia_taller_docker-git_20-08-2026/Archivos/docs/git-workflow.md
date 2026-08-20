# Guía de Workflow Git — Taller Docker+Git

## Estrategia de ramas
| Rama | Propósito |
|---|---|
| `main` | Documentación general, README, guías |
| `escenario-1-wordpress` | Desarrollo del Escenario 1 |
| `escenario-2-api-node` | Desarrollo del Escenario 2 |
| `escenario-3-redis` | Desarrollo del Escenario 3 |
| `escenario-4-cicd` | Desarrollo del Escenario 4 |

## Flujo por escenario
```bash
# 1. Crear rama
git checkout -b escenario-1-wordpress

# 2. Trabajar y hacer commits frecuentes
git add .
git commit -m "feat: agrega docker-compose para WordPress + MySQL"

# 3. Subir rama
git push origin escenario-1-wordpress

# 4. Merge a main
git checkout main
git merge escenario-1-wordpress
```

## Convención de commits
- `feat:` nueva funcionalidad
- `fix:` corrección de bug
- `docs:` documentación
- `chore:` mantenimiento
