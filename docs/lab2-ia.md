He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E029
## Entrada 1

- **Herramienta:**
ChatGPT (GPT-6)

- **Prompt (literal, copiado tal cual):**
Explica por qué convertís la arquitectura en una prueba, qué alternativas había (revisión manual, una prueba propia con el módulo ast…) y qué riesgo aceptáis (por ejemplo, que alguien añada excepciones con ignore_imports sin justificarlo).
- **Código recibido (el fragmento, o la ruta del archivo donde está):**
Borrador del documento `docs/adr/0002-arquitectura-como-prueba.md`, con los apartados de contexto, decisión, alternativas consideradas, validación, riesgos aceptados y consecuencias.

- **Dónde lo usé (parte, archivo o pregunta):**
Paso H.2. Archivo `docs/adr/0002-arquitectura-como-prueba.md`.

- **Propósito (para qué lo necesitaba):**
Documentar la decisión de utilizar Import Linter como prueba automatizada de la arquitectura hexagonal, incluyendo las alternativas consideradas y los riesgos aceptados.

- **Qué hace (con mis palabras; línea a línea si es corto):**
Resume y estructura la decisión arquitectónica. Explica por qué se automatiza la comprobación de dependencias entre capas, compara Import Linter con la revisión manual y una prueba propia basada en `ast`, documenta el resultado de la prueba de fuego y señala el riesgo de introducir excepciones sin justificar.

- **Evidencia de ejecución:**
Conversación con ChatGPT en la que se generó el borrador resumido de la ADR. La validación técnica se acredita con la evidencia `docs/evidencias/lab2/E11a_*.txt`, que recoge la ejecución de Import Linter con dos contratos rotos intencionadamente.
