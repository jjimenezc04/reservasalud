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

## Entrada 2

- **Herramienta:**
ChatGPT (GPT-6)

- **Prompt (literal, copiado tal cual):**
No puedo fusionar el pull request porque sonarqube detecta como error que la linea sonar.projectKey tenga #gitignore, pero sin ella no puedo hacer el commit, como solucionarlo

- **Código recibido (el fragmento, o la ruta del archivo donde está):**
Propuesta de exclusión específica del falso positivo de Gitleaks mediante .gitleaksignore.

- **Dónde lo usé (parte, archivo o pregunta):**
En la configuración de Gitleaks del repositorio, para evitar el falso positivo en sonar-project.properties.

- **Propósito (para qué lo necesitaba):**
Permitir los commits sin que Gitleaks bloquee el identificador público sonar.projectKey.

- **Qué hace (con mis palabras; línea a línea si es corto):**
Añade el fingerprint concreto del falso positivo a .gitleaksignore, sin excluir el análisis del resto de secretos del proyecto.

- **Evidencia de ejecución:**
Salida del hook pre-commit run gitleaks --all-files
