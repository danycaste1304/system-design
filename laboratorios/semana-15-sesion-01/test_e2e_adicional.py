"""Otra prueba de punta a punta para ReservaU."""

import pytest

from entorno_e2e import NavegadorSimulado


@pytest.mark.e2e
def test_cancelar_libera_cupo_desde_el_navegador():
    navegador = NavegadorSimulado()
    navegador.iniciar_sesion("ana")

    for numero in range(3):
        respuesta = navegador.reservar(f"r{numero}", "2026-11-17")
        assert respuesta["estado"] == 201

    respuesta = navegador.reservar("r3", "2026-11-18")
    assert respuesta == {"estado": 409, "cuerpo": {"error": "cupo semanal agotado"}}

    assert navegador.cancelar("r0", 3000)["estado"] == 200
    assert navegador.reservar("r3", "2026-11-18")["estado"] == 201
    assert navegador.ver_puntos() == 0
