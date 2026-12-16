<div align="center">

# Funcomics

**Aplicación Django para una tienda de cómics. El personal administra editoriales, cómics y portadas desde el panel de administración, y las personas con cuenta reservan cómics desde el sitio o desde la API.**

## URL pública: https://nico24.pythonanywhere.com/

### Integrantes: **Nicolás Raúl Chávez Izquierdo**

Programación Back End

</div>

---

## Contenido

- [Ejecutar proyecto en local](#ejecutar-proyecto-en-local)
- [Usuarios de prueba](#usuarios-de-prueba)
- [API](#api)
- [Ejemplos de peticiones](#ejemplos-de-peticiones)

---

## Ejecutar proyecto en local

```
git clone https://github.com/nico-lol/tienda-de-comics-nicolas-chavez.git
cd tienda-de-comics-nicolas-chavez
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

En macOS o Linux, el entorno virtual se activa con `source .venv/bin/activate`.

La base de datos `db.sqlite3` y las portadas vienen incluidas en el repositorio.

| Dirección | Qué es |
|---|---|
| http://127.0.0.1:8000/ | Sitio principal |
| http://127.0.0.1:8000/admin/ | Panel de administración |
| http://127.0.0.1:8000/api/ | Raíz de la API |

---

## Usuarios de prueba

| Usuario | Contraseña | Grupo | Staff | Superusuario |
|---|---|---|---|---|
| admin | Inacap.2026 | Ninguno | Sí | Sí |
| tienda | Inacap.2026 | Tienda | Sí | No |
| cliente1 | Inacap.2026 | Ninguno | No | No |
| cliente2 | Inacap.2026 | Ninguno | No | No |

---

## API

| Método | Ruta | Token | Qué hace |
|---|---|---|---|
| GET | `/api/editoriales/` | No | Lista las editoriales |
| GET | `/api/comics/` | No | Lista los cómics disponibles. Filtros: `?editorial=2&buscar=spider` |
| GET | `/api/comics/<id>/` | No | Detalle de un cómic disponible (404 si no existe o no está disponible) |
| POST | `/api/token/` | No | Entrega `access` (por 30 minutos) y `refresh` con usuario y contraseña |
| POST | `/api/token/refresh/` | No | Entrega un `access` nuevo con el `refresh` |
| GET | `/api/reservas/` | Sí | Lista solo las reservas de la cuenta |
| GET | `/api/reservas/<id>/` | Sí | Detalle de una reserva propia (404 si es ajena) |
| POST | `/api/reservas/` | Sí | Crea una reserva a nombre de la cuenta |
| PATCH | `/api/comics/<id>/` | Sí, solo staff | Modifica precio, stock o disponibilidad (403 si no es staff) |

Si el staff tiene un token, `GET /api/comics/` también muestra los cómics no disponibles.

Respuestas comunes: `401` sin token o con token vencido, `400` con datos inválidos y `404` si el objeto no existe o es de otra cuenta.

---

## Ejemplos de peticiones

Los ejemplos están pensados para Thunder Client, extensión de VS Code. En cada uno se crea una petición con **New Request**, se elige el método, se escribe la dirección y se completan las pestañas indicadas.

### 1. Pedir un token

| Campo | Valor |
|---|---|
| Método y dirección | `POST https://nico24.pythonanywhere.com/api/token/` |
| Auth | Ninguna |
| Body (JSON) | {"username": "cliente1", "password": "Inacap.2026"} |

Respuesta esperada: `200` con `access` y `refresh`, el `access` dura 30 minutos.

### 2. Renovar el token

| Campo | Valor |
|---|---|
| Método y dirección | `POST https://nico24.pythonanywhere.com/api/token/refresh/` |
| Auth | Ninguna |
| Body (JSON) | {"refresh": "Ingresar aquí el refresh generado en el paso 1"} |

Respuesta esperada: `200` con un `access` nuevo.

### 3. Consultar el catálogo (sin token)

| Campo | Valor |
|---|---|
| Método y dirección | `GET https://nico24.pythonanywhere.com/api/comics/` |
| Auth | Ninguna |
| Query | `editorial` = `2` y `buscar` = `spider` (opcionales, se pueden usar juntos) |

Respuesta esperada: `200` con la lista de cómics disponibles.

### 4. Listar las reservas propias

| Campo | Valor |
|---|---|
| Método y dirección | `GET https://nico24.pythonanywhere.com/api/reservas/` |
| Auth | Bearer con el `access` |

Respuesta esperada: `200` con las reservas de la cuenta. Sin token responde `401`.

### 5. Crear una reserva

| Campo | Valor |
|---|---|
| Método y dirección | `POST https://nico24.pythonanywhere.com/api/reservas/` |
| Auth | Bearer con el `access` |
| Body (JSON) | {"comic": 1, "rut_cliente": "123456785", "cantidad_ejemplares": 2} |

Respuesta esperada: `201` con la reserva a nombre de la cuenta del token. Si los datos no son válidos (cantidad de ejemplares que no sea de 1 a 3, RUT incorrecto o sin stock), responde `400` con el motivo.

### 6. Modificar el stock de un cómic (solo staff)

Pedir un token con el usuario `tienda` o `admin`, como en el paso 1.

| Campo | Valor |
|---|---|
| Método y dirección | `PATCH https://nico24.pythonanywhere.com/api/comics/1/` |
| Auth | Bearer con el `access` de un usuario staff |
| Body (JSON) | {"stock": 10} |

Respuesta esperada: `200` con el cómic actualizado. Con una cuenta sin permiso de staff responde `403`.