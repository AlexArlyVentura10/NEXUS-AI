<div align="center">
<img src="assets/nexus-banner.png" alt="NEXUS AI pixel technology banner" width="100%" />

# NEXUS AI // VISION

**Your intelligence. Your control. Your future.**

![Version](https://img.shields.io/badge/VISION-1.0.0--rc.1-62f5e3?style=for-the-badge)
![React](https://img.shields.io/badge/React-19-087ea4?style=for-the-badge&logo=react)
![TypeScript](https://img.shields.io/badge/TypeScript-5-3178c6?style=for-the-badge&logo=typescript)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-111827?style=for-the-badge)

` ░▒▓ NEURAL INTERFACE / BUILD RC1 ▓▒░ `

[Arquitectura](#arquitectura) · [Instalación](#instalación) · [API](#api) · [Calidad](#calidad) · [Seguridad](#seguridad)
</div>

## Visión

**Release candidate 1.0.0-rc.1:** entrega consolidada para uso local, no versión estable certificada.

Asistente conversacional local con interfaz futurista, partículas de píxeles sensibles al cursor, núcleo animado, selección de modelos instalados y sesiones persistentes en el navegador. No requiere una API comercial para modelos locales.

| Módulo | Estado |
|---|---|
| Genesis / API | Implementado; pruebas con proveedor simulado |
| Vision / React UI | Código implementado; compilación pendiente de verificar |
| Pixel Engine / Canvas | Código implementado |
| Neural Chat / Ollama | Integración implementada; inferencia real pendiente de verificar |
| Memory / sesiones locales | Código implementado; no es memoria semántica |
| Voice / Agents / Guardian | Planificado |

## Arquitectura

```mermaid
flowchart LR
    U[Operador] --> R[React + TypeScript]
    R --> C[Canvas + CSS]
    R --> L[LocalStorage]
    R -->|Proxy Vite| F[FastAPI]
    F -->|HTTP| O[Ollama]
    O --> M[Modelo local]
```

## Instalación

Requisitos: Python 3.12, Node.js 22, npm, Git y [Ollama](https://ollama.com/download). La RAM necesaria depende del modelo. Se requiere Internet para descargar dependencias y modelos.

### 1. Motor IA

```sh
ollama pull llama3.2
ollama list
```

Si Ollama no está iniciado, ejecuta `ollama serve` en otra terminal.

### 2. Backend (desde la raíz)

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Linux/macOS:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### 3. Frontend (otra terminal)

```sh
cd frontend
npm install
npm run dev
```

Abre http://localhost:5173 (o la URL que indique Vite). Selecciona un modelo y envía un mensaje. Si no aparecen modelos, pulsa Actualizar conexión. La API interactiva está en http://127.0.0.1:8000/docs.

Configuración opcional: `OLLAMA_URL` y `OLLAMA_MODEL` son variables de entorno del proceso backend. `.env.example` es una referencia; no se carga automáticamente. El selector de la UI usa los modelos devueltos por Ollama.

## Ejecución unificada

Después de instalar las dependencias, ejecuta `npm run build` dentro de `frontend`, vuelve a la raíz e inicia Uvicorn. FastAPI servirá la interfaz compilada en http://127.0.0.1:8000/. También puedes usar los scripts `start.ps1` o `start.sh` desde la raíz.

El historial permite exportar cada conversación a JSON y solicita confirmación antes de eliminarla.

## API

| Método | Ruta | Propósito |
|---|---|---|
| GET | `/health` | Estado de FastAPI |
| GET | `/api/v1/models` | Modelos instalados en Ollama |
| POST | `/api/v1/chat` | Respuesta conversacional |

```json
{"message":"Hola NEXUS", "model":"llama3.2", "history":[]}
```

Respuesta: `{"reply":"..."}`. Historial opcional: hasta 40 mensajes con `role` (`user` o `assistant`) y `content`. Las respuestas no se transmiten por streaming. HTTP 422 indica validación; 502 indica fallo del proveedor.

## Calidad

```sh
python -m pytest -q
cd frontend
npm install
npm run build
```

Seis pruebas backend superadas en el entorno de entrega, con Ollama simulado. La instalación npm falló por DNS del entorno; no se verificaron compilación, navegador ni inferencia real. GitHub Actions ejecutará pruebas y compilación al publicar. No se incluye lockfile: genera y confirma `frontend/package-lock.json` tras instalar y cambia CI a `npm ci` para reproducibilidad.

## Seguridad

Uso local exclusivamente: no exponer a Internet ni a redes no confiables. No hay autenticación, cifrado del historial ni límites de frecuencia. El historial se guarda en localStorage y puede borrarse por sesión o limpiando datos del sitio. La privacidad depende del servidor Ollama y del modelo elegidos; usa modelos locales si deseas inferencia local. No introduzcas secretos en conversaciones. No se ejecutan comandos generados por el modelo.

## Roadmap

- [x] Genesis: API base
- [x] Vision: código de interfaz y conexión
- [ ] Validación integral de Vision
- [ ] Memory: almacenamiento y búsqueda semántica
- [ ] Voice: entrada y salida de audio
- [ ] Agents: herramientas con autorización
- [ ] Guardian: autenticación y auditoría

## Publicación y contribuciones

Crea un repositorio vacío en GitHub y ejecuta desde la raíz:

```sh
git init
git add .
git commit -m "feat: launch NEXUS AI Vision 1.0.0-rc.1"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/nexus-ai.git
git push -u origin main
```

Para contribuir, crea una rama, ejecuta pruebas y abre un pull request con descripción y evidencia de validación. Licencia MIT propuesta, pendiente de aprobación del titular; no se incluye licencia definitiva ni se conceden permisos de reutilización explícitos en esta entrega.

<div align="center">

` ░▒▓ NEXUS CORE // END OF TRANSMISSION ▓▒░ `

</div>
