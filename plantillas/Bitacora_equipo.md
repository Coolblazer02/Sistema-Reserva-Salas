# Bitácora del equipo

**Proyecto elegido:** Opción A — Sistema de Reservas de Salas.

**Integrantes y letras A B C:**
- Integrante A: Victor Concepcion Rios — Líder del proyecto.
- Integrante B: Obed Mercado.
- Integrante C: William ruiz.

**Acuerdos de comunicación y revisión:**

El equipo utilizará un repositorio compartido de GitHub para desarrollar el Sistema de Reservas de Salas.

Cada integrante trabajará en una rama independiente para evitar modificaciones directas sobre `main`.

Los cambios se compartirán mediante commits y pull requests. Antes de integrar una contribución, otro integrante revisará su funcionamiento.

Se utilizará la siguiente distribución de responsabilidades:

- Integrante A: T1, T2, T4 y T12.
- Integrante B: T5, T8, T9 y T11.
- Integrante C: T3, T6, T7 y T10.

Las revisiones cruzadas se organizarán de la siguiente manera:

- Integrante A revisa al integrante B.
- Integrante B revisa al integrante C.
- Integrante C revisa al integrante A.

La distribución acordada intercambia T2 y T9 respecto a la propuesta inicial del profesor. Los tres integrantes conservan cuatro tareas y doce puntos de esfuerzo previstos.

| Tarea | Responsable | Revisor | Esfuerzo previsto | Evidencia o archivo | Estado |
|---|---|---|---|---|---|
| T1 | A | C | 3 | `documentacion/analisis-requisitos.md`, bocetos y preparación del entorno | En curso |
| T2 | A | C | 3 | `codigo/sql/salas.sql` | Pendiente |
| T3 | C | B | 3 | `codigo/app.py`, `codigo/.env.example`, conexión con MySQL | Por verificar |
| T4 | A | C | 3 | `codigo/app.py` — API de personas | Pendiente |
| T5 | B | A | 3 | `codigo/app.py` — disponibilidad | Por verificar |
| T6 | C | B | 3 | `codigo/app.py` — creación de reservas | Por verificar |
| T7 | C | B | 3 | `codigo/templates/index.html`, `codigo/static/styles.css` | Por verificar |
| T8 | B | A | 3 | `codigo/static/app.js` — AJAX | Por verificar |
| T9 | B | A | 3 | Listado, cancelación y filtro de reservas | Por verificar |
| T10 | C | B | 3 | Resumen diario y pruebas | Por verificar |
| T11 | B | A | 3 | Instrucciones de instalación y PowerPoint | Por verificar |
| T12 | A | C | 3 | Guion, demostración, edición y subtítulos del video | Pendiente |



## Cierre de cada encuentro

**Fecha:** 28 de noviembre de 2026

**Terminado y comprobación que pasó:**

Durante la Etapa 1 se realizaron las siguientes actividades:

1. Se seleccionó la opción A — Sistema de Reservas de Salas.
2. Se creó y organizó el repositorio del equipo en GitHub.
3. Se incorporó la base de referencia proporcionada por el profesor.
4. Se creó y publicó la rama `feature/lider-sql`.
5. Se prepararon instrucciones de GitHub para los integrantes B y C.
6. Se estudiaron los requisitos principales del proyecto.
7. Se preparó el análisis de requisitos.
8. Se elaboró un boceto inicial a mano con las secciones de registro, creación de reservas y consulta/cancelación.
9. Se verificó Python 3.14.4 en Ubuntu.
10. Se creó y activó el entorno virtual de Python.
11. Se instalaron las dependencias del proyecto.
12. Se comprobó la importación de Flask, Flask-SQLAlchemy y PyMySQL.
13. Se verificó que MySQL 8.4.13 estaba ejecutándose.
14. Se comprobó el acceso administrativo a MySQL.
15. Se ejecutó correctamente la consulta `SHOW DATABASES;`.
16. Se convirtieron las fotografías del boceto de HEIC a PNG y se comprobó que podían abrirse.

**Bloqueo y mensaje observado:**

Durante la preparación de las evidencias, las fotografías originales del boceto no podían visualizarse correctamente en VS Code porque estaban en formato HEIC.

Al intentar convertirlas apareció el error:

`Could not decode image: Decoder plugin generated an error: Unspecified`

Se identificó la ausencia del complemento de decodificación HEVC. Después de instalar `libheif-plugin-libde265`, se convirtieron las imágenes correctamente a PNG.

**Cambio acordado en la distribución:**

El equipo utilizará una distribución personalizada de cuatro tareas por integrante.

El integrante A asumirá T2 — Modelo de datos y SQL.

El integrante B asumirá T9 — Listado y cancelación.

Este intercambio mantiene equilibrada la cantidad de tareas y los puntos de esfuerzo.

**Archivo y siguiente acción para retomar:**

Completar la documentación y revisión de T1.

Archivos relacionados:

- `documentacion/analisis-requisitos.md`
- `documentacion/boceto_pagina_1.png`
- `documentacion/boceto_pagina_2.png`
- `plantillas/Bitacora_equipo.md`

Después de comprobar las evidencias, crear un commit en `feature/lider-sql` y preparar el pull request.

El script SQL seleccionado para la Etapa 2 es:

`codigo/sql/salas.sql`

## Evidencia individual

**Nombre:** Victor Concepcion

**Código que implementé y decisión que tomé:**

Durante T1 no se implementó código funcional nuevo. Se preparó la documentación de requisitos, se diseñó el boceto inicial y se configuró el entorno local.

Se decidió organizar la interfaz en tres secciones principales, siguiendo la guía oficial: registro de estudiantes, creación de reservas y consulta/cancelación.

También se coordinó el trabajo mediante ramas independientes de GitHub.

**Contribución que revisé y observación realizada:**

Pendiente de registrar una revisión real de una contribución del integrante B.

**Conexión que puedo explicar entre dos capas:**

Flask recibe y valida los datos enviados desde la interfaz web. SQLAlchemy permite que Flask consulte o modifique los registros almacenados en MySQL.

Por ejemplo, cuando se registra una persona, Flask procesa la solicitud y SQLAlchemy permite guardar la información en la tabla `personas`.

**Prueba que diseñé o ejecuté y resultado:**

Se comprobaron las herramientas y el entorno de desarrollo.

- Python 3.14.4: disponible.
- Dependencias Python: instaladas e importadas correctamente.
- MySQL 8.4.13: servidor activo.
- Acceso administrativo a MySQL: correcto.
- Consulta `SHOW DATABASES;`: ejecutada correctamente.
- Repositorio Git: rama personal configurada y sincronizada al momento de la comprobación.
- Fotografías del boceto: convertidas a PNG y abiertas correctamente.


### Encuentro — T2: Modelo de datos y SQL

**Fecha:** 30 de noviembre de 2026

**Responsable:** Integrante A

**Tarea:** T2 — Modelo de datos y SQL.

**Terminado y comprobación que pasó:**

1. Se estudió el funcionamiento de las bases de datos relacionales.
2. Se identificaron las claves primarias, claves foráneas y restricciones de unicidad.
3. Se modificó `codigo/sql/salas.sql` para incorporar la cuarta sala ficticia.
4. Se creó la base de datos `fullstack_salas` en MySQL 8.4.
5. Se crearon las tres tablas requeridas: `personas`, `recursos` y `reservas`.
6. Se verificaron dos estudiantes y cuatro salas.
7. Se comprobó que MySQL rechaza correos electrónicos duplicados.
8. Se comprobaron las claves foráneas utilizando personas y recursos inexistentes.
9. Se verificó que una sala no puede tener dos reservas durante la misma fecha y hora.
10. Se verificó que una persona no puede reservar dos salas durante la misma fecha y hora.
11. Se eliminó la reserva utilizada durante las pruebas.
12. Se creó el usuario `fullstack_app` con permisos `SELECT`, `INSERT` y `DELETE`.
13. Se comprobó que el usuario puede conectarse a MySQL y consultar los recursos.
14. Se preparó el diagrama de datos con las tres tablas y sus relaciones.

**Resultados de las pruebas:**

| Prueba | Resultado |
|---|---|
| Tablas creadas | 3 |
| Personas iniciales | 2 |
| Recursos iniciales | 4 |
| Reservas después de las pruebas | 0 |
| Correo duplicado | Rechazado |
| Persona inexistente | Rechazada |
| Recurso inexistente | Rechazado |
| Conflicto de sala y horario | Rechazado |
| Conflicto de persona y horario | Rechazado |
| Conexión con `fullstack_app` | Exitosa |

