# API del clima en Python

Base minima para arrancar una API con FastAPI.

## Estado actual

- Proyecto inicial creado
- Endpoint `GET /` disponible con metadata de la API
- Endpoint `GET /health` disponible
- Endpoint `GET /api/v1/weather/current` disponible
- Swagger y ReDoc quedaran habilitados automaticamente por FastAPI

## Requisitos en tu maquina

1. Instalar Python 3.11 o superior.
2. Instalar Git.
3. Instalar Visual Studio Code.
4. Instalar Postman, o usar `http://localhost:8000/docs`.

## Preparacion del entorno

En la carpeta del proyecto:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Si PowerShell bloquea la activacion del entorno virtual:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Ejecutar la app

```powershell
uvicorn main:app --reload
```

Luego abre:

- `http://localhost:8000`
- `http://localhost:8000/docs`
- `http://localhost:8000/redoc`

## Estructura

- `main.py`: punto de entrada para Uvicorn
- `app/main.py`: instancia de FastAPI y registro de routers
- `app/routers/`: rutas HTTP
- `app/services/`: logica de negocio
- `app/clients/`: cliente HTTP hacia Open-Meteo
- `app/schemas/`: modelos Pydantic
- `app/core/`: configuracion

## Ejemplo de consumo

```powershell
http://localhost:8000/api/v1/weather/current
http://localhost:8000/api/v1/weather/current?latitude=-12.0464&longitude=-77.0428
```

## Siguiente paso recomendado

Despues de validar la version inicial de la API, ya podemos ampliar el endpoint con mas datos o agregar tests.
