Paso F.1 
issue (blocking): `reservar()` concentra demasiadas responsabilidades.

El método valida los datos del paciente, comprueba las reglas de
negocio, busca profesionales disponibles, inserta la cita en la
base de datos y envía la notificación SMS.
Esto incumple el principio de responsabilidad única (SRP), ya que
la clase y el método tienen demasiados motivos para cambiar.
Además, dificulta las pruebas unitarias y el mantenimiento.
Propuesta: separar la validación de datos, la comprobación de
disponibilidad, la persistencia y el envío de notificaciones en
métodos o servicios independientes.

suggestion (non-blocking): `DURACIONES` obliga a modificar el
código cada vez que se incorpora una nueva especialidad.
La duración de cada consulta está definida mediante un diccionario
estático y la lógica de reserva depende directamente de esos valores.
Esto dificulta extender el sistema sin modificar la implementación
existente.
Propuesta: encapsular las reglas de cada especialidad en una
estructura configurable o en objetos que implementen una misma
interfaz, de forma que añadir especialidades no requiera modificar
la lógica principal de reserva.

issue (blocking): `ServicioCitas` depende directamente de la
implementación concreta del envío de notificaciones mediante SMTP.
La lógica de negocio está acoplada a un mecanismo externo de
comunicación. Esto dificulta sustituir el proveedor de correo o
SMS y obliga a utilizar dependencias reales o configuraciones
específicas durante las pruebas.
Propuesta: definir una abstracción para el envío de notificaciones
e inyectarla en `ServicioCitas`. Así se podrían utilizar distintas
implementaciones, como SMTP, otro proveedor o un mock para pruebas.

PASO F.3
| ✎ Comentario de la IA (resumido) | ✎ Clasificación | ✎ Prueba que lo demuestra |
|---|---|---|
| **Solapamiento de citas:** solo comprueba si existe otra cita con el mismo inicio, sin detectar intervalos parcialmente solapados. | **Correcto** | La consulta de disponibilidad compara únicamente la fecha y hora de inicio. Una cita de cardiología de 45 minutos podría coincidir parcialmente con otra que empiece 15 minutos después. |
| **Fechas con zona horaria:** posible error al comparar fechas con y sin zona horaria. | **Correcto** | `datetime.fromisoformat()` acepta fechas con zona horaria, mientras que `datetime.now()` devuelve una fecha sin ella. Compararlas puede producir `TypeError`. |
| **Reserva concurrente:** dos solicitudes pueden asignar simultáneamente el mismo profesional. | **Correcto** | La búsqueda de disponibilidad y la inserción son operaciones separadas. Dos solicitudes concurrentes podrían encontrar al mismo profesional libre antes de insertar sus respectivas citas. |
| **Notificaciones SMTP:** si falla el envío, la operación ya puede estar guardada en la base de datos. | **Correcto** | La inserción o actualización se realiza antes del envío de la notificación. Si SMTP falla, la operación puede quedar persistida aunque la API devuelva un error. |
| **Horario y duración:** no se comprueba que la cita termine dentro del horario permitido y se duplica la duración de cardiología. | **Correcto** | La validación comprueba la hora de inicio, pero no el final de la consulta. Además, la duración de cardiología aparece definida en `DURACIONES` y también se utiliza mediante una condición específica. |
| **Validación de entrada:** no se controla que `inicio` sea una cadena válida antes de llamar a `fromisoformat()`. | **Correcto** | Si `inicio` es `None` o tiene un tipo incorrecto, `datetime.fromisoformat()` puede lanzar `TypeError`, que no está cubierto por una captura exclusiva de `ValueError`. |
| **Privacidad y acceso al historial:** consultar por teléfono podría permitir acceder a datos de otros pacientes. | **Discutible** | El método `historial()` busca las citas mediante el teléfono, pero para confirmar una vulnerabilidad hay que revisar también las rutas de `main.py` y comprobar si existe autenticación y autorización. |
| **Consultas N+1:** se consulta el nombre del profesional individualmente para cada cita. | **Discutible** | Dentro del bucle que recorre las citas se ejecuta otra consulta SQL para obtener el nombre del profesional. Esto genera consultas adicionales por cada registro. |
| **Responsabilidad única (SOLID):** `ServicioCitas` concentra demasiadas responsabilidades. | **Correcto** | La clase inicializa tablas, valida datos, gestiona reservas y cancelaciones, consulta historiales y envía notificaciones. Son responsabilidades diferentes que podrían separarse. |