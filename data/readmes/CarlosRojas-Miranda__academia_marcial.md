# Academia Marcial

Aplicación web en Django para gestionar las clases de una academia de artes marciales chinas (Wushu, Tai Chi, Sanda y preparación física): horarios, instructores, cupos, inscritos y mensualidad.
Evaluación N°2 · Programación Back-End · INACAP · Docente: Fernando Aguilera.
Autor: Carlos Rojas.

## 1. La aplicación

- **Tema:** administración de las clases de una academia de artes marciales.
- **A quién está dirigida:** al personal de la academia (recepción e instructores), que publica las clases y actualiza sus cupos. Los visitantes pueden ver el horario sin iniciar sesión.
- **Tablas (`academia/models.py`):**
  - `Disciplina`: nombre (único) y descripción. Es la tabla secundaria.
  - `Clase` (tabla principal, con CRUD): código (único), nombre, disciplina (`ForeignKey` a `Disciplina` con `on_delete=PROTECT`), instructor, día (texto con opciones), hora de inicio (`TimeField`), cupos, inscritos, mensualidad (`PositiveIntegerField`), fecha de inicio (`DateField`) y activa (`BooleanField`). Son 11 campos de 6 tipos distintos.
- **Datos de ejemplo:** `datos.json` trae 4 disciplinas y 10 clases (3 llenas y 1 inactiva).
- **Páginas:**

| Dirección | Página | Necesita sesión |
|---|---|---|
| `/` | Lista de clases con búsqueda, filtro por disciplina, resumen e historial de la sesión | No (sin sesión solo se mira) |
| `/clases/nueva/` | Crear clase | Sí |
| `/clases/<id>/editar/` | Editar clase | Sí |
| `/clases/<id>/eliminar/` | Confirmar y eliminar clase | Sí |
| `/login/` | Iniciar sesión | No |
| `/registro/` | Crear cuenta | No |
| `/logout/` | Cerrar sesión (formulario POST) | Sí |
| `/admin/` | Administrador de Django (botón «Ir al administrador») | Sí, superusuario |

## 2. Cómo ejecutarla

En Windows, desde la carpeta del proyecto:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**Configurar DATABASES (`config/settings.py`):**

1. En TiDB Cloud se crea la base de datos en el SQL Editor:

```sql
CREATE DATABASE academia_marcial CHARACTER SET utf8mb4;
```

2. En el botón **Connect** de TiDB Cloud (Public, General) se copian HOST, USER y PASSWORD.
3. En `settings.py`, el bloque `DATABASES` usa `"ENGINE": "django_tidb"`, `"NAME": "academia_marcial"`, ese USER y HOST, `"PORT": "4000"` y `"OPTIONS": {"ssl": {"ca": certifi.where()}}` para la conexión cifrada.
4. En `"PASSWORD"` va la contraseña de Connect. **En este zip va como `xxxx`**, y en ese caso `settings.py` usa automáticamente **SQLite** (`db.sqlite3`), para que el proyecto se pueda ejecutar y revisar sin la contraseña real. Con la contraseña real, la aplicación usa TiDB Cloud.

Después:

```
python manage.py migrate
python manage.py loaddata datos.json
python manage.py createsuperuser
python manage.py runserver
```

Abrir http://127.0.0.1:8000/

## 3. Usuario de prueba

- Usuario: `revisor`
- Contraseña: `Shaolin2026!`

Es un superusuario de la **aplicación** (no de TiDB Cloud) y ya existe en TiDB Cloud. Al revisar con SQLite, se crea con `python manage.py createsuperuser` usando ese mismo usuario y contraseña.

## 4. Cómo funciona

