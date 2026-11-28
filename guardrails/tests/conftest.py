# -*- coding: utf-8 -*-
"""Configuracion minima de los tests de guardrails: sys.path + fixtures.

Las fixtures sinteticas son legitimas aqui: son pruebas unitarias, no datos
del proyecto (NH25). Los casos minimos se construyen con tmp_path.
"""
import os
import sys

CARPETA_TESTS = os.path.dirname(os.path.abspath(__file__))
CARPETA_GUARDRAILS = os.path.dirname(CARPETA_TESTS)
if CARPETA_GUARDRAILS not in sys.path:
    sys.path.insert(0, CARPETA_GUARDRAILS)

import pytest  # noqa: E402

RUTA_RULES = os.path.join(CARPETA_GUARDRAILS, "rules.yaml")
IDS_GH = [f"GH-{numero:02d}" for numero in range(1, 12)]


@pytest.fixture
def ruta_rules():
    """Ruta del registro conciliado real (rules.yaml)."""
    return RUTA_RULES


@pytest.fixture
def registro(ruta_rules):
    """Las 11 reglas del registro real, cargadas por el motor."""
    import engine
    return engine.cargar_registro(ruta_rules)


@pytest.fixture
def regla_por_id(registro):
    """Buscador de reglas reales del registro por id."""
    def _buscar(regla_id):
        for regla in registro:
            if regla["id"] == regla_id:
                return regla
        raise AssertionError(f"regla {regla_id} ausente en el registro")
    return _buscar
