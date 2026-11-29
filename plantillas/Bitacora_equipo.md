# Bitácora del equipo

Proyecto elegido:
Integrantes y letras A B C:
Acuerdos de comunicación y revisión:

| Tarea | Responsable | Revisor | Esfuerzo previsto | Evidencia o archivo | Estado |
|---|---|---|---|---|---|
| T1 | | | 3 | | |
| T2 | | | 3 | | |
| T3 | C | Pendiente | 3 | Configuración de Flask y MySQL; 23 pruebas superadas | Funcional, pendiente de revisión |
| T4 | | | 3 | | |
| T5 | | | 3 | | |
| T6 | | | 3 | | |
| T7 | | | 3 | | |
| T8 | | | 3 | | |
| T9 | | | 3 | | |
| T10 | | | 3 | | |
| T11 | | | 3 | | |
| T12 | | | 3 | | |

## Cierre de cada encuentro

En la etapa 1, incluyan las capturas de pantalla, describan qué tareas realizaron y qué acordaron. Indiquen qué script SQL usarán en la etapa 2.

Fecha:
Terminado y comprobación que pasó:
Bloqueo y mensaje observado:
Cambio acordado en la distribución:
Archivo y siguiente acción para retomar:

## Evidencia individual

Nombre:
Código que implementé y decisión que tomé:
Contribución que revisé y observación realizada:
Conexión que puedo explicar entre dos capas:
Prueba que diseñé o ejecuté y resultado:


## Registro de avances — Integrante C (T3)

**Fecha:** 25 al 29 de noviembre de 2026.

**Terminado y comprobación que pasó:**
- Configuración de Git y GitHub en macOS.
- Creación de la rama `feature/configuracion-flask`.
- Configuración de Python 3.14.4 y entorno virtual.
- Instalación de las dependencias del proyecto.
- Instalación y configuración de MySQL 8.4.13.
- Creación de la base de datos local `fullstack_salas`.
- Configuración del usuario de la aplicación y archivo `.env`.
- Conexión exitosa entre Flask, SQLAlchemy y MySQL.
- Verificación de las tres tablas y los nueve bloques de reservación.
- Resultado de pytest: 23 pruebas superadas en 0.43 segundos.

**Bloqueo y mensaje observado:**
- Error de autenticación de GitHub, resuelto mediante GitHub CLI.
- Error 1045 de MySQL, acceso recuperado.
- Advertencia del intérprete de VS Code pendiente, sin impedir la ejecución.

**Cambio acordado en la distribución:** Ninguno registrado.

**Archivos trabajados:** `.env`, `usuario_app.local.sql` y entorno virtual `.venv`. Se revisaron `app.py` y `models.py` sin modificar el código de referencia.

**Siguiente acción:** Completar la revisión de T3 y comenzar T6. Coordinar la cuarta sala con el integrante A y renovar las credenciales expuestas.

### Evidencia individual

**Integrante:** C.

**Contribución:** Configuración y comprobación del entorno local de desarrollo y conexión con MySQL.

**Conexión entre capas:** Flask utiliza SQLAlchemy y PyMySQL para consultar la base de datos y devolver información en formato JSON.

**Prueba ejecutada y resultado:** 23 pruebas automáticas superadas y consulta exitosa de `/api/recursos`.