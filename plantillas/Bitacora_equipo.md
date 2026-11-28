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

**Nombre:** [Nombre del integrante A]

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
