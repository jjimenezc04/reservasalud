"""Pruebas de integración de la API con dobles de prueba."""

from datetime import datetime

from fastapi.testclient import TestClient
from tests.unit.dobles import (
    NotificadorEspia,
    RelojFijo,
    RepositorioEnMemoria,
)

from citas_api.api.app import Dependencias, crear_app


def crear_cliente() -> TestClient:
    deps = Dependencias(
        RepositorioEnMemoria(),
        NotificadorEspia(),
        RelojFijo(datetime(2026, 11, 23, 9, 0)),
    )
    return TestClient(crear_app(deps))


def test_api_devuelve_404_cuando_la_cita_no_existe():
    cliente = crear_cliente()

    respuesta = cliente.delete("/citas/999")

    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "La cita no existe"}


def test_api_devuelve_422_cuando_los_datos_no_son_validos():
    cliente = crear_cliente()

    respuesta = cliente.post(
        "/citas",
        json={
            "paciente": "Paciente de prueba",
            "telefono": "600111222",
            "especialidad": "odontologia",
            "inicio": "2026-11-30T10:00:00",
        },
    )

    assert respuesta.status_code == 422
    assert respuesta.json() == {"detail": "Especialidad desconocida"}
