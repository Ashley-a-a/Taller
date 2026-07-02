# Taller Django — Gestión de Tareas y Gestión de Empleados

Proyecto desarrollado en **Django** que integra dos módulos principales:

1. **Gestión de Tareas (To-Do List)** con sistema de autenticación de usuarios (registro, inicio de sesión, cierre de sesión).
2. **Gestión de Empleados y Cargos**, implementado en dos variantes para fines comparativos:
   - **Vistas Basadas en Funciones (VBF)**
   - **Vistas Basadas en Clases (VBC)**

---

## 🧰 Tecnologías utilizadas

- Python 3
- Django 6.0.6
- SQLite (base de datos por defecto en desarrollo)
- Bootstrap 5 (interfaz)
- Gunicorn / Whitenoise / dj-database-url (para despliegue en producción)

---

## 📂 Estructura del proyecto

```
Taller/
├── djangocrud/              # Configuración principal del proyecto
│   ├── settings.py
│   ├── urls.py               # Enrutamiento general de la aplicación
│   ├── asgi.py
│   └── wsgi.py
│
├── tasks/                    # App: gestión de tareas + autenticación
│   ├── models.py             # Modelo Task
│   ├── forms.py               # TaskForm
│   ├── views.py                # Vistas de tareas, registro, login, logout
│   ├── admin.py
│   └── templates/              # base.html, home.html, tasks.html, signin.html, signup.html, etc.
│
├── empleados/                 # App: gestión de empleados y cargos
│   ├── models.py               # Modelos Cargo y Empleado
│   ├── forms.py                 # CargoForm y EmpleadoForm
│   ├── admin.py
│   ├── views.py                  # CRUD con Vistas Basadas en Funciones (VBF)
│   ├── views_cbv.py               # CRUD con Vistas Basadas en Clases (VBC)
│   └── templates/                  # Plantillas de listado, formulario y confirmación de borrado
│
├── manage.py
├── requirements.txt
└── buils.sh                   # Script de build para despliegue (Render)
```

---

## 🗃️ Modelos

### App `tasks`

**Task**
| Campo | Tipo |
|---|---|
| title | CharField |
| description | TextField |
| created | DateTimeField (automático) |
| datecompleted | DateTimeField (opcional) |
| important | BooleanField |
| user | ForeignKey → User |

### App `empleados`

**Cargo**
| Campo | Tipo |
|---|---|
| nombre | CharField (máx. 100) |
| descripcion | CharField (máx. 200, opcional) |

**Empleado**
| Campo | Tipo |
|---|---|
| nombres | CharField (máx. 100) |
| apellidos | CharField (máx. 100) |
| correo | EmailField |
| sueldo | DecimalField (10 dígitos, 2 decimales) |
| fecha_ingreso | DateField |
| cargo | ForeignKey → Cargo |

> Un `Cargo` puede tener varios `Empleados` asociados; cada `Empleado` pertenece a un único `Cargo`. En el formulario de empleados, el cargo se selecciona desde una lista desplegable.

---

## ⚙️ Funcionalidades

### Módulo de Tareas

- Registro e inicio de sesión de usuarios
- Crear, ver, completar y eliminar tareas
- Separación entre tareas pendientes y completadas

### Módulo de Empleados y Cargos

**CRUD de Cargos**

- Listar cargos
- Registrar un nuevo cargo
- Editar un cargo existente
- Eliminar un cargo

**CRUD de Empleados**

- Listar empleados
- Registrar un nuevo empleado
- Editar un empleado existente
- Eliminar un empleado

Ambos CRUD están implementados dos veces con el mismo resultado funcional:

- `/cargos/` y `/empleados/` → **Vistas Basadas en Funciones**
- `/cbv/cargos/` y `/cbv/empleados/` → **Vistas Basadas en Clases**

---

## 🚀 Puesta en marcha — paso a paso (terminal de VS Code)

Abre la terminal integrada de VS Code (``Ctrl + ` ``) ubicada en la carpeta raíz del proyecto (donde está `manage.py`) y ejecuta los siguientes comandos en orden:

### 1. Crear el entorno virtual

```bash
python -m venv venv
```

### 2. Activar el entorno virtual

En **Windows**:

```bash
venv\Scripts\activate
```

En **macOS / Linux**:

```bash
source venv/bin/activate
```

> Cuando esté activo, verás `(venv)` al inicio de la línea de la terminal. Selecciona ese intérprete en VS Code con `Ctrl+Shift+P` → _Python: Select Interpreter_.

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Aplicar las migraciones de la base de datos

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. (Opcional) Crear un superusuario para acceder al panel de administración

```bash
python manage.py createsuperuser
```

### 6. Levantar el servidor de desarrollo

```bash
python manage.py runserver
```

### 7. Abrir el proyecto en el navegador

Con el servidor corriendo, entra a:

```
http://127.0.0.1:8000/
```

---

## 🔗 Rutas principales

| Ruta                | Descripción                       |
| ------------------- | --------------------------------- |
| `/`                 | Página de inicio                  |
| `/signup/`          | Registro de usuario               |
| `/signin/`          | Inicio de sesión                  |
| `/tasks/`           | Tareas pendientes                 |
| `/task_completed/`  | Tareas completadas                |
| `/task/create/`     | Crear tarea                       |
| `/cargos/`          | Listado de cargos (VBF)           |
| `/cargos/crear/`    | Crear cargo (VBF)                 |
| `/empleados/`       | Listado de empleados (VBF)        |
| `/empleados/crear/` | Crear empleado (VBF)              |
| `/cbv/cargos/`      | Listado de cargos (VBC)           |
| `/cbv/empleados/`   | Listado de empleados (VBC)        |
| `/admin/`           | Panel de administración de Django |

---

## 📌 Notas

- La base de datos utilizada en desarrollo es **SQLite**, no requiere configuración adicional.
- El proyecto está preparado para desplegarse en servicios como Render mediante el script `buils.sh`.
- El diseño de la interfaz usa **Bootstrap 5** vía CDN, por lo que no requiere instalación de dependencias adicionales de frontend.
