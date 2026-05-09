# Curso de FastAPI

> 🎓 Material del curso de Udemy: **[FastAPI Completo](https://www.udemy.com/course/fastapi-completo/)**

Repositorio con todo el material visto durante el curso de **FastAPI**. Cada carpeta numerada (`01_…` a `10_…`) es un módulo independiente que cubre un tema, con scripts de ejemplo listos para ejecutar y modificar.

> El código está pensado para aprender: léelo, rómpelo, modifícalo y vuelve a correrlo. Esa es la mejor forma de fijar los conceptos.

---

## Requisitos previos

- **Python 3.10+** (se usan `match`, `X | None`, `list[...]`, etc.).
- **pip** y **venv** disponibles.
- Un editor con soporte para Python (recomendado: VS Code con la extensión de Python).
- Conocimientos básicos de Python: funciones, clases, tipado y `async`/`await`.

---

## Puesta en marcha

Clona el repositorio y entra a la carpeta:

```powershell
git clone <url-del-repo> curso-fastapi
cd curso-fastapi
```

Crea y activa un entorno virtual:

```powershell
# Windows (PowerShell)
python -m venv venv
./venv/Scripts/Activate.ps1

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

Instala las dependencias:

```powershell
pip install -r requirements.txt
```

---

## Cómo ejecutar los ejemplos

Casi todos los archivos `.py` definen su propia instancia `app = FastAPI()` y se pueden levantar directamente con el servidor de desarrollo. Desde la carpeta del módulo:

```powershell
fastapi dev <archivo>.py
# o, alternativamente:
uvicorn <archivo>:app --reload
```

Una vez corriendo, abre en el navegador:

- API: <http://127.0.0.1:8000>
- Documentación interactiva (Swagger UI): <http://127.0.0.1:8000/docs>
- Documentación alternativa (ReDoc): <http://127.0.0.1:8000/redoc>

### Caso especial: módulo 10

`10_Routers` ya tiene una estructura tipo proyecto (carpeta `app/`). Hay que ejecutarlo **desde dentro** de `10_Routers/` para que los imports tipo `from app.routers import user` funcionen:

```powershell
cd 10_Routers
fastapi dev app/main.py
```

---

## Contenido del curso

### `01_Primeros_Pasos`
Introducción a FastAPI: primer endpoint, parámetros de ruta, valores predefinidos con `Enum` y parámetros de consulta (*query parameters*).

### `02_Pydantic_Validaciones`
Validación de datos con **Pydantic**: `BaseModel`, validadores a nivel de campo (`field_validator`) y a nivel de modelo (`model_validator`).

### `03_Fastapi_Validaciones`
Validaciones específicas de FastAPI con `Query`, `Path`, modelos de query y múltiples cuerpos (*bodies*) en una misma petición.

### `04_Proyecto_Crud`
Primer mini-proyecto: un **CRUD** completo de tareas usando una "base de datos" en memoria. Introduce el patrón de separar modelos `Base` / `Create` / `Update` / `Read`, paginación, búsqueda y filtros con `Annotated[FilterParams, Query()]`.

### `05_Seguridad`
- `01_depends.py`, `02_primeros_pasos.py`: el sistema de **inyección de dependencias** de FastAPI.
- `03_seguridad_usuario.py`: autenticación básica con `OAuth2PasswordBearer`.
- `04_jwt_intro.py`, `05_seguridad_jwt.py`: hash de contraseñas con `bcrypt` (`passlib`) y autenticación con tokens **JWT** (`PyJWT`).

> Para correr `05_seguridad_jwt.py` necesitas un archivo `.env` con:
>
> ```env
> SECRET_KEY=una_clave_larga_y_aleatoria
> ALGORITHM=HS256
> ACCESS_TOKEN_EXPIRE_MINUTES=30
> ```
>
> Puedes generar una `SECRET_KEY` con: `python -c "import secrets; print(secrets.token_hex(32))"`

### `06_Middleware_CORS`
Cómo escribir **middlewares** propios y configurar **CORS** con `CORSMiddleware`. Incluye un `test.html` para probar las llamadas desde el navegador.

### `07_SqlModel`
Persistencia real con **SQLModel** (SQLAlchemy + Pydantic) sobre SQLite:
- `01_introduccion.py`, `02_models.py`: definición de modelos y motor.
- `03_crud.py`: CRUD completo con `SessionDep` y `lifespan` para crear las tablas al arrancar.
- `04_relaciones.py`: relaciones uno-a-muchos (`Hero` ↔ `Team`) con `Relationship` y `back_populates`.

El archivo `database.db` se genera automáticamente la primera vez que arranca la app.

### `08_Async_Background`
- `01_async.py`: cuándo usar `async def` y cuándo no.
- `02_background_tasks.py`: ejecutar trabajo en segundo plano con `BackgroundTasks` (escribe en `log.txt`).

### `09_Testing`
Pruebas con **pytest** y `fastapi.testclient.TestClient`. Cada archivo `test_*.py` se empareja con un módulo de aplicación del mismo nombre (`basic.py` ↔ `test_basic.py`, etc.):
- `basic`: prueba mínima de un endpoint.
- `intermedio`: pruebas con headers y códigos de error.
- `avanzado`: pruebas con dependencias inyectadas (mock de base de datos).

### `10_Routers`
Cómo organizar un proyecto FastAPI **realista** dividiéndolo en varios archivos:

```
10_Routers/
└── app/
    ├── main.py              # punto de entrada
    ├── core/dependencies.py # dependencias compartidas
    ├── routers/user.py      # APIRouter con prefix, tags y deps
    ├── models/              # (placeholder)
    ├── services/            # (placeholder)
    └── db/                  # (placeholder)
```

---

## Cómo correr los tests

Los tests viven solo en `09_Testing/` y **deben ejecutarse desde dentro de esa carpeta** (los imports son por nombre simple, p. ej. `from basic import app`):

```powershell
cd 09_Testing

pytest                                       # todos los tests
pytest test_basic.py                         # un archivo
pytest test_intermedio.py::test_get_user     # un test específico
pytest -v                                    # modo verbose
```

---

## Estructura del repositorio

```
curso-fastapi/
├── 01_Primeros_Pasos/
├── 02_Pydantic_Validaciones/
├── 03_Fastapi_Validaciones/
├── 04_Proyecto_Crud/
├── 05_Seguridad/
├── 06_Middleware_CORS/
├── 07_SqlModel/
├── 08_Async_Background/
├── 09_Testing/
├── 10_Routers/
├── requirements.txt
└── README.md
```

---

## Recursos recomendados

- Curso completo en Udemy: <https://www.udemy.com/course/fastapi-completo/>
- Documentación oficial de FastAPI: <https://fastapi.tiangolo.com/>
- Documentación de Pydantic v2: <https://docs.pydantic.dev/>
- Documentación de SQLModel: <https://sqlmodel.tiangolo.com/>
- Documentación de pytest: <https://docs.pytest.org/>

---

## Notas finales

- Los archivos con prefijo numérico están pensados para verse **en orden**: cada módulo asume los conceptos del anterior.
- Si algo no funciona, revisa primero que el entorno virtual esté activado y que estés ejecutando el comando desde la carpeta correcta.
- ¡Cualquier duda, pregúntala en clase o abre un issue!