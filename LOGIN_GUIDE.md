# 🔐 Sistema de Login - Guía de Administrador

## 📋 Descripción General

Se ha implementado un **sistema de login con autenticación de administrador**. Solo los usuarios administradores pueden acceder al sistema de gestión de usuarios (CRUD).

## 🎯 Credenciales Default

Cuando ejecutas la aplicación por primera vez, se crea automáticamente un usuario administrador:

| Campo | Valor |
|-------|-------|
| **Usuario** | `admin` |
| **Contraseña** | `admin123` |
| **Email** | admin@crud.local |

> ⚠️ **Importante**: Cambia estas credenciales en producción por seguridad

## 🚀 Cómo Usar

### 1. Iniciar la Aplicación

```bash
# Activar el virtual environment
source .venv/bin/activate

# Ejecutar la aplicación
streamlit run app.py
```

### 2. Pantalla de Login

Cuando accedas a la aplicación, verás la pantalla de login:

1. **Ingresa tu usuario**: `admin`
2. **Ingresa tu contraseña**: `admin123`
3. **Click en "Login"** para acceder

### 3. Panel de Administración

Una vez logueado, podrás acceder a:

- ✅ **Create User** - Crear nuevos usuarios
- ✅ **List Users** - Ver todos los usuarios
- ✅ **Update User** - Editar información de usuarios
- ✅ **Delete User** - Eliminar usuarios

### 4. Cerrar Sesión

En la barra lateral, encontrarás un botón **"🚪 Logout"** para cerrar tu sesión.

## 📊 Estructura de Base de Datos

Se han creado dos tablas:

### Tabla `admin_users`
```sql
- id: INT (auto-increment)
- username: VARCHAR(100) UNIQUE
- password: VARCHAR(255) [encriptada con bcrypt]
- email: VARCHAR(100)
- created_at: TIMESTAMP
```

### Tabla `users`
```sql
- id: INT (auto-increment)
- name: VARCHAR(100)
- username: VARCHAR(100) UNIQUE
- email: VARCHAR(100) UNIQUE
- password: VARCHAR(255) [encriptada con bcrypt]
- age: INT
- phone: VARCHAR(20)
- isAdmin: BOOLEAN
- created_at: TIMESTAMP
```

## 🔒 Características de Seguridad

- ✅ Encriptación de contraseñas con **bcrypt**
- ✅ Validación de credenciales en login
- ✅ Session management con Streamlit
- ✅ Protección de páginas (solo admins pueden acceder)
- ✅ Logout automático disponible

## 🛠️ Cambiar Contraseña del Admin

Para cambiar la contraseña del admin default, ejecuta este comando:

```bash
mysql -u root -p crud_streamlit
```

Luego, en la consola de MySQL:

```sql
UPDATE admin_users 
SET password = '[hash_bcrypt_aqui]' 
WHERE username = 'admin';
```

O usando Python para generar el hash:

```python
import bcrypt
password = "nueva_contraseña"
salt = bcrypt.gensalt()
hashed = bcrypt.hashpw(password.encode(), salt)
print(hashed)  # Copia este valor
```

## 📝 Agregar Más Administradores

Para agregar más admins, inserta en la tabla `admin_users`:

```python
from database import hash_password, get_connection

conn = get_connection()
cursor = conn.cursor()

password_hashed = hash_password("contraseña123")
cursor.execute(
    "INSERT INTO admin_users (username, password, email) VALUES (%s, %s, %s)",
    ("nuevo_admin", password_hashed, "nuevo_admin@crud.local")
)
conn.commit()
cursor.close()
conn.close()
```

## ❌ Problemas Comunes

### "Login failed: admin not found"
- Asegúrate de escribir correctamente el usuario y contraseña
- Verifica que la base de datos se haya inicializado correctamente
- Ejecuta: `python -c "from database import init_database; init_database()"`

### "Failed to authenticate to MySQL"
- Verifica tus credenciales en el archivo `.env`
- Asegúrate de que MySQL está corriendo
- Comprueba la conexión: `mysql -h localhost -u root -p`

### "Invalid username or password"
- Usa las credenciales default: `admin` / `admin123`
- Las contraseñas son sensibles a mayúsculas/minúsculas

## 🔄 Flujo de Autenticación

```
┌─────────────────────────────────────────────┐
│     Usuario abre la aplicación              │
└──────────────┬──────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│  ¿Está autenticado? (session_state)         │
└──────────────┬──────────────────────────────┘
               │
         ┌─────┴────────┐
         │              │
        NO             SÍ
         │              │
         ▼              ▼
    [LOGIN PAGE]   [ADMIN PANEL]
         │              │
         └────┬─────────┘
              │
    Ingresa credenciales
              │
         ┌────▼────────┐
         │             │
      VÁLIDO        INVÁLIDO
         │             │
         ▼             ▼
    [PANEL]       [ERROR]
```

## 📞 Soporte

Si encuentras problemas con el login:

1. Verifica que la base de datos está inicializada
2. Comprueba las credenciales
3. Revisa los logs de la aplicación
4. Contacta al administrador del sistema

---

**Fecha de creación**: Abril 2026
**Versión**: 1.0.0
