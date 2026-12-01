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

## Sesión 3 (Partes G y H)  

## Sesión 4 (Partes I y J)
