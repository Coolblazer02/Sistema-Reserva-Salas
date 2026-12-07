# Entrega del equipo

Completen esta ficha en el repositorio del equipo antes de etiquetar la versión final. [04 · Entrega del proyecto](../instrucciones/04-ENTREGA.md)

- Proyecto e integrantes: Sistema de Reserva de Salas (opción A, COMP2053). Víctor Concepción Ríos (A, líder), Obed Mercado (B) y William Ruiz (C).
- URL del repositorio GitHub: [Coolblazer02/Sistema-Reserva-Salas](https://github.com/Coolblazer02/Sistema-Reserva-Salas)
- Etiqueta: v1.0-entrega
- Después del último commit, indiquen su SHA en el espacio de entrega del curso junto con la URL y la etiqueta.
- Enlace al video con demo: [Video de demostración en YouTube](https://youtu.be/kRUQt5bXXZo)
- Ruta o enlace al resumen.pptx: [resumen.pptx](../presentacion/resumen.pptx)
- Transcripción y subtítulos: [transcripcion.txt](../presentacion/transcripcion.txt). [Subtítulos en español en el video de YouTube](https://youtu.be/kRUQt5bXXZo).
- Motor y versión probados: MySQL 8.4.13 en Ubuntu, documentado en la bitácora. En la instalación existente, Víctor verificó que A104 aparecía en el selector, creó y canceló una reserva y comprobó que el bloque volvió a estar libre. Pasaron 35 pruebas automatizadas en SQLite en memoria. El script SQL se verificó por separado en una base nueva de MariaDB 11.8.9.
- Resultado de instalación desde una copia nueva: No se verificó la instalación completa desde una copia nueva por otra persona. La prueba manual de la aplicación en Ubuntu usó una instalación existente. Consulta el [README](../README.md) para reproducir la instalación.

| Integrante | Pull request técnico | Revisión a otra persona | Evidencia en bitácora |
|---|---|---|---|
| Víctor Concepción Ríos (A) | [#8: T1, T2 y T4](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/8) | [Revisión de T9 de Obed, PR #2](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/2#pullrequestreview-6123734894) | [Aportes del líder y pruebas](Bitacora_equipo.md) |
| Obed Mercado (B) | [#1: T5](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/1), [#2: T9](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/2), [#3: T8](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/3) | No se encontró una revisión cruzada de otro integrante documentada en los PR consultados. | [Integración de T5, T8 y T9](Bitacora_equipo.md) |
| William Ruiz (C) | [#4: T3, T6, T7 y T10](https://github.com/Coolblazer02/Sistema-Reserva-Salas/pull/4) | No se encontró una revisión cruzada de otro integrante documentada en los PR consultados. | [Implementación y pruebas del integrante C](Bitacora_equipo.md) |

El PR #8 del líder se integró sin aprobación de otro integrante. El motivo y las comprobaciones técnicas quedaron registrados en la [bitácora](Bitacora_equipo.md).
