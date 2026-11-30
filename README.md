# Palmeras en la Mancha

Palmeras en la Mancha es una tienda de discos en desarrollo. La idea es que puedas encontrar un álbum, consultar sus canciones y elegir la edición que quieres comprar. Si te interesa un género, también podrás descubrir otros discos del catálogo.

## Qué estamos preparando

- **Catálogo.** Busca por título, artista o grupo y filtra por formato. La ficha de cada álbum reúne la portada, el año, el género, las ediciones disponibles y la lista de canciones.
- **Selección de formato y carrito.** Elige una edición, por ejemplo en vinilo o CD, y añádela al carrito. Cada edición puede tener su propio precio y stock.
- **Descubrimiento.** Consulta los álbumes más vendidos y encuentra recomendaciones del mismo género en la ficha del disco.
- **Gestión del catálogo.** Añade álbumes, corrige campos concretos y elimina las fichas que quieras retirar.

## Cómo se organiza el catálogo

El frontend mostrará los datos que sirva la API de FastAPI. Un álbum reúne la información común a sus ediciones, como el título, el artista y las canciones. Cada edición representa un formato que se puede añadir al carrito. Así, un vinilo y un CD del mismo disco comparten ficha y pueden tener distinta disponibilidad.

La base de datos guardará la ruta o la URL de cada portada en `cover_url`. El navegador cargará la imagen desde esa dirección.

| Entidad | Qué representa |
| --- | --- |
| Álbum | Título, artista o grupo, año, género y portada. |
| Canción | Pista de un álbum. Su posición determina el orden en la ficha. |
| Edición | Una versión del álbum en un formato concreto, con su propio precio y stock. |

## API prevista

Estas rutas sirven como punto de partida para conectar el catálogo con la web. Los nombres se ajustarán al implementar la API.

| Método y ruta | Uso |
| --- | --- |
| `GET /albums` | Listar álbumes y filtrar por título, artista o formato. |
| `GET /albums/{id}` | Consultar la ficha con las canciones y ediciones del álbum. |
| `POST /albums` | Añadir un álbum al catálogo. |
| `PATCH /albums/{id}` | Actualizar solo los campos enviados. |
| `DELETE /albums/{id}` | Retirar un álbum del catálogo. |
| `GET /albums/best-sellers` | Consultar los álbumes más vendidos. |
| `GET /albums/{id}/recommendations` | Encontrar otros álbumes del mismo género. |

## Estructura del repositorio

<!-- Sustituir este esquema por los nombres y rutas definitivos. -->

```text
<raíz del repositorio>/
├── <carpeta del backend>/
├── <carpeta del frontend>/
└── README.md
```

## Instalación y arranque local

<!-- Completar cuando el proyecto pueda arrancarse desde un clon del repositorio. -->

1. **Requisitos.** [Versiones de Python y de las herramientas del frontend. Motor de base de datos.]
2. **Backend.** [Carpeta de trabajo, comando para instalar las dependencias y comando para arrancar FastAPI.]
3. **Base de datos.** [Cómo configurar la conexión, crear las tablas y cargar datos de prueba.]
4. **Frontend.** [Carpeta de trabajo, comando de arranque y cómo se configura la URL de la API.]

| Recurso | Dirección local |
| --- | --- |
| Tienda | [URL del frontend] |
| API | [URL del backend] |
| Documentación de la API | [URL de Swagger] |

<!-- Añadir aquí las variables de entorno necesarias, con valores de ejemplo. -->