- **Recorrido de una página (la lista):** el navegador pide `/` → `config/urls.py` la deriva a `academia/urls.py`, donde esa dirección la atiende la vista `lista` → la vista consulta el modelo `Clase` con `Clase.objects.select_related("disciplina")`, aplica la búsqueda (`?q=`) y el filtro por disciplina (`?disciplina=`) si vienen en la dirección, y calcula el resumen (clases, cupos libres y clases llenas) → `render` entrega todo a `academia/lista.html` → el template, que hereda de `base.html` con `{% extends %}`, recorre las clases con `{% for %}` y dibuja la tabla.
- **Crear y editar:** usan el mismo `ClaseForm` (un `ModelForm` en `forms.py`) y el mismo template `clase_form.html`. Con GET muestran el formulario; con POST lo validan con `is_valid()` y guardan con `save()`. Al editar se pasa `instance=clase` para modificar la clase y no crear otra. `ClaseForm` tiene una validación propia (`clean`): no deja guardar más inscritos que cupos. Al terminar vuelven a la lista con `redirect("lista")`.
- **Eliminar:** con GET muestra la confirmación; solo con POST borra. Si la clase no existe, `get_object_or_404` muestra un error 404.
- **Seguridad:** `crear`, `editar` y `eliminar` llevan `@login_required`. Si alguien sin sesión escribe `/clases/1/eliminar/`, Django lo manda a `/login/`. La lista es pública, pero los botones de editar, eliminar y nueva clase solo aparecen con `{% if user.is_authenticated %}`, y `base.html` cambia el menú según la sesión. Todos los formularios POST llevan `{% csrf_token %}`. Iniciar y cerrar sesión usan `LoginView` y `LogoutView` de Django. Cerrar sesión es un formulario POST, porque Django 5 no acepta GET. Las contraseñas se guardan como hash.
- **Sesión:** cada vez que el usuario crea, edita o elimina una clase, la función `guardar_en_historial` agrega un mensaje a `request.session["historial"]` y conserva solo los 3 últimos. La lista lo lee con `request.session.get("historial", [])` y lo muestra como «Tus últimos cambios». Los datos quedan en la tabla `django_session` y el navegador solo guarda la cookie `sessionid`. Al cerrar sesión, el historial se borra.
- **Conexión a TiDB Cloud:** `DATABASES` usa el motor `django_tidb`, el puerto 4000 y una conexión cifrada (TLS). En Windows, el conector `mysqlclient` falló al cifrar la conexión con TiDB Cloud (error `2026 TLS/SSL ... SEC_E_DECRYPT_FAILURE`). Por eso `config/__init__.py` instala **PyMySQL** como conector (`pymysql.install_as_MySQLdb()`). Como PyMySQL no acepta la opción `ssl_mode`, el cifrado se pide con `"OPTIONS": {"ssl": {"ca": certifi.where()}}`: usa los certificados de `certifi` para verificar el servidor, que equivale a `ssl_mode` REQUIRED o más estricto.
- **Administrador:** `Disciplina` y `Clase` están registradas en `admin.py` con columnas (`list_display`), filtros (`list_filter`) y búsqueda (`search_fields`). Las disciplinas se administran desde ahí.

## 5. Evidencias

Capturas en la carpeta `capturas/`:

1. TiDB Cloud · SQL Editor: la base de datos `academia_marcial` con sus tablas (`academia_clase`, `academia_disciplina` y las de Django).
   ![Tablas en TiDB Cloud](capturas/01_tidb_tablas.png)
2. TiDB Cloud · SQL Editor con `SELECT * FROM academia_marcial.academia_clase LIMIT 100;`: las 10 clases guardadas en la nube.
   ![Datos en TiDB Cloud](capturas/02_tidb_select.png)
3. La lista de clases con la sesión iniciada y el historial.
   ![Lista de clases](capturas/03_lista.png)
4. El administrador de Django con la tabla Clases.
   ![Administrador](capturas/04_admin.png)

## 6. Uso de IA

- **Agente usado:** Claude (Anthropic).
- **Prompts principales:**
  1. Contexto y plan: le entregué la pauta de la Evaluación N°2 y la guía de repaso de la Unidad 2, y le pedí una aplicación propia que cumpliera las seis condiciones, con un tema distinto al del ejemplo (inventario).
  2. Modelos: «Dos tablas, Disciplina y Clase, con ForeignKey protegida, cupos e inscritos que no puedan ser negativos, hora y fecha.»
  3. CRUD: «Cuatro vistas con def, un ModelForm con calendario y reloj, y que eliminar confirme con GET y borre con POST.»
  4. Sesión: «Guardar en request.session las 3 últimas acciones del usuario y mostrarlas en la lista.»
  5. Diseño: «CSS propio sin Bootstrap, sobrio, con colores de artes marciales (negro, rojo y dorado), que se vea bien en el celular, y un botón destacado “Ir al administrador”.»
- **Qué acepté:** la estructura de dos modelos, el `ModelForm` compartido por crear y editar, la validación de inscritos mayores que cupos y el historial de 3 cambios en la sesión. Al revisar el proyecto contra la escala de apreciación, también acepté que `settings.py` use SQLite automáticamente cuando la PASSWORD está como `xxxx`, para que el zip se pueda ejecutar sin la contraseña real, y fijar las versiones exactas en `requirements.txt`.
- **Qué corregí:** al conectar con TiDB Cloud, `migrate` dio el error `2026 TLS/SSL error: SEC_E_DECRYPT_FAILURE`, porque `mysqlclient` en Windows no pudo cifrar la conexión. Con ayuda de la IA cambié el conector a PyMySQL (`config/__init__.py`) y reemplacé `ssl_mode` por `{"ssl": {"ca": certifi.where()}}` en `settings.py`. También el antivirus Avast bloqueó `pip.exe` del entorno virtual; lo resolví instalando con `python -m pip`.
- **Qué descarté:** proteger también la lista con `@login_required`: preferí dejarla pública para que los visitantes vean el horario, mostrando los botones de editar y eliminar solo con la sesión iniciada.
