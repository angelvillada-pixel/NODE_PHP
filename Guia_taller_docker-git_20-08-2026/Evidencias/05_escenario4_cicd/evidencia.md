# Evidencia 5 - Escenario 4: CI/CD GitHub Actions

**Fecha:** 20/08/2026
**Aprendiz:** Angel Villada | Ficha 3229209

## Lo que se realizo
- Ejemplo: workflow Node.js -> DockerHub
- Ejercicio: FastAPI con multi-stage Dockerfile
- Pipeline CI/CD:
  1. Ejecuta tests con pytest
  2. Build solo si los tests pasan
  3. Push a DockerHub Y GitHub Container Registry
  4. Tags semanticos automaticos
  5. Scan de vulnerabilidades con Trivy
- docker-compose.prod.yml con imagen publicada
