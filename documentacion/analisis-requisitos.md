# COMP2053 — Proyecto Final
## T1: Análisis de requisitos

**Proyecto:** Sistema de Reservas de Salas  
**Opción seleccionada:** A — Reservas de salas  
**Responsable:** Integrante A — Líder del equipo  
**Tecnologías:** Python, Flask, MySQL, SQLAlchemy, HTML, CSS y JavaScript.

---

## 1. Descripción del problema

El proyecto consiste en desarrollar una aplicación web que permita administrar reservas de salas mediante un panel local.

El sistema estará dirigido a una persona operadora que registrará estudiantes y gestionará reservas utilizando información ficticia.

Uno de los problemas principales que se busca resolver es evitar que una misma sala sea reservada por diferentes estudiantes durante el mismo horario.

Además, el sistema debe impedir que un estudiante tenga dos reservas simultáneas, aunque correspondan a salas diferentes.

## 2. Objetivo general

Desarrollar una aplicación Fullstack que permita registrar estudiantes, consultar la disponibilidad de salas, crear y cancelar reservas, y generar resúmenes diarios mediante una interfaz web conectada a una base de datos MySQL.

## 3. Objetivos específicos

1. Registrar estudiantes utilizando su nombre y correo electrónico.
2. Mostrar las salas disponibles junto con su categoría.
3. Consultar los horarios disponibles y ocupados.
4. Permitir la creación de reservas de una hora.
5. Evitar conflictos de horarios entre estudiantes y salas.
6. Consultar las reservas registradas para una fecha determinada.
7. Permitir la cancelación de reservas que todavía no hayan comenzado.
8. Generar resúmenes diarios con cantidades y porcentajes de ocupación.
9. Presentar una interfaz accesible y adaptable a diferentes tamaños de pantalla.

## 4. Reglas del sistema

El sistema deberá cumplir las siguientes reglas establecidas por el profesor:

- Las reservas tendrán una duración exacta de 60 minutos.
- El horario disponible será de 8:00 a. m. a 5:00 p. m.
- El último bloque comenzará a las 4:00 p. m.
- Se permitirán reservas desde la fecha actual hasta 30 días después, inclusive.
- No se permitirán reservas de bloques que ya hayan comenzado.
- Una sala solamente podrá tener una reserva durante un mismo bloque.
- Una persona no podrá reservar dos salas durante el mismo bloque.
- Los nombres de estudiantes deberán contener entre 2 y 80 caracteres.
- Los correos electrónicos tendrán un máximo de 120 caracteres y deberán ser únicos.
- Los motivos de reserva deberán contener entre 5 y 200 caracteres.
- El sistema utilizará la zona horaria de Puerto Rico.
- Las cancelaciones eliminarán las reservas correspondientes.
- La base de datos tendrá exactamente tres tablas: `personas`, `recursos` y `reservas`.
- El catálogo inicial incluirá al menos cuatro salas ficticias.

## 5. Arquitectura del sistema

La aplicación utilizará una arquitectura por capas.

**HTML y CSS:** presentarán los formularios y la información al usuario.

**JavaScript:** permitirá realizar solicitudes asíncronas utilizando Fetch API, sin recargar completamente la página.

**Flask:** recibirá solicitudes HTTP, validará los datos y procesará las operaciones del sistema.

**SQLAlchemy:** permitirá que Flask interactúe con la base de datos mediante modelos y consultas.

**MySQL:** almacenará de manera persistente la información de estudiantes, salas y reservas.

## 6. Modelo de datos inicial

El sistema utilizará tres tablas:

**personas:** almacenará los identificadores, nombres y correos electrónicos de los estudiantes.

**recursos:** almacenará los identificadores, nombres y categorías de las salas.

**reservas:** relacionará a cada estudiante con una sala y registrará el inicio y motivo de su reserva.

Una persona podrá tener múltiples reservas en diferentes horarios.

Una sala también podrá tener múltiples reservas, siempre que correspondan a horarios distintos.

## 7. Historia de usuario

Como persona operadora, quiero reservar un recurso para un estudiante en una hora disponible, para evitar asignaciones duplicadas.

### Criterios de aceptación

1. El sistema registra una nueva reserva en la base de datos.
2. La aplicación muestra una confirmación de la operación.
3. La sala queda ocupada durante el horario reservado.
4. El sistema rechaza una segunda solicitud incompatible con la reserva existente.

## 8. Alcance y limitaciones

El sistema será un prototipo académico local que utilizará información ficticia.

No incluirá autenticación de usuarios, administración de capacidad de las salas ni funciones de mantenimiento completo del catálogo.

Las salas se incorporarán mediante el script SQL inicial.

El sistema no se utilizará como servicio público real de reservas.

## 9. Organización del desarrollo

El equipo estará compuesto por tres integrantes.

**Integrante A — Líder:** T1, T2, T4 y T12.

**Integrante B:** T5, T8, T9 y T11.

**Integrante C:** T3, T6, T7 y T10.

La distribución acordada incluye un intercambio de responsabilidades respecto a la propuesta inicial de la guía. Este acuerdo deberá quedar registrado en la bitácora.

Cada integrante trabajará en su propia rama de GitHub y sus cambios se integrarán mediante pull requests y revisión cruzada.

## 10. Preparación del entorno

El proyecto se desarrollará utilizando GitHub, VS Code, Python, Flask, SQLAlchemy y MySQL.

Las siguientes comprobaciones se realizaron en la computadora del integrante A:

- Python 3.14.4 instalado.
- MySQL 8.4.13 instalado.
- Servidor MySQL activo.
- Entorno virtual de Python creado.
- Dependencias del proyecto instaladas.
- Importación de Flask, Flask-SQLAlchemy y PyMySQL completada correctamente.
- Conexión administrativa a MySQL verificada.
- Repositorio GitHub configurado.
- Rama personal `feature/lider-sql` creada y publicada.

## 11. Próxima etapa

La Etapa 2 consistirá en estudiar, adaptar y ejecutar el archivo:

`codigo/sql/salas.sql`

Se crearán las tablas `personas`, `recursos` y `reservas`, incluyendo claves primarias, claves foráneas y restricciones de unicidad.

También se incorporará un cuarto recurso ficticio y se comprobará el funcionamiento de la base de datos.

## 12. Referencia

Guía oficial del Proyecto Final — COMP2053 Fullstack Development, secciones 3, 4, 5, 7 y 8.