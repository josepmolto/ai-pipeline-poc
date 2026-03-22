# AI Pipeline POC

API sencilla en FastAPI para generar ideas absurdas y su critica a partir de un tema.

## Requisitos

- Docker

## Configuracion

1. Crea tu archivo de entorno a partir del ejemplo:

```powershell
Copy-Item .env.example .env
```

2. Rellena las variables necesarias en `.env`:

```env
LLM_BASE_URL=https://tu-proveedor/v1
LLM_API_KEY=
LLM_MODEL=tu_modelo
LLM_TIMEOUT_SECONDS=30
```

Notas:

- `LLM_BASE_URL` debe apuntar a un endpoint compatible con Chat Completions.
- `LLM_MODEL` es obligatorio.
- `LLM_API_KEY` puede ir vacia si tu proveedor no la necesita.

## Construir la imagen

Desde la raiz del proyecto:

```powershell
docker build -t ai-pipeline-poc .
```

## Arrancar la API con Docker

Ejecuta el contenedor cargando las variables desde `.env`:

```powershell
docker run --rm -p 8000:8000 --env-file .env ai-pipeline-poc
```

La API quedara disponible en:

```text
http://127.0.0.1:8000
```

El contenedor arranca la aplicacion con este comando:

```text
uvicorn api:app --host 0.0.0.0 --port 8000
```

## Endpoints utiles

- `GET /health`
- `POST /ideas`

Documentacion interactiva:

```text
http://127.0.0.1:8000/docs
```

## Prueba rapida

Comprobar salud:

```powershell
Invoke-RestMethod -Method Get http://127.0.0.1:8000/health
```

Probar generacion de idea:

```powershell
Invoke-RestMethod -Method Post `
  -Uri http://127.0.0.1:8000/ideas `
  -ContentType "application/json" `
  -Body '{"topic":"bicicletas"}'
```

## Alternativa sin .env

Si prefieres pasar las variables directamente al ejecutar el contenedor:

```powershell
docker run --rm -p 8000:8000 `
  -e LLM_BASE_URL=https://tu-proveedor/v1 `
  -e LLM_API_KEY=tu_api_key `
  -e LLM_MODEL=tu_modelo `
  -e LLM_TIMEOUT_SECONDS=30 `
  ai-pipeline-poc
```
