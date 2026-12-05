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
| T6 | C | Pendiente | 3 | Validación de reservas y tres pruebas automáticas adicionales | Funcional, pendiente de revisión |
| T7 | C | Pendiente | 3 | Mejoras de interfaz CSS y pruebas visuales | Pendiente de revisión final |
| T8 | | | 3 | | |
| T9 | | | 3 | | |
| T10 | C | Pendiente | 3 | Resumen diario y pruebas automáticas | Pendiente de revisión final |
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
