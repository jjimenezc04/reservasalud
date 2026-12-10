"""Pruebas unitarias de los casos de uso, sin infraestructura real."""

from datetime import datetime, timedelta

import pytest
from tests.unit.dobles import (
    NotificadorEspia,
    RelojFijo,
    RepositorioEnMemoria,
)

from citas_api.aplicacion.citas import (
    CancelarCita,
    ConsultarHistorial,
    ReservarCita,
)
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    OperacionNoPermitida,
    SinDisponibilidad,
)

AHORA = datetime(2026, 11, 23, 9, 0)
LUNES_10 = "2026-11-30T10:00:00"


@pytest.fixture
def repo():
    return RepositorioEnMemoria()


@pytest.fixture
def espia():
    return NotificadorEspia()


@pytest.fixture
def reservar(repo, espia):
    return ReservarCita(repo, espia, RelojFijo(AHORA))


@pytest.fixture
def cancelar(repo, espia):
    return CancelarCita(repo, espia, RelojFijo(AHORA))


def test_reserva_asigna_primer_profesional_libre_y_notifica(reservar, espia):
    cita = reservar("Paciente Uno", "600 111 222", "dermatologia", LUNES_10)

    assert (cita.id, cita.profesional.nombre) == (1, "Dr. Pablo Santos")
    assert cita.fin == datetime(2026, 11, 30, 10, 30)
    assert espia.enviados == [
        (
            "600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]


def test_segunda_reserva_a_la_misma_hora_va_al_siguiente(reservar):
    reservar("A", "600111222", "dermatologia", LUNES_10)

    segunda = reservar("B", "600111333", "dermatologia", LUNES_10)

    assert segunda.profesional.id == 5


def test_sin_profesionales_libres_no_reserva_ni_notifica():
    repo_sin_profesionales = RepositorioEnMemoria(profesionales=[])
    espia = NotificadorEspia()
    reservar_sin_profesionales = ReservarCita(repo_sin_profesionales, espia, RelojFijo(AHORA))

    with pytest.raises(SinDisponibilidad):
        reservar_sin_profesionales("Paciente", "600111222", "dermatologia", LUNES_10)

    assert espia.enviados == []


def test_cancelar_cita_inexistente_lanza_error(cancelar):
    with pytest.raises(CitaNoEncontrada):
        cancelar(999)


def test_cancelar_cita_pasada_lanza_error(repo, espia):
    reservar_cita = ReservarCita(repo, espia, RelojFijo(AHORA))
    cita = reservar_cita("Paciente", "600111222", "dermatologia", LUNES_10)

    reloj_pasado = RelojFijo(datetime(2026, 12, 1, 10, 0))
    cancelar_con_reloj_pasado = CancelarCita(repo, espia, reloj_pasado)

    with pytest.raises(OperacionNoPermitida):
        cancelar_con_reloj_pasado(cita.id)


@pytest.mark.parametrize(
    ("minutos_antes", "permitida"),
    [
        (24 * 60 + 1, True),  # 24 horas y 1 minuto
        (24 * 60, True),  # exactamente 24 horas
        (24 * 60 - 1, False),  # 23 horas y 59 minutos
    ],
)
def test_regla_antelacion_cancelacion(minutos_antes, permitida):
    repo = RepositorioEnMemoria()
    espia = NotificadorEspia()

    # Reservar la cita con un reloj anterior al inicio de la cita.
    inicio = AHORA + timedelta(days=3)
    inicio_texto = inicio.isoformat()

    cita = ReservarCita(repo, espia, RelojFijo(AHORA))(
        "Paciente", "600111222", "dermatologia", inicio_texto
    )

    momento_cancelacion = inicio - timedelta(minutes=minutos_antes)
    cancelar_cita = CancelarCita(repo, espia, RelojFijo(momento_cancelacion))

    if permitida:
        cancelada = cancelar_cita(cita.id)
        assert cancelada.estado == "cancelada"
    else:
        with pytest.raises(OperacionNoPermitida):
            cancelar_cita(cita.id)


def test_consultar_historial_devuelve_citas_del_telefono(repo, espia):
    reservar_cita = ReservarCita(repo, espia, RelojFijo(AHORA))
    reservar_cita("Paciente", "600 111 222", "dermatologia", LUNES_10)

    historial = ConsultarHistorial(repo)("600111222")

    assert len(historial) == 1
    assert historial[0].telefono == "600111222"
