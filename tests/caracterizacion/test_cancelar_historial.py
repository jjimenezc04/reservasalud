def test_especialidades_devuelve_tres_especialidades(cliente):
    respuesta = cliente.get("/especialidades")

    assert respuesta.status_code == 200

    especialidades = respuesta.json()

    esperadas = [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]

    assert especialidades == esperadas
