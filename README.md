
<div align="center">

  <img
    src="assets/nexus-banner.svg"
    alt="NEXUS AI — Animated Neural Intelligence System"
    width="100%"
  />

</div>
# ◈ N E X U S  AI

### NEXT-GENERATION EXTENSIBLE UNIFIED SMART ASSISTANT

**Your intelligence. Your control. Your future.**

![Version](https://img.shields.io/badge/VERSION-1.0.0--rc.1-62f5e3?style=for-the-badge)
[![License](https://img.shields.io/badge/LICENSE-MIT-62f5e3?style=for-the-badge)](LICENSE)
![Status](https://img.shields.io/badge/STATUS-RELEASE_CANDIDATE-orange?style=for-the-badge)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-LOCAL_AI-111827?style=for-the-badge)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)

```text
░▒▓████████████████████████████████▓▒░
       N E X U S  / /  V I S I O N
       NEURAL INTELLIGENCE SYSTEM
       BUILD 1.0.0-RC.1
░▒▓████████████████████████████████▓▒░
```

[Visión](#-visión) •
[Características](#-características) •
[Arquitectura](#-arquitectura) •
[Instalación](#-instalación) •
[API](#-api) •
[Licencia](#-licencia)

</div>

---

## ◈ Visión

**NEXUS AI** es un asistente de inteligencia artificial de código abierto diseñado bajo una filosofía Local First.

Combina modelos de lenguaje ejecutados mediante Ollama, una arquitectura modular y una interfaz neuronal futurista con animaciones interactivas de píxeles.

### Problema que resuelve

Reduce la dependencia de plataformas de inteligencia artificial alojadas en la nube mediante una alternativa conversacional local, extensible y personalizable.

### Principios del proyecto

- Inteligencia artificial local.
- Control de los datos por parte del usuario.
- Independencia de APIs comerciales.
- Arquitectura modular.
- Experimentación tecnológica.
- Desarrollo de código abierto.

> NEXUS AI 1.0.0-rc.1 es una versión candidata a lanzamiento. No representa todavía una versión estable certificada.

---

## ◈ Características

| Módulo | Descripción | Estado |
|---|---|---|
| NEXUS Core | Motor conversacional | Implementado |
| NEXUS Vision | Interfaz React y TypeScript | Implementado |
| Pixel Engine | Partículas interactivas mediante Canvas | Implementado |
| Neural Interface | Núcleo visual animado | Implementado |
| AI Engine | Integración con Ollama | Implementado |
| Model Manager | Selección de modelos instalados | Implementado |
| Memory Lite | Historial local de conversaciones | Implementado |
| Data Export | Exportación de sesiones JSON | Implementado |
| System Monitor | Indicadores de conexión | Implementado |
| Voice Engine | Reconocimiento y síntesis de voz | Planificado |
| Autonomous Agents | Agentes con herramientas autorizadas | Planificado |
| Guardian | Autenticación y auditoría | Planificado |

La implementación del código no implica que todas las funcionalidades hayan superado pruebas integrales.

---

## ◈ Arquitectura

NEXUS AI utiliza un backend modular y una interfaz web independiente.

```mermaid
flowchart TD
    USER["USER / OPERATOR"]
    UI["NEXUS VISION<br/>React + TypeScript"]
    PIXEL["PIXEL ENGINE<br/>Canvas + CSS"]
    MEMORY["MEMORY LITE<br/>LocalStorage"]
    API["NEXUS CORE<br/>FastAPI"]
    OLLAMA["AI ENGINE<br/>Ollama"]
    MODEL["LOCAL LANGUAGE MODEL"]

    USER --> UI
    UI --> PIXEL
    UI --> MEMORY
    UI <-->|REST API| API
    API <-->|HTTP| OLLAMA
    OLLAMA <--> MODEL

    classDef nexus fill:#081521,stroke:#62f5e3,color:#62f5e3
    class USER,UI,PIXEL,MEMORY,API,OLLAMA,MODEL nexus
```

### Flujo conversacional

```mermaid
sequenceDiagram
    participant U as Usuario
    participant V as NEXUS Vision
    participant C as NEXUS Core
    participant O as Ollama

    U->>V: Enviar mensaje
    V->>C: POST /api/v1/chat
    C->>O: Solicitud de inferencia
    O-->>C: Respuesta del modelo
    C-->>V: Respuesta JSON
    V-->>U: Mostrar conversación
```

---

## ◈ Technology Stack

| Capa | Tecnología |
|---|---|
| Backend | Python + FastAPI |
| Frontend | React + TypeScript |
| Herramienta de compilación | Vite |
| Interfaz visual | CSS3 |
| Motor gráfico | HTML5 Canvas |
| Inferencia | Ollama |
| Modelo predeterminado | Llama 3.2 |
| Historial local | LocalStorage |
| Comunicación | REST API + JSON |
| Pruebas | Pytest |
| Integración continua | GitHub Actions |
| Versionamiento | Git |
| Licencia | MIT |

---

## ◈ Estructura del proyecto

```text
NEXUS-AI/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── assets/
│   └── nexus-banner.png
│
├── frontend/
│   ├── src/
│   │   ├── main.tsx
│   │   └── style.css
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
│
├── tests/
│   └── test_api.py
│
├── .env.example
├── .gitignore
├── CHANGELOG.md
├── LICENSE
├── SECURITY.md
├── README.md
├── requirements.txt
├── start.ps1
└── start.sh
```

---

## ◈ Instalación

### Requisitos

- Python 3.12 recomendado.
- Node.js 22 recomendado.
- npm.
- Git.
- Ollama.
- Memoria RAM suficiente para el modelo seleccionado.
- Conexión a Internet para descargar dependencias y modelos.

### 01 — Clonar el repositorio

```bash
git clone https://github.com/AlexArlyVentura10/NEXUS-AI.git
cd NEXUS-AI
```

### 02 — Preparar el motor de inteligencia artificial

Instala Ollama desde su página oficial:

https://ollama.com/download

Descarga el modelo:

```bash
ollama pull llama3.2
ollama list
```

Si Ollama no se está ejecutando:

```bash
ollama serve
```

### 03 — Inicio rápido en Windows

Desde PowerShell, en la raíz del proyecto:

```powershell
.\start.ps1
```

### 04 — Inicio rápido en Linux o macOS

```bash
bash start.sh
```

Una vez compilado el frontend e iniciado el servidor, accede a:

http://127.0.0.1:8000

---

## ◈ Instalación manual

### Backend — Windows

```powershell
python -m venv .venv

.\.venv\Scripts\python.exe -m pip install -r requirements.txt

.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### Backend — Linux y macOS

```bash
python3 -m venv .venv

.venv/bin/python -m pip install -r requirements.txt

.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### Frontend

Abre una segunda terminal:

```bash
cd frontend
npm install
npm run dev
```

### Servicios disponibles

| Servicio | Dirección |
|---|---|
| Frontend de desarrollo | http://localhost:5173 |
| Backend | http://127.0.0.1:8000 |
| Swagger API | http://127.0.0.1:8000/docs |
| Ollama | http://127.0.0.1:11434 |
| Frontend compilado | http://127.0.0.1:8000 |

---

## ◈ Configuración

El backend admite las siguientes variables de entorno:

| Variable | Valor predeterminado |
|---|---|
| OLLAMA_URL | http://127.0.0.1:11434 |
| OLLAMA_MODEL | llama3.2 |

Ejemplo en PowerShell:

```powershell
$env:OLLAMA_URL = "http://127.0.0.1:11434"
$env:OLLAMA_MODEL = "llama3.2"
```

Ejemplo en Linux o macOS:

```bash
export OLLAMA_URL=http://127.0.0.1:11434
export OLLAMA_MODEL=llama3.2
```

El archivo `.env.example` funciona como referencia de configuración. Su contenido no se carga automáticamente.

---

## ◈ API

NEXUS Core proporciona una API REST para interactuar con los servicios de inteligencia artificial.

### Endpoints disponibles

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /health | Estado del backend |
| GET | /api/v1/models | Modelos disponibles en Ollama |
| POST | /api/v1/chat | Generación de respuestas |
| GET | /docs | Documentación interactiva |

### Ejemplo de solicitud

```json
{
  "message": "Hola NEXUS, explica la computación cuántica.",
  "model": "llama3.2",
  "history": []
}
```

### Ejemplo ilustrativo de respuesta

```json
{
  "reply": "La computación cuántica utiliza principios de la mecánica cuántica para procesar información."
}
```

### Prueba mediante cURL

```bash
curl -X POST http://127.0.0.1:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hola NEXUS","model":"llama3.2","history":[]}'
```

### Consideraciones técnicas

- El historial admite hasta 40 mensajes.
- Los roles admitidos son `user` y `assistant`.
- Las respuestas se entregan sin streaming.
- HTTP 422 indica errores de validación.
- HTTP 502 indica problemas de comunicación o respuesta del proveedor Ollama.

---

## ◈ Neural System Matrix

```text
╔══════════════════════════════════════════╗
║         NEXUS SYSTEM // RC.1             ║
╠══════════════════════════════════════════╣
║ CORE ENGINE      [████████] IMPLEMENTED  ║
║ PIXEL ENGINE     [████████] IMPLEMENTED  ║
║ LOCAL AI         [████████] IMPLEMENTED  ║
║ MEMORY LITE      [████████] IMPLEMENTED  ║
║ GRAPHICAL UI     [████████] IMPLEMENTED  ║
║ SEMANTIC MEMORY  [░░░░░░░░] PLANNED      ║
║ VOICE ENGINE     [░░░░░░░░] PLANNED      ║
║ AI AGENTS        [░░░░░░░░] PLANNED      ║
║ GUARDIAN         [░░░░░░░░] PLANNED      ║
╚══════════════════════════════════════════╝
```

La matriz representa el estado de implementación, no porcentajes de rendimiento ni certificaciones de calidad.

---

## ◈ Compilación

Para generar una versión compilada del frontend:

```bash
cd frontend
npm install
npm run build
```

Después, regresa a la raíz e inicia FastAPI utilizando el entorno virtual.

El backend servirá los archivos compilados de `frontend/dist` cuando estén disponibles.

---

## ◈ Calidad y pruebas

Ejecuta las pruebas del backend:

```bash
python -m pytest -q
```

Verifica también la compilación del frontend:

```bash
cd frontend
npm run build
```

### Estado de validación

- [x] Código fuente backend implementado.
- [x] Seis pruebas iniciales del backend superadas con Ollama simulado.
- [x] Código fuente frontend implementado.
- [x] Configuración de GitHub Actions.
- [x] Documentación técnica.
- [x] Licencia MIT incorporada.
- [ ] Compilación definitiva del frontend verificada.
- [ ] Inferencia real con Ollama verificada.
- [ ] Pruebas integrales en navegador.
- [ ] Validación multiplataforma.
- [ ] Publicación de versión estable.

Para mejorar la reproducibilidad, se recomienda generar y versionar `frontend/package-lock.json` y utilizar `npm ci` en la integración continua.

---

## ◈ Seguridad y privacidad

NEXUS AI está diseñado inicialmente para entornos locales.

- No exponer el servidor directamente a Internet.
- No almacenar contraseñas ni información confidencial en las conversaciones.
- El historial utiliza LocalStorage y no está cifrado por la aplicación.
- La privacidad depende del servidor y del modelo utilizado.
- La versión actual no implementa autenticación ni límites de frecuencia.
- El sistema no ejecuta automáticamente comandos generados por el modelo.

Consulta [SECURITY.md](SECURITY.md) para obtener más información.

---

## ◈ Solución de problemas

### Ollama no responde

Comprueba que el servicio esté iniciado:

```bash
ollama list
```

### No aparecen modelos

Instala un modelo compatible:

```bash
ollama pull llama3.2
```

Actualiza la conexión desde la interfaz.

### El frontend no inicia

```bash
cd frontend
npm install
npm run dev
```

Comprueba que Node.js y npm estén correctamente instalados.

### Error HTTP 502

Verifica la disponibilidad de Ollama, el modelo seleccionado y la configuración de `OLLAMA_URL`.

---

## ◈ Roadmap

```mermaid
flowchart LR
    A["GENESIS"] --> B["VISION"]
    B --> C["MEMORY"]
    C --> D["VOICE"]
    D --> E["AGENTS"]
    E --> F["GUARDIAN"]
    F --> G["STABLE RELEASE"]

    classDef done fill:#123b3c,stroke:#62f5e3,color:#ffffff
    classDef future fill:#111827,stroke:#64748b,color:#ffffff

    class A,B done
    class C,D,E,F,G future
```

| Fase | Objetivo | Estado |
|---|---|---|
| Genesis | Motor y API | Implementado |
| Vision | Interfaz neuronal | Implementado |
| Validation | Pruebas integrales | Pendiente |
| Memory | Memoria semántica | Futuro |
| Voice | Interacción por voz | Futuro |
| Agents | Agentes inteligentes | Futuro |
| Guardian | Seguridad avanzada | Futuro |
| Stable | Lanzamiento estable | Futuro |

---

## ◈ Contribuciones

Las contribuciones son bienvenidas.

1. Realiza un fork del repositorio.
2. Crea una rama de desarrollo.
3. Implementa tus mejoras.
4. Ejecuta las pruebas correspondientes.
5. Envía un pull request con una descripción de los cambios.

```bash
git checkout -b feature/nueva-funcionalidad

git add .

git commit -m "feat: add new functionality"

git push origin feature/nueva-funcionalidad
```

Para reportar errores o proponer mejoras:

[GitHub Issues](https://github.com/AlexArlyVentura10/NEXUS-AI/issues)

Para consultar el historial de versiones:

[CHANGELOG.md](CHANGELOG.md)

---

## ◈ Autor

<div align="center">

### ALEX ARLY VENTURA PURIHUAMAN

**NEXUS AI — Project Creator**

Artificial Intelligence · Software Development · Open Source

[![GitHub](https://img.shields.io/badge/GitHub-AlexArlyVentura10-181717?style=for-the-badge&logo=github)](https://github.com/AlexArlyVentura10)

</div>

---

## ◈ Licencia

NEXUS AI se distribuye bajo la **licencia MIT**.

Copyright © 2026 Alex Arly Ventura Purihuaman.

Se permite utilizar, modificar y distribuir el software de acuerdo con las condiciones establecidas en la licencia.

Consulta el archivo [LICENSE](LICENSE) para conocer los términos completos.

Los modelos de inteligencia artificial y las dependencias de terceros conservan sus respectivas licencias.

---

<div align="center">

## ◈ N E X U S  AI

```text
░▒▓██████████████████████████████▓▒░

       INTELLIGENCE WITHOUT LIMITS
         TECHNOLOGY WITH PURPOSE

░▒▓██████████████████████████████▓▒░
```

**YOUR INTELLIGENCE. YOUR CONTROL. YOUR FUTURE.**

![Open Source](https://img.shields.io/badge/OPEN_SOURCE-MIT-62f5e3?style=for-the-badge)
![Local First](https://img.shields.io/badge/LOCAL-FIRST-111827?style=for-the-badge)
![Made in Peru](https://img.shields.io/badge/MADE_IN-PERU-D91023?style=for-the-badge)

[![Stars](https://img.shields.io/github/stars/AlexArlyVentura10/NEXUS-AI?style=for-the-badge&color=62f5e3)](https://github.com/AlexArlyVentura10/NEXUS-AI/stargazers)
[![Forks](https://img.shields.io/github/forks/AlexArlyVentura10/NEXUS-AI?style=for-the-badge&color=62f5e3)](https://github.com/AlexArlyVentura10/NEXUS-AI/forks)

`NEXUS CORE // END OF TRANSMISSION`

</div>
