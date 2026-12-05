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