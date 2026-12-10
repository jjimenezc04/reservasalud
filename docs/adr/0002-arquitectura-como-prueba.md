# ADR-0002: Arquitectura como prueba automatizada

- **Estado:** Aceptada
- **Decisión:** Utilizar Import Linter para verificar la arquitectura de `citas_api`.

## Contexto

La arquitectura hexagonal establece restricciones sobre las dependencias entre capas. Una revisión manual no garantiza que se mantengan con el tiempo.

## Decisión

Incorporar Import Linter como control automatizado para comprobar:
- El orden de dependencias entre capas.
- Que el dominio no importe frameworks ni infraestructura.
- Que la aplicación no dependa directamente de tecnologías externas.

## Alternativas consideradas

- **Revisión manual:** sencilla, pero depende de que los revisores detecten todos los incumplimientos.
- **Prueba propia con `ast`:** permite analizar imports, pero requiere desarrollar y mantener código específico.
- **Import Linter:** ofrece contratos declarativos y muestra las cadenas de dependencias que incumplen las reglas.

Se elige Import Linter por su sencillez y mantenimiento reducido.

## Validación

La prueba de fuego consistió en añadir temporalmente `import smtplib` y `from sqlalchemy import text` a `dominio/modelos.py`.

El resultado fue:
- Contrato de capas: **KEPT**.
- Contrato del dominio: **BROKEN**.
- Contrato de aplicación: **BROKEN**.

Se detectaron los dos imports prohibidos y sus cadenas de dependencias desde la aplicación. Tras guardar la evidencia, se restauró el archivo original.

## Riesgos aceptados

La configuración podría debilitarse si se añaden excepciones mediante `ignore_imports` sin justificación. Cualquier excepción deberá documentarse y revisarse mediante Pull Request.

## Consecuencias

La arquitectura pasa a verificarse automáticamente. Los incumplimientos se detectan durante el desarrollo, antes de integrar cambios en la rama principal.
