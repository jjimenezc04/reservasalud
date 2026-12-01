# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)
joji@DESKTOP-S4CUC6B:~ ()$ python3 --version
Python 3.12.3
joji@DESKTOP-S4CUC6B:~ ()$ git --version
git version 2.43.0
joji@DESKTOP-S4CUC6B:~ ()$ gh --version | head -1
gh version 2.45.0 (2025-07-18 Ubuntu 2.45.0-1ubuntu0.3)
joji@DESKTOP-S4CUC6B:~ ()$ gh auth status
github.com
  ✓ Logged in to github.com account jjimenezc04 

Leed la sección 4.5. ¿Qué diferencia hay, en la nota, entre copiar una función de una IA y declararlo bien, y dejar que un agente haga vuestros commits? ¿Por qué creéis que la política distingue así los dos casos?

Copiar una función generada por una IA y declararlo correctamente significa utilizarla como herramienta, reconociendo su ayuda y asumiendo la responsabilidad del código. En cambio, dejar que un agente haga los commits implica delegarle una parte del trabajo y la autoría del proceso.

Evidencia mailpit:
From	<avisos@reservasalud.test>
To	<34600111222@sms.reservasalud.test>
Subject	Cita confirmada
Date	Mon, 30 Nov 2026, 8:14 pm (616 B)

Reglas de negocio de reservar
- La especialidad debe existir en DURACIONES. HTTP 422: "Especialidad desconocida".
- El paciente y el teléfono son obligatorios. HTTP 422: "Faltan datos del paciente".
- El teléfono debe contener solo dígitos (admitiendo + inicial) y tener al menos 9 dígitos. HTTP 422: "Teléfono no válido".
- La fecha debe tener un formato válido. HTTP 422: "Fecha no válida".
- No se permiten reservas en el pasado. HTTP 422: "No se puede reservar en el pasado".
- No se permiten citas en fines de semana. HTTP 422: "La consulta no abre en fin de semana".
- Las citas deben comenzar en intervalos de 15 minutos y sin segundos. HTTP 422: "Las citas empiezan cada 15 minutos".
- El horario de consulta es de 08:00 a 19:30. HTTP 422: "Fuera del horario de consulta".
- Debe haber un profesional disponible de la especialidad solicitada. HTTP 409: "No hay profesionales libres".
Reglas de negocio de cancelar
- La cita debe existir. HTTP 404: "La cita no existe".
- La cita debe estar activa. HTTP 409: "La cita ya estaba cancelada".
- No se pueden cancelar citas que ya han pasado. HTTP 409: "La cita ya ha pasado".
- La cancelación debe realizarse con al menos 24 horas de antelación. HTTP 409: "Solo se puede cancelar con 24 horas de antelación".


Lines of Code (Overview)   431 Lines of code
Maintainability rating y número de issues   A y  10 issues
Technical Debt      1h29min
Technical Debt Ratio    0.7%
Security issues y Security Hotspots     7 y 0
Duplications        0.0%

1 Pregunta. ¿Cuántos caminos independientes tiene cancelar y cuántas pruebas necesita como mínimo para cubrirlos? 
Hay 5 caminos asi que hacen falta 5 pruebas

2 Datos. El código de cancelar en servicio_citas.py. Unidad: número de decisiones (predicados) y número de caminos. 
4

4 Sustitución. Contad los if de cancelar y escribid P. V(G) = P + 1 = 5

5 Comprobación de sentido. Una función sin ninguna decisión tiene V(G) = 1: un único camino. Vuestro resultado debe coincidir con el que Ruff informa para cancelar. 
Ruff dice que hay 5, coincidiendo con lo calculado

6 Interpretación y decisión. Por tanto, cancelar necesita al menos V(G) pruebas para recorrer sus caminos. ¿Cuántas de ellas podéis escribir hoy sin controlar el reloj? (Pista: mirad qué compara con datetime.now().)
Hacen falta 5 pruebas, se pueden escribir las que no dependan de controlar el reloj, pero las pruebas de citas pasadas o con menos de 24 horas requieren controlar o simular la fecha y hora.

Archivo	Cambios (commits)	Suma de V(G) de sus funciones	Cambios × V(G)
src/citas_api/servicio_citas.py	    10	22	220
src/citas_api/main.py	3	

¿Qué severidad le habéis asignado y por qué? Según el plan de ReservaSalud (Tema 3, §3.8.4, pág. 155:crítica 48 h · alta 7 días), ¿de cuánto tiempo disponéis para corregirla? ¿La detectó SonarQube en C.1, y cómo la clasificó?
Severidad media, y sonarQube la detectó y la clasifico como grave. 

## Sesión 2 (Partes D a F)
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
| **Consultas N+1:** se consulta el nombre del profesional individualmente para cada cita. | **Correcto** | Dentro del bucle que recorre las citas se ejecuta otra consulta SQL para obtener el nombre del profesional. Esto genera consultas adicionales por cada registro. |
| **Responsabilidad única (SOLID):** `ServicioCitas` concentra demasiadas responsabilidades. | **Correcto** | La clase inicializa tablas, valida datos, gestiona reservas y cancelaciones, consulta historiales y envía notificaciones. Son responsabilidades diferentes que podrían separarse. |

## Sesión 3 (Partes G y H)  

## Sesión 4 (Partes I y J)
