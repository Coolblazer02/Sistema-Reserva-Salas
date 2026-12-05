# Registro de pruebas

Proyecto, motor y versión:
Python y dependencias:
Fecha, navegador y tamaño de pantalla:
Responsables:

| ID | Datos o acciones | Esperado | Observado | Pasó o pendiente | Evidencia | Responsable |
|---|---|---|---|---|---|---|
| P1 | | | | | | |
| P2 | | | | | | |
| P3 | | | | | | |
| P4 | | | | | | |
| P5 | | | | | | |
| P6 | | | | | | |
| P7 | | | | | | |
| P8 | | | | | | |
| P9 | | | | | | |
| P10 | | | | | | |
| P11 | | | | | | |
| P12 | | | | | | |
| P13 | | | | | | |
| P14 | | | | | | |
| Prueba propia | | | | | | |

## Defecto encontrado

Cómo reproducirlo:
Archivo o capa implicada:
Corrección:
Prueba repetida y resultado:

## Instalación por otro integrante

Quién la hizo:
Base nueva utilizada:
Pasos del README que debieron corregirse:
Resultado del recorrido completo:


## Pruebas adicionales — Integrante C (T10)

**Fecha:** 29 de noviembre de 2026.

| Prueba | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|
| Resumen sin reservas | Total y porcentaje en cero | Correcto | PASSED |
| Resumen por recurso | Dos reservas, 18 bloques y 11.1 % | Correcto | PASSED |
| Fecha incorrecta | HTTP 400 | HTTP 400 | PASSED |
| Solicitud sin fecha | HTTP 400 | HTTP 400 | PASSED |
| Regresión de pruebas automáticas | Todas las pruebas superadas | 29 de 29 en 0.45 segundos | PASSED |

**Herramienta utilizada:** pytest.

**Archivo:** `codigo/tests/test_app.py`.

**Observación:** Las pruebas automáticas utilizan una base de datos temporal con dos recursos. La consulta manual de MySQL mostró dos reservas de 27 bloques diarios, equivalentes a una ocupación de 7.4 %.