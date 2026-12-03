# Palmeras en la Mancha Records

Palmeras en la Mancha Records es la API del catálogo de una tienda de discos. Permite buscar álbumes, consultar su ficha y gestionar el catálogo. Un mismo disco puede tener varias ediciones, como vinilo o CD, y cada una tiene su propio precio.

La API está hecha con FastAPI. Usa SQLAlchemy para trabajar con SQLite y Pydantic para validar los datos de las peticiones y definir las respuestas.

## Cómo arrancar el proyecto

Necesitas Git y Python. El proyecto se ha desarrollado con Python 3.15 y el código de la API está en la rama `develop`.

```bash
git clone --branch develop https://github.com/JackCoi99/Palmeras-en-la-mancha-backend.git
cd Palmeras-en-la-mancha-backend
python -m venv .venv
```

Activa el entorno virtual con `.\.venv\Scripts\Activate.ps1` en PowerShell o con `source .venv/bin/activate` en Linux y macOS. Después instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

**Consejo para Windows.** Si la instalación se detiene en `uvloop`, puedes omitir ese paquete. Es opcional y Uvicorn puede usar `asyncio`, que viene con Python. Estos comandos crean una lista de instalación dentro del entorno virtual y conservan el `requirements.txt` del repo:

```powershell
Get-Content requirements.txt |
    Where-Object { $_ -notmatch '^uvloop==' } |
    Set-Content -Encoding ascii .venv\requirements-windows.txt

python -m pip install -r .venv\requirements-windows.txt
```

Crea un archivo `.env` junto a `main.py` con la conexión a SQLite:

```dotenv
DATABASE_URL=sqlite:///./db.sqlite3
```

Arranca la API desde la raíz del proyecto:

```bash
python -m uvicorn main:app --reload
```

Abre [Swagger](http://127.0.0.1:8000/docs) para consultar y probar las rutas. En el primer arranque se crean las tablas y el catálogo empieza vacío. Para añadir tu primer disco, crea un artista y un género en Swagger y usa sus ID en `POST /albums`. Si quieres añadir una edición con precio, crea también un formato.

## Rutas principales

| Método y ruta | Qué hace |
| --- | --- |
| `GET /albums` | Lista los álbumes con búsqueda, filtros y paginación. |
| `GET /albums/{album_id}` | Devuelve la ficha del álbum con sus canciones y formatos. |
| `GET /albums/genre/{genre_id}` | Lista los álbumes de un mismo género. |
| `POST /albums` | Añade un álbum al catálogo. |
| `PATCH /albums/{album_id}` | Actualiza solo los campos que envíes. |
| `PUT /albums/{album_id}/formats` | Sustituye la lista completa de formatos y precios del álbum. |
| `DELETE /albums/{album_id}` | Elimina un álbum del catálogo. |

En `GET /albums`, el parámetro `q` busca por título, artista, género o nombre del formato. También puedes filtrar por ID con `artist_id`, `genre_id` y `format_id`, y paginar con `skip` y `limit`.

En Swagger están además las rutas para gestionar artistas (`/artists`), géneros (`/genres`) y formatos (`/formats`).

## Cómo se guardan los álbumes

Cada álbum tiene un artista y un género. La portada se guarda como una dirección en `cover_url` y las canciones se guardan en orden en la lista `songs`. La tabla `album_formats` guarda el precio de cada combinación de álbum y formato.

El listado devuelve `min_price` para poder mostrar un precio «Desde». Si el CD cuesta 15 € y el vinilo 25 €, el precio mínimo del álbum sigue siendo 15 € al filtrar el catálogo por vinilo.

## Estructura del código

- `main.py` crea la aplicación y registra las rutas.
- `routes/` define los endpoints y `controllers/` contiene la lógica del catálogo.
- `models/` define las tablas y sus relaciones.
- `schemas/` valida los datos de entrada y define las respuestas.
- `database/` gestiona la conexión a SQLite y `config/` lee las variables de entorno.
