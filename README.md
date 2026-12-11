# API de Lavandería

API REST hecha con **Python y FastAPI** que administra usuarios y órdenes de lavado. Guarda los datos en **PostgreSQL (Neon)** y está desplegada en **Render**.

**Aprendiz:** Simon Estrada Mazo (Ejercicio 23)

## Objetivo

Registrar, consultar, actualizar y eliminar usuarios y órdenes de lavado, con documentación automática en Swagger y datos persistentes en Neon.

## Módulos

- **Usuarios:** CRUD con correo único y contraseña guardada con hash.
- **Órdenes de lavado:** CRUD con filtro por tipo de servicio.

Los módulos son independientes: no hay autenticación ni relaciones entre tablas.

## Arquitectura por capas

```
Cliente → Routes → Services → Repositories → Database → Neon (PostgreSQL)
```

| Carpeta | Responsabilidad |
| --- | --- |
| `routes/` | Define los endpoints y responde HTTP |
| `services/` | Lógica de negocio (hash, duplicados, errores 404/409) |
| `repositories/` | Consultas a la base de datos |
| `models/` | Tablas de PostgreSQL como clases |
| `schemas/` | Validación de datos de entrada y salida |
| `database/` | Conexión con Neon (variables de entorno) |

Cada capa solo habla con la que tiene justo debajo.
aaaaaaaaaaaa111
## Base de datos

**usuarios:** `id` (PK), `nombre`, `correo` (único), `contrasena` (hash)

**ordenes_lavado:** `id` (PK), `codigo_orden` (único), `nombre_persona`, `tipo_servicio`, `cantidad_prendas`, `peso_kg`, `fecha_recepcion`

## Endpoints

| Método | Endpoint | Funcionalidad |
| --- | --- | --- |
| POST | `/usuarios/` | Registrar usuario |
| GET | `/usuarios/` | Consultar usuarios |
| GET | `/usuarios/{id}` | Consultar usuario por ID |
| PUT | `/usuarios/{id}` | Actualizar usuario |
| DELETE | `/usuarios/{id}` | Eliminar usuario |
| POST | `/ordenes/` | Registrar orden |
| GET | `/ordenes/` | Consultar órdenes |
| GET | `/ordenes/?tipo_servicio=...` | Filtrar por tipo de servicio |
| GET | `/ordenes/{id}` | Consultar orden por ID |
| PUT | `/ordenes/{id}` | Actualizar orden |
| DELETE | `/ordenes/{id}` | Eliminar orden |

## Ejecutar en local

```bash
git clone https://github.com/TU-USUARIO/TU-REPOSITORIO.git
cd TU-REPOSITORIO
pip install -r requirements.txt
```

Crea un archivo `.env` con la cadena de conexión de Neon:

```
DATABASE_URL=postgresql://usuario:clave@host/basedatos?sslmode=require
```

Inicia la API:

```bash
uvicorn main:app --reload
```

Documentación en `http://localhost:8000/docs`.

## Despliegue en Render

- Comando de instalación: `pip install -r requirements.txt`
- Comando de inicio: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Variable de entorno: `DATABASE_URL`

**API desplegada:** https://TU-API.onrender.com/docs

**Repositorio:** https://github.com/TU-USUARIO/TU-REPOSITORIO