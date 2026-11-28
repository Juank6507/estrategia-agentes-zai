# -*- coding: utf-8 -*-
"""Gauntlet de la E: cada regla del registro despacha y resuelve un caso
minimo sintetico coherente con sus params (fixtures tmp_path; los datos
sinteticos son legitimos en pruebas unitarias, NH25)."""
import pytest

import engine
import validators

CASOS_MINIMOS = {
    "GH-01": ("git status", None),
    "GH-02": ("download/entrega.zip", {"operacion": "entrega"}),
    "GH-03": (None, {"modificados": ["a.py"], "incluidos": ["a.py"]}),
    "GH-05": (None, {"evidencias": {"tests_dos_entornos": {"presente": True,
                                                           "fuente": "salidas con timestamps"}}}),
    "GH-06": (None, {"esperadas": ["guardrails/", "meta/"], "presentes": ["guardrails/", "meta/"]}),
    "GH-07": (None, {"evidencias": {"gauntlet_verde": {"presente": True, "fuente": "consola",
                                                       "ejecucion": "exit 0"}}}),
    "GH-08": (None, {"evidencias": {"contraste_workspace_limpio": {"presente": True,
                                                                   "fuente": "salidas"}}}),
    "GH-09": ("cambio quirurgico de una linea", None),
    "GH-10": ("valor leido de config externa con ruta relativa", None),
    "GH-11": ("datos reales del repositorio del proyecto", None),
}


def _caso_gh04(regla_por_id, tmp_path):
    existente = "historia\n"
    protegido = tmp_path / "worklog_EP.md"
    protegido.write_text(existente + "### sesion nueva\n", encoding="utf-8")
    contexto = {"operacion": "escritura", "contenido_existente": existente,
                "contenido_propuesto": protegido.read_text(encoding="utf-8")}
    return protegido.name, contexto


@pytest.mark.parametrize("regla_id", [f"GH-{numero:02d}" for numero in range(1, 12)])
def test_despacho_y_caso_minimo_de_cada_regla(regla_por_id, regla_id, tmp_path):
    regla = regla_por_id(regla_id)
    # el despacho no lanza KeyError: el validador declarado existe en validators.py
    assert callable(getattr(validators, regla["validador"], None)), regla_id
    assert regla["validador"] in engine.VALIDADORES, regla_id
    if regla_id == "GH-04":
        objetivo, contexto = _caso_gh04(regla_por_id, tmp_path)
    else:
        objetivo, contexto = CASOS_MINIMOS[regla_id]
    veredicto = engine.validar(regla, objetivo, contexto)
    # el caso minimo es coherente con los params: no produce bloqueo
    assert veredicto.estado in ("OK", "DUDA"), (regla_id, veredicto.mensaje)
