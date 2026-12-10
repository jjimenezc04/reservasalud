# Plan de ACS · ReservaSalud · v0.0 (plantilla)

<!--
Estructura de las diapositivas 3.8.3 (contenido mínimo de cada sección) y 3.8.4
(extracto del plan v3.2 de ReservaSalud) del Tema 3.
Este documento explica el QUÉ y el PORQUÉ. El CÓMO ejecutable vive en el repositorio:
.github/workflows/, .pre-commit-config.yaml, pyproject.toml, sonar-project.properties...
Cada cambio de este plan se hace por Pull Request, como el código.
-->

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 1.0 | 10-12-2026 | Jorge Jimenez Cano | Implantación de G0–G3 y actualización de métricas de calidad |

## 1. Propósito, alcance y contexto  ·  Lab 2
<!-- Producto, usuarios, características críticas ISO/IEC 25010 y requisitos de calidad medibles. -->
ReservaSalud es una API desarrollada con FastAPI que permite gestionar las citas médicas de una clínica. Sus principales usuarios son los pacientes y el personal administrativo y sanitario de la clínica.

## 2. Marco normativo  ·  Lab 2
<!-- RGPD (datos de salud), CRA o NIS2 (y por qué), ENS si aplica, AI Act para la IA de huecos. -->
ReservaSalud maneja datos personales y datos relativos a la salud, considerados categorías especiales por el artículo 9 del RGPD.
Esto implica:
- Pruebas: utilizar datos ficticios o anonimizados, nunca datos reales de pacientes.
- Registros (logs): evitar almacenar nombres, teléfonos o información médica innecesaria.
- Prompts a la IA: no introducir nombres, teléfonos, historiales médicos ni otros datos identificativos de pacientes.
- Seguridad: limitar el acceso a los datos, proteger las comunicaciones y aplicar medidas de conservación y eliminación adecuadas.
- Tratamiento: disponer de una base jurídica válida conforme a los artículos 6 y 9 del RGPD.

## 3. Organización y roles  ·  Lab 2
<!-- Quién decide qué: RACI mínimo, CODEOWNERS, revisor asignado. -->
Asignación de personas:
- Autor: Jorge Jimenez Cano
- Revisor asignado: Pedro Lopez Martinez
- Profesor (Tech Lead): Richard Lopez Aviles

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error)  ·  Lab 5
<!-- Se completa en el Lab 5. -->

## 5. Estándares y Definition of Done  ·  Lab 2
<!-- Estilo, revisión, documentación y criterios de aceptación de un PR. -->
Para garantizar la calidad, mantenibilidad y seguridad de ReservaSalud, todos los cambios deberán cumplir los siguientes estándares:

Estándares de desarrollo:
    Seguir las convenciones de estilo de Python (PEP 8).
    Utilizar Ruff para detectar errores y problemas de calidad del código.
    Mantener una complejidad ciclomática razonable en las funciones.
    Evitar código duplicado y consultas SQL vulnerables a inyección.
    Utilizar consultas parametrizadas y gestionar correctamente las excepciones.
    No incluir contraseñas, credenciales ni datos personales reales en el código.
Revisión y documentación
    Todo cambio deberá realizarse mediante una rama independiente y una Pull Request (PR).
    Cada PR deberá ser revisada por un compañero antes de su aprobación.
    Documentar los cambios relevantes y las decisiones técnicas.
    Mantener actualizados los requisitos y las pruebas asociadas.
    Registrar el uso de herramientas de IA cuando corresponda.


## 6. Estrategia de pruebas  ·  Lab 2 (inicio) y Lab 3
<!-- Pirámide, tipos de prueba, cobertura, mutación, datos y entornos. -->

## 7. Quality Gates  ·  Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)
<!-- Para cada gate: criterio, umbral, acción (hard/soft), responsable y evidencia (diapositivas 3.4.2 y 3.4.3). -->

## 8. Seguridad y cadena de suministro  ·  Lab 2 y Lab 4
<!-- SAST, SCA, secretos y plazos de corrección por severidad. -->

## 9. Despliegue y gestión de cambios  ·  Lab 4

## 10. Observabilidad e incidentes  ·  Lab 5

## 11. Fiabilidad y resiliencia  ·  Lab 5

## 12. Métricas e informes  ·  Lab 2 (línea base) y Lab 5
| Métrica | Línea base | v1.0.0 |
|---|---:|---:|
| Complejidad ciclomática máxima V(G) | 13 | 8 |
| Pruebas automatizadas | 31 | 31 (20 de caracterización y 11 unitarias) |
| Vulnerabilidades detectadas | 8 | 0 |
| Ratio de deuda técnica (SonarQube) | 20% | 0.7% |

## 13. Riesgos  ·  Lab 2
<!-- Riesgos de calidad identificados, probabilidad, impacto y mitigación. -->
| Riesgo identificado | Probabilidad | Impacto | Medida de mitigación |
|---|---|---|---|
| Alta complejidad ciclomática en `reservar` (13) | Alta | Alto | Dividir la función en métodos más pequeños y añadir pruebas unitarias. |
| Concentración de cambios en `servicio_citas.py` | Alta | Alto | Repartir responsabilidades y fomentar revisiones entre compañeros. |
| Dependencia excesiva de una persona para mantener el código (bus factor bajo) | Alta | Alto | Documentar el código y realizar revisiones cruzadas. |
| Posible inyección SQL en `historial` | Media | Alto | Sustituir la interpolación de cadenas por consultas parametrizadas. |
| Gestión de errores y excepciones mejorable | Media | Medio | Aplicar un tratamiento uniforme de excepciones y validaciones. |
| Exposición accidental de datos personales | Media | Alto | Utilizar datos ficticios en pruebas y evitar información sensible en registros y herramientas de IA. |
| Fallos en el envío de notificaciones SMS | Media | Medio | Gestionar errores SMTP y añadir pruebas de integración con Mailpit. |
| Ausencia de pruebas suficientes para casos límite | Alta | Alto | Ampliar las pruebas de caracterización y regresión. |

## 14. Mejora continua y revisión  ·  Lab 2
<!-- Frecuencia de revisión, quién aprueba y dónde queda el historial. -->
Se establece un proceso de revisión continua para garantizar que ReservaSalud evoluciona manteniendo la calidad del código, la seguridad y la funcionalidad.

Frecuencia de revisión
- En cada cambio: revisión del código, ejecución de Ruff y pruebas automatizadas.
- En cada Pull Request: revisión por un compañero antes de integrar los cambios.
- Al finalizar cada laboratorio: revisión de métricas de calidad, complejidad ciclomática, cobertura de pruebas y vulnerabilidades.
- Al finalizar cada hito: evaluación general de los riesgos y actualización de la documentación.
Responsables de aprobación
- Autor: implementa los cambios y comprueba que cumplen los criterios de aceptación.
- Revisor asignado: verifica el código, las pruebas y el cumplimiento de los estándares.
- Profesor (Tech Lead): supervisa las decisiones técnicas y valida el cumplimiento de los objetivos del laboratorio.

Registro y seguimiento

El historial de cambios y decisiones quedará registrado en:
- Git: commits, ramas e historial de modificaciones.
- GitHub: Pull Requests, revisiones, incidencias y aprobaciones.
- SonarQube Cloud: métricas de calidad, complejidad y análisis de seguridad.
- Documentación del proyecto: bitácora de sesiones, evidencias y decisiones técnicas.