**Bloqueo y mensaje observado:**

Durante la ejecución inicial de `salas.sql` apareció el error `1064`, relacionado con la sintaxis de la inserción del cuarto recurso.

Se corrigió la instrucción `INSERT INTO recursos` y se incorporó correctamente la Sala A104.

**Cambio acordado en la distribución:**

Sin cambios adicionales. El integrante A continúa siendo responsable de T2.

**Archivos trabajados:**

- `codigo/sql/salas.sql`
- `codigo/sql/usuario_app.local.sql` (archivo privado, excluido de Git)
- `documentacion/diagrama_datos.png`

**Archivo y siguiente acción para retomar:**

Revisar los archivos modificados, preparar el commit de T2 en `feature/lider-sql` y solicitar revisión cruzada al integrante C.

La conexión desde Flask deberá comprobarse durante la integración con T3.



### Registro de avance — 30 de noviembre de 2026

**Responsable:** Integrante A — Líder del proyecto.

**Tarea:** Revisión e integración de T8 (manejo de errores AJAX).

**Trabajo realizado:**

- Se revisó el código desarrollado por el integrante B.
- Se identificó un problema: el mensaje de desconexión permanecía visible después de restablecer la conexión con Flask.
- Se implementó una corrección en `codigo/static/app.js`, dentro de la función `listar()`.
- Se comprobó la recuperación de conexión sin recargar la página.
- Se ejecutaron 23 pruebas automatizadas, todas aprobadas.
- Se creó el Pull Request #5 desde `fix/t8-recuperacion-conexion` hacia `feature/integracion-ajax`.
- Se solicitó la revisión del integrante B.

**Resultado:** Corrección implementada, probada y publicada en GitHub.

**Estado de integración:** PR #5 abierto, pendiente de revisión y aprobación.

**Coordinación:** El integrante B se encuentra temporalmente ausente porque esta de viaje con la familia. Se contempla solicitar una revisión alternativa al integrante C.

**Siguiente paso:** Continuar con T4 y coordinar la integración de las ramas pendientes.



### Registro de avance — 4 de diciembre de 2026

**Responsable:** Integrante A.

**Tarea:** T4 — Captura de personas.

**Trabajo realizado:**

- Se revisaron las rutas `GET /api/personas` y `POST /api/personas` existentes en Flask.
- Se verificaron las validaciones de nombre, correo electrónico y formato JSON.
- Se comprobó el manejo de respuestas HTTP `200`, `201`, `400`, `409` y `503`.
- Se añadieron dos pruebas automatizadas en `codigo/tests/test_app.py`: `test_listar_personas` y `test_error_bd_personas`.
- Se ejecutó la suite completa de pruebas.

**Resultados:**

- 25 pruebas automatizadas aprobadas.
- `git diff --check` sin errores.
- No fue necesario modificar `codigo/app.py`.
- Las pruebas utilizaron SQLite en memoria, sin afectar MySQL.

**Archivos modificados:**

- `codigo/tests/test_app.py`
- `plantillas/Bitacora_equipo.md`

**Problemas pendientes:** Realizar la comprobación final de T4 con MySQL y completar la integración del equipo.

**Siguiente paso:** Verificar el funcionamiento de T4 con MySQL, registrar la evidencia y publicar los cambios en GitHub.

**Pruebas adicionales con MySQL:**

- Se verificó la conexión de Flask y SQLAlchemy con la base temporal `fullstack_salas_prueba`.
- `GET /api/personas`: respuesta HTTP 200 y listado correcto de personas.
- `POST /api/personas`: respuesta HTTP 201 y creación de una persona ficticia.
- Se comprobó el rechazo de un correo duplicado mediante HTTP 409.
- Se confirmó que `prueba.t4@example.org` aparece una sola vez, con ID 3.
- Se verificó que las secuencias Unicode utilizadas para representar acentos en JSON son válidas.
- No se modificó la base de datos principal `fullstack_salas`.

**Conclusión:** T4 cumple las comprobaciones funcionales realizadas y las 25 pruebas automatizadas finalizaron satisfactoriamente.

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


## Registro de avances — Integrante C (T6)

**Fecha:** 29 de noviembre de 2026.

**Terminado y comprobación que pasó:**
- Revisión de la función `crear_reserva()` del archivo `app.py`.
- Creación y almacenamiento de dos reservas válidas en MySQL.
- Comprobación de conflictos de persona y sala.
- Validación de horarios incorrectos, motivos demasiado cortos y personas inexistentes.
- Comprobación de disponibilidad y actualización del resumen diario.
- Verificación de dos reservas registradas y una ocupación diaria de 7.4 %.

**Código implementado:**
Se añadieron tres pruebas automáticas al archivo `tests/test_app.py`:

- `test_sala_inexistente`
- `test_conflictos_no_agregan_reservas`
- `test_reservas_en_dias_diferentes`

**Decisión técnica:** Conservar la lógica de creación de reservas del código base y ampliar su cobertura mediante pruebas adicionales.

**Resultado de las pruebas:** 26 pruebas superadas en 0.52 segundos, sin fallos.

**Bloqueo y mensaje observado:** Ningún fallo durante la ejecución de pytest. Los errores HTTP 400, 404 y 409 observados en las pruebas negativas verificadas fueron respuestas esperadas.

**Archivos modificados:** `codigo/tests/test_app.py` y `plantillas/Bitacora_equipo.md`.

**Conexión entre capas:** La interfaz envía solicitudes a Flask, que valida los datos y utiliza SQLAlchemy para almacenar las reservas en MySQL. Las restricciones de unicidad protegen contra conflictos.

**Siguiente acción:** Publicar la contribución, solicitar revisión del líder y continuar con las tareas restantes.


## Registro de avances — Integrante C (T7)

**Fecha:** 29 de noviembre de 2026.

**Contribución:** Mejoramiento de la interfaz visual del sistema de reservas de salas mediante CSS.

**Código implementado:**

- Encabezado con fondo azul oscuro.
- Fondo general gris claro.
- Formularios organizados en tarjetas con bordes redondeados.
- Mejoras de espacios, botones y campos de entrada.
- Estilos para pantallas pequeñas mediante media queries.
- Presentación destacada del resumen diario.

**Decisión técnica:** Conservar el código original y añadir 81 líneas de CSS, evitando interferir con las modificaciones de JavaScript y HTML de los demás integrantes.

**Archivos modificados:** `codigo/static/styles.css` y `plantillas/Bitacora_equipo.md`.

**Pruebas realizadas:** Consulta de horarios, visualización de reservas existentes y comprobación del resumen diario.

**Resultado de las pruebas automáticas:** 26 pruebas superadas en 0.41 segundos, sin fallos.

**Problemas pendientes:** Confirmar el diseño en pantallas pequeñas, completar la comprobación de navegación mediante teclado y solicitar revisión del líder.

**Siguiente acción:** Finalizar las pruebas visuales, publicar los cambios en GitHub y continuar con la T10.


## Registro de avances — Integrante C (T10)

**Fecha:** 29 de noviembre de 2026.

**Contribución:** Verificación del resumen diario y ampliación de las pruebas automáticas del sistema de reservas de salas.

**Código implementado:**

- `test_resumen_sin_reservas`
- `test_resumen_por_recurso`
- `test_resumen_fecha_invalida`

**Decisión técnica:** Conservar la lógica original del resumen diario y ampliar la cobertura de pruebas automáticas.

**Resultado:** 29 pruebas automáticas superadas en 0.45 segundos, sin fallos.

**Comprobación en MySQL:** Dos reservas de 27 bloques diarios, equivalentes a un 7.4 % de ocupación.

**Archivos modificados:**

- `codigo/tests/test_app.py`
- `plantillas/Plan_pruebas.md`
- `plantillas/Bitacora_equipo.md`

**Conexión entre capas:** Flask consulta las reservas mediante SQLAlchemy, calcula la ocupación diaria y devuelve los resultados en formato JSON para su presentación mediante JavaScript.

**Problemas pendientes:** Confirmar las evidencias de las pruebas manuales, coordinar la incorporación de la cuarta sala con el integrante A y realizar la revisión final del equipo.

**Siguiente acción:** Publicar la contribución en GitHub y solicitar la revisión e integración de las tareas del integrante C.

## Registro de integración final (5 de diciembre de 2026)

**Proyecto:** Sistema de Reserva de Salas (COMP2053).  
**Alcance:** Revisión e integración en `main` de las contribuciones de los integrantes B y C y de la corrección del integrante A. Se conservaron las ramas originales.

| PR | Tarea / responsable | Cambio registrado | Resultado |
|---|---|---|---|
| [#1](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/1) | T5 / B | Añadió cuatro pruebas de disponibilidad: nueve bloques por día, límite de 30 días, liberación de espacio tras cancelar e independencia entre salas. | Fusionado a `main` en `1c59b231`. |
| [#2](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/2) | T9 / B | Añadió el filtro por sala al listado y mantuvo el resumen diario sin ese filtro. En la integración se evitó que un fallo de carga dejara botones de cancelación de otra sala. | Integrado en `main` mediante el #6. |
| [#3](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/3) | T8 / B | Mejoró el manejo de errores de conexión y de respuestas HTTP o JSON inválidas. En la integración se conservan la hora y el motivo si falla la consulta de disponibilidad; la hora debe verificarse antes de reintentar. También se evita el envío duplicado mientras se guarda. | Sus commits están en `main` por el #6. El PR sigue abierto porque apunta a la rama del #2. |
| [#4](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/4) | T3, T6, T7 y T10 / C | Documentó la configuración local de Flask, MySQL y SQLAlchemy; añadió seis pruebas de reservas y del resumen diario, mejoras de CSS adaptable y actualizaciones a la bitácora y el plan de pruebas. Se resolvió el conflicto en `test_app.py` conservando las pruebas del #1 y del #4. | Integrado en `main` mediante el #6. |
| [#5](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/5) | T8 / A | Añadió una corrección para limpiar el aviso al recuperar la conexión. En la integración se separó el estado del listado de los errores del formulario, para no borrar una validación aún pendiente. | Sus commits están en `main` por el #6. El PR sigue abierto porque apunta a la rama del #3. |
| [#6](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/6) | Integración | Reunió los cambios de los PR #2 al #5 y aplicó las correcciones de revisión sin modificar las ramas de origen. | Fusionado a `main` en `d18a16f2`. |

**Comprobaciones:** Pasaron **33 pruebas de pytest con SQLite** (23 originales, cuatro del #1 y seis del #4). Se comprobaron filtro, cancelación, resumen, respuestas atrasadas, recuperación de errores y prevención de envíos duplicados con JavaScript en un DOM simulado y Flask en ejecución. Esta revisión de integración no ejecutó MySQL ni Safari; las evidencias manuales anteriores se conservan en las entradas del equipo.

## Revisión de la rama del líder (5 de diciembre de 2026)

- **T1:** Se localizaron el análisis de requisitos, los dos bocetos y el diagrama de datos en `documentacion/`.
- **T2:** Se verificó el cambio en `codigo/sql/salas.sql` que añade la Sala A104 y mantiene las tres tablas y las restricciones de la base. Se ejecutó el script en una base vacía con MariaDB 11.8.9: quedaron cuatro salas, se pudo guardar y cancelar una reserva en A104 y se rechazó un duplicado. Una base ya creada no recibe la sala automáticamente.
- **T4:** Se combinaron las dos pruebas de la API de personas con las 33 pruebas que ya tenía `main`. Pasaron las **35 pruebas de pytest con SQLite**. La comprobación previa con MySQL figura en la entrada del 4 de diciembre.
- **Bitácora:** Se conservaron las entradas del líder y los registros del integrante C y de la integración. Los estados históricos se dejaron como estaban al momento de cada entrada.

**Revisión cruzada del PR #8 (5 de diciembre de 2026):** El integrante C, a quien correspondía revisar el aporte del líder, no estuvo disponible. Tampoco fue posible coordinar una revisión alternativa con el integrante B antes de la entrega. El PR no cuenta con aprobación de otro integrante. Como evidencia técnica, pasaron 35 pruebas con SQLite y se verificó el SQL en una base nueva de MariaDB: se crearon las cuatro salas, se rechazó una reserva duplicada y se pudo cancelar una reserva en A104. Estas comprobaciones no sustituyen la revisión cruzada solicitada en la guía.
