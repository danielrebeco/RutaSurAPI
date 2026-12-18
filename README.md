# RutaSur Fleet & Service API

API RESTful hecha con Django y Django REST Framework, conectada a MySQL. Administra clientes, categorías de servicio, vehículos y órdenes de trabajo. Responde solo en JSON y protege cada endpoint con JWT según el rol del usuario.

## Estructura

```
rutaSurAPI/
├── manage.py
├── requirements.txt
├── .env.example
├── respaldo_rutasur.sql
├── RutaSur.postman_collection.json
├── README.md
├── DESARROLLO_IA.md
├── rutaSurAPI/            configuración del proyecto (settings.py, urls.py)
└── taller/
    ├── models.py          tablas y claves foráneas
    ├── serializers.py     conversión a JSON y validaciones
    ├── views.py           operaciones CRUD
    ├── permissions.py     permisos por rol
    ├── migrations/
    └── fixtures/          datos de prueba
```

## Instalación (Windows)

Requisitos: Python 3.10 a 3.14, y MySQL 8.0.11 o superior, o MariaDB 10.5 o superior.

1. Crear el entorno virtual e instalar las dependencias:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

2. Crear el archivo `.env` y escribir en él el usuario y la contraseña de tu MySQL:

```
copy .env.example .env
```

3. Crear la base de datos en MySQL:

```sql
CREATE DATABASE rutasur_db CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
```

4. Crear las tablas, cargar los datos de prueba e iniciar el servidor:

```
python manage.py migrate
python manage.py loaddata datos_iniciales
python manage.py runserver
```

La API queda en http://127.0.0.1:8000/api/

**Alternativa con el respaldo:** importar `respaldo_rutasur.sql` reemplaza los pasos 3 y 4, salvo `runserver`. El archivo crea la base `rutasur_db` con tablas y datos.

## Usuarios de prueba

Son usuarios de demostración. La contraseña de los tres es `RutaSur.2026`.

| Usuario | Rol | Permisos |
|---|---|---|
| admin | Administrador | Todas las operaciones |
| tecnico | Técnico | Consulta todo; crea y actualiza órdenes de trabajo |
| cliente | Cliente corporativo | Solo consulta las categorías de servicio |

## Autenticación

`POST /api/token/`

```json
{ "username": "admin", "password": "RutaSur.2026" }
```

La respuesta trae `access` (dura 1 hora) y `refresh` (dura 1 día). En las demás peticiones se envía el encabezado:

```
Authorization: Bearer <access>
```

Para renovar el token: `POST /api/token/refresh/` con `{ "refresh": "<refresh>" }`.

## Endpoints

| Recurso | Lista y creación (GET, POST) | Por ID (GET, PUT, PATCH, DELETE) |
|---|---|---|
| Clientes | `/api/clientes/` | `/api/clientes/<id>/` |
| Categorías | `/api/categorias/` | `/api/categorias/<id>/` |
| Vehículos | `/api/vehiculos/` | `/api/vehiculos/<id>/` |
| Órdenes | `/api/ordenes/` | `/api/ordenes/<id>/` |

Filtro opcional: `/api/categorias/?activa=true` o `?activa=false`.

### Ejemplos de payload

`POST /api/clientes/`

```json
{
  "rut": "11.222.333-K",
  "nombre": "Ana Torres",
  "correo": "ana.torres@example.com",
  "telefono": "+56 9 5555 1111"
}
```

`POST /api/categorias/`

```json
{
  "nombre": "Alineación y Balanceo",
  "descripcion": "Alineación de dirección y balanceo de ruedas.",
  "activa": true
}
```

`POST /api/vehiculos/`

```json
{
  "patente": "kxyz-12",
  "marca": "Kia",
  "modelo": "Rio",
  "anio": 2020,
  "propietario": 1
}
```

`POST /api/ordenes/`

```json
{
  "folio": "OT-0100",
  "vehiculo": 1,
  "categoria": 1,
  "diagnostico": "Vehículo se desvía a la derecha al conducir.",
  "costo_total": 45000,
  "estado": "INGRESADA"
}
```

Respuesta de `GET /api/ordenes/1/`, con los IDs y los datos legibles:

```json
{
  "id": 1,
  "vehiculo_patente": "BBCL23",
  "categoria_nombre": "Mantención Preventiva",
  "folio": "OT-0001",
  "diagnostico": "Cliente solicita mantención de los 60.000 km.",
  "costo_total": "89990.00",
  "estado": "INGRESADA",
  "fecha_creacion": "2026-12-15T12:15:18.786000-03:00",
  "vehiculo": 1,
  "categoria": 1
}
```

## Validaciones (400 Bad Request)

| Campo | Regla |
|---|---|
| Cliente `rut` | Sin espacios y con guion verificador. Se guarda sin puntos y con K mayúscula. Se revisa el formato, no el cálculo del dígito verificador |
| Cliente `rut` y `correo` | Únicos |
| Vehículo `anio` | Entre 1960 y 2027 |
| Vehículo `patente` | Mínimo 6 caracteres alfanuméricos. Se guarda en mayúsculas y sin guiones |
| Orden `costo_total` | Mayor a 0 |
| Orden `categoria` | Debe estar activa, al crear y al actualizar |
| Orden `diagnostico` | Mínimo 15 caracteres si el estado es `FINALIZADA` |
| Eliminar | No se puede eliminar un vehículo o categoría con órdenes (PROTECT) |

## Códigos HTTP

| Código | Cuándo |
|---|---|
| 200 | Consulta o actualización correcta |
| 201 | Registro creado |
| 204 | Registro eliminado |
| 400 | Falla una validación |
| 401 | Falta el token o no es válido |
| 403 | El rol no tiene permiso |
| 404 | El ID no existe |

## Pruebas

Importar `RutaSur.postman_collection.json` en Postman o Thunder Client. Ejecutar primero la carpeta `0. Login` y después las demás en orden. La carpeta 8 elimina lo que crearon las anteriores, por lo que la colección se puede repetir.
