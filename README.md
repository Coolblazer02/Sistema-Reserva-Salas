# Sistema de Reserva de Salas · COMP2053

Aplicación web local para registrar estudiantes, consultar horarios, crear y cancelar reservas y ver la ocupación diaria. El equipo eligió la **opción A: Salas**. La interfaz usa HTML, CSS y JavaScript; Flask expone la API y SQLAlchemy conecta con MySQL o MariaDB.

**Equipo:** Victor Concepcion Rios (A, líder), Obed Mercado (B) y William Ruiz (C).

## Requisitos

- Git y acceso al repositorio privado.
- Python 3.11 o posterior, con `venv`. En Ubuntu, si no está disponible, instala el paquete `python3-venv`.
- Servidor MySQL 8.4+ o MariaDB 10.11+ en ejecución, su cliente de consola y acceso administrativo para la instalación inicial.

## 1. Obtener el código y preparar Python

Si ya tienes el repositorio clonado, entra a su carpeta, revisa tus cambios locales con `git status` y actualiza `main`:

```bash
git switch main
git pull --ff-only origin main
```

Para una instalación desde cero, clona el [repositorio del equipo](https://github.com/Coolblazer02/Sistema-Reserva-Salas) con una cuenta que tenga acceso y entra a la carpeta `Sistema-Reserva-Salas`. Desde la raíz del repositorio, en Ubuntu o macOS:

```bash
cd codigo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Los próximos comandos se ejecutan desde `codigo/`. En Windows puedes crear el entorno con `py -m venv .venv` y usar `.venv\Scripts\python.exe` en lugar de `python` sin activar el entorno.

## 2. Preparar la base de datos

### Base nueva

Con una cuenta administradora, ejecuta **solo** `sql/salas.sql`. El script crea `fullstack_salas`, las tablas `personas`, `recursos` y `reservas`, y datos ficticios para dos estudiantes y cuatro salas (A101–A104). No ejecutes los scripts de equipos o tutorías.

```bash
mysql -u root -p < sql/salas.sql
```

Si usas MariaDB, sustituye `mysql` por `mariadb`. En Ubuntu, si tu cuenta administrativa autentica por el socket del sistema, usa `sudo mysql < sql/salas.sql` o `sudo mariadb < sql/salas.sql` en lugar de `-u root -p`.

Si todavía no tienes una cuenta de aplicación, copia `sql/usuario_app.sql` a `sql/usuario_app.local.sql`. Cambia `CAMBIAR_ESTA_CLAVE` por una clave local. El ejemplo usa `fullstack_app@localhost`; para un servidor que distingue el socket de la conexión TCP de Flask, usa `127.0.0.1` como host de esa cuenta en **ambas** líneas (`CREATE USER` y `GRANT`). Ejecuta la copia con la misma cuenta administrativa:

```bash
cp sql/usuario_app.sql sql/usuario_app.local.sql
# Edita la copia local antes de ejecutar la siguiente línea.
mysql -u root -p < sql/usuario_app.local.sql
```

Si ya funciona tu cuenta de aplicación, no la recrees. La aplicación requiere `SELECT`, `INSERT` y `DELETE` sobre `fullstack_salas`, no una cuenta administradora.

### Si ya existe `fullstack_salas`

**No vuelvas a ejecutar el script de creación ni borres la base.** Comprueba si aparece A104 en `recursos`. Solo si falta y estás en la base local de este proyecto, añade la sala con la cuenta administradora:

```sql
USE fullstack_salas;
INSERT INTO recursos (nombre, categoria)
SELECT 'Sala A104', 'Estudio en grupo'
WHERE NOT EXISTS (SELECT 1 FROM recursos WHERE nombre = 'Sala A104');
```

## 3. Configurar y abrir la aplicación

Si todavía no tienes un `.env` en `codigo/`, ejecuta `cp .env.example .env`. Si ya existe, conserva tu copia. Usa `PROYECTO=salas`, `DB_NAME=fullstack_salas`, `DB_HOST=127.0.0.1` y `DB_PORT=3306` para la instalación local predeterminada; completa `DB_USER` y `DB_PASSWORD` con la cuenta de aplicación. Ajusta host o puerto si tu instancia utiliza otros valores. No subas `.env` ni `usuario_app.local.sql` a GitHub.

```bash
python -m flask --app app:create_app run
```

Abre [http://127.0.0.1:5000](http://127.0.0.1:5000). Si los formularios no cargan o la API devuelve `503`, comprueba que el motor está encendido y que la cuenta puede conectarse por TCP: `mysql -h 127.0.0.1 -P 3306 -u fullstack_app -p fullstack_salas` (usa tu usuario y puerto si son distintos).

## 4. Probar antes de grabar

Desde `codigo/`, ejecuta en otra terminal con el entorno activado:

```bash
python -m pytest -q
```

La integración reportó **35 pruebas aprobadas** con SQLite en memoria. Se verificó por separado el SQL en una instancia temporal de MariaDB 11.8.9; eso no sustituye probar la app en el motor usado para la entrega.

Para la prueba manual, usa datos ficticios y una fecha futura: registra dos estudiantes, consulta A104, crea una reserva, verifica el rechazo de un duplicado en el mismo bloque, filtra el listado por sala y cancela. Comprueba que se libera el horario y baja el total del resumen. Con cuatro salas hay **36 bloques diarios** y el resumen se mantiene global aunque filtres el listado.

### Rutas principales

| Ruta | Operación |
|---|---|
| `GET /api/personas`, `POST /api/personas` | Listar y registrar estudiantes |
| `GET /api/recursos`, `GET /api/disponibilidad?fecha=AAAA-MM-DD&recurso_id=1` | Ver salas y horarios |
| `GET /api/reservas?fecha=AAAA-MM-DD` | Listar reservas, opcionalmente con `recurso_id` |
| `POST /api/reservas`, `DELETE /api/reservas/ID` | Crear y cancelar reservas |
| `GET /api/resumen?fecha=AAAA-MM-DD` | Ver la ocupación diaria de todas las salas |

## Alcance, fuentes y entrega

El panel es un prototipo educativo para una sola persona operadora. No tiene autenticación y no está destinado a publicación en internet. Usa bloques de 08:00 a 16:00 en hora de Puerto Rico, con un máximo de 30 días de anticipación. Cancelar elimina la reserva y libera su bloque. El filtro no cambia el total global, para que la ocupación del día siga siendo visible.

El proyecto se adaptó de la base del curso. Consulta la [guía del profesor](Guia_del_proyecto_final.md), el [análisis de requisitos](documentacion/analisis-requisitos.md), el [diagrama](documentacion/diagrama_datos.png), la [bitácora del equipo](plantillas/Bitacora_equipo.md) y el [plan de pruebas](plantillas/Plan_pruebas.md). Para la entrega, usa la [ficha del equipo](plantillas/Ficha_entrega.md) y la [lista de comprobación](plantillas/Lista_entrega.md). La etiqueta `v1.0-entrega` debe apuntar al commit que corresponda a la demo y a los materiales finales.
