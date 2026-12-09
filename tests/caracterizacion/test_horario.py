from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("hora", "valida"),
    [
        ("07:45", False),
        ("08:00", True),
        ("08:15", True),
        ("09:00", True),
        ("09:10", False),
        ("19:15", True),
        ("19:30", True),
        ("19:45", False),
    ],
    ids=[
        "07:45-antes-apertura",
        "08:00-apertura",
        "08:15-despues-apertura",
        "09:00-horario-valido",
        "09:10-minuto-no-valido",
        "19:15-antes-cierre",
        "19:30-ultimo-inicio",
        "19:45-despues-ultimo-inicio",
    ],
)
def test_horario_de_citas(cliente, hora, valida):
    inicio = dia_laborable(hora=9)

    horas, minutos = map(int, hora.split(":"))
    inicio = inicio.replace(hour=horas, minute=minutos, second=0)

    r = cliente.post(
        "/citas",
        json=solicitud(inicio=inicio.isoformat()),
    )

    if valida:
        # Puede no haber profesional disponible en ese horario.
        assert r.status_code in (201, 409)
    else:
        assert r.status_code == 422


def test_no_se_permiten_citas_en_fin_de_semana(cliente):
    inicio = dia_laborable(hora=9)

    # Calculamos el sábado siguiente.
    sabado = inicio + timedelta(days=(5 - inicio.weekday()) % 7)
    sabado = sabado.replace(hour=9, minute=0, second=0)

    r = cliente.post(
        "/citas",
        json=solicitud(inicio=sabado.isoformat()),
    )

    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}


def test_cardiologia_a_las_1930(cliente):
    inicio = dia_laborable(hora=9).replace(
        hour=19,
        minute=30,
        second=0,
    )

    r = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio.isoformat(),
        ),
    )

    # La API permite iniciar la cita a las 19:30.
    # Si hay profesional disponible, termina a las 20:15.
    assert r.status_code in (201, 409)

    if r.status_code == 201:
        assert (
            r.json()["fin"]
            == inicio.replace(
                hour=20,
                minute=15,
            ).isoformat()
        )
