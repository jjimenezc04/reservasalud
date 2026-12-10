# ADR-0003: Eliminar python-multipart

- **Estado:** Aceptada
- **Fecha:** 10/12/2026

## Contexto

Trivy detectó cuatro vulnerabilidades altas asociadas a `python-multipart==0.0.17`, incluida la CVE-2024-53981.

Se comprobó que el código de ReservaSalud no utiliza esta dependencia mediante una búsqueda de referencias a `multipart`, `Form()` y `UploadFile` en `src/`. Además, `pip show` indicó que ningún paquete instalado la requería.

La dependencia se había incorporado para una funcionalidad de subida de justificantes médicos que está aplazada.

## Opciones consideradas

1. **Actualizar la dependencia:** instalar una versión corregida, aunque actualmente no existe ninguna funcionalidad que necesite el paquete.
2. **Eliminar la dependencia:** retirar el paquete de `requirements.in` y regenerar `requirements.txt`, reduciendo la superficie de ataque.
3. **Aceptar el riesgo:** mantener la versión vulnerable y documentar temporalmente la excepción.

## Decisión

Se decide eliminar `python-multipart` de `requirements.in` y regenerar `requirements.txt` mediante `pip-compile`.

También se desinstala del entorno virtual y se reinstalan las dependencias definidas en el archivo actualizado.

La decisión se basa en que la dependencia no se utiliza y su funcionalidad asociada no forma parte del alcance actual del proyecto.

## Consecuencias

- Se elimina una dependencia innecesaria y vulnerable.
- Se reduce la superficie de ataque y el mantenimiento del proyecto.
- Se actualiza el conjunto de dependencias bloqueadas en `requirements.txt`.
- La futura funcionalidad de subida de justificantes requerirá incorporar de nuevo una dependencia adecuada, actualizada y revisada.
- Se deben ejecutar las pruebas para verificar que la eliminación no afecta al comportamiento existente.
