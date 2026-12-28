# -*- coding: utf-8 -*-
"""Cerradura v2.1: el motor (fase embarque) y el empaquetador (paso 0: sin
verde no hay zip). Panel desde el registro. Casos hermeticos (NH25)."""
import hashlib
import shutil

import pytest

import engine
import empaquetador
import panel_estado
import validators

FIRMA_FICHA = "88dc0fc0830ac5fb13a915eabc0bb2cef74e4b247fda34e2e8c6c6536f5df3fd"
FICHA_REAL = "guardrails/registros/registro_conciliacion_estrategia_v2.1.yaml"
RULES_REALES = "guardrails/rules.yaml"


def test_orden_embarque_con_banco_completo():
    assert engine.ORDEN_PUERTA["embarque"] == ["GH-22", "GH-23", "GH-24", "GH-25",
                                               "GH-26", "GH-06", "GH-06b", "GH-07", "GH-17"]


def test_embarque_sin_evidencias_bloquea():
    codigo = engine.main(["--rules", RULES_REALES, "--ficha", FICHA_REAL,
                          "--hash-ficha", FIRMA_FICHA, "--fase", "embarque"])
    assert codigo == 2


def test_embarque_con_firma_mala_bloquea(tmp_path):
    evidencias = tmp_path / "evidencias.yaml"
    evidencias.write_text("evidencias: {}\n", encoding="utf-8")
    codigo = engine.main(["--rules", RULES_REALES, "--ficha", FICHA_REAL,
                          "--hash-ficha", "0" * 64, "--fase", "embarque",
                          "--evidencias", str(evidencias)])
    assert codigo == 2


def test_panel_meta_proyecto_imprime_bloque(capsys):
    codigo = panel_estado.main(["--raiz", ".", "--rules", RULES_REALES,
                                "--ficha", FICHA_REAL, "--hash-ficha", FIRMA_FICHA])
    salida = capsys.readouterr().out
    assert codigo == 0
    assert "PANEL DE ESTADO" in salida and "27" in salida and "GH-26" in salida
    assert "pendientes de promocion: L024" in salida


def test_panel_sin_verde_bloquea(tmp_path):
    (tmp_path / "rules.yaml").write_text('version: "t"\nreglas: []\n', encoding="utf-8")
    (tmp_path / "_encendido.json").write_text('{"veredicto": "ROJO"}\n', encoding="utf-8")
    codigo = panel_estado.main(["--raiz", str(tmp_path), "--rules", "rules.yaml"])
    assert codigo == 2


def test_panel_con_firma_mala_bloquea(capsys):
    codigo = panel_estado.main(["--raiz", ".", "--rules", RULES_REALES,
                                "--ficha", FICHA_REAL, "--hash-ficha", "0" * 64])
    assert codigo == 2
    assert "firma de la ficha no coincide" in capsys.readouterr().out


def test_empaquetador_canal_ilegal(tmp_path):
    codigo = empaquetador.main(["--raiz", str(tmp_path), "--version", "9.9",
                                "--rules", RULES_REALES, "--ficha", FICHA_REAL,
                                "--hash-ficha", FIRMA_FICHA,
                                "--evidencias", RULES_REALES,
                                "--salida", str(tmp_path / "fuera" / "entrega.zip")])
    assert codigo == 2
    assert not (tmp_path / "fuera" / "entrega.zip").exists()


def test_empaquetador_paso0_rojo_no_hay_zip(tmp_path, capsys):
    """Firma de ficha falsa -> embarque ROJO -> el zip NO se crea (fail-closed)."""
    raiz = _preparar_raiz(tmp_path)
    codigo = empaquetador.main(["--raiz", str(raiz), "--version", "9.9",
                                "--rules", "guardrails/rules.yaml",
                                "--ficha", "guardrails/ficha.yaml",
                                "--hash-ficha", "0" * 64,
                                "--evidencias", "evidencias.yaml",
                                "--salida", str(tmp_path / "download" / "entrega.zip")])
    assert codigo == 2
    assert "SIN VERDE NO HAY ZIP" in capsys.readouterr().out
    assert not (tmp_path / "download" / "entrega.zip").exists()


def test_empaquetador_verde_crea_zip_verificado(tmp_path, monkeypatch, capsys):
    """Camino feliz con el banco en VERDE (stub hermetico del paso 0)."""
    raiz = _preparar_raiz(tmp_path)
    monkeypatch.setattr(empaquetador, "_paso0_embarque", lambda *a, **k: True)
    salida = tmp_path / "download" / "entrega.zip"
    codigo = empaquetador.main(["--raiz", str(raiz), "--version", "9.9",
                                "--rules", "guardrails/rules.yaml",
                                "--ficha", "guardrails/ficha.yaml",
                                "--hash-ficha", "0" * 64,
                                "--evidencias", "evidencias.yaml",
                                "--salida", str(salida)])
    salida_texto = capsys.readouterr().out
    assert codigo == 0, salida_texto
    assert salida.exists()
    assert "SHA256 umbral cero" in salida_texto and "SHA256 del zip" in salida_texto
    manifiesto = (raiz / "MANIFIESTO_ENTREGA.txt").read_text(encoding="utf-8")
    assert "VERSION: 9.9" in manifiesto
    assert "datos.txt" in manifiesto and "evidencias.yaml" in manifiesto


def _preparar_raiz(tmp_path):
    """Raiz sintetica con el motor copiado (el embarque real corre el engine copiado)."""
    guardrails = tmp_path / "guardrails"
    guardrails.mkdir(exist_ok=True)
    shutil.copy(engine.__file__, guardrails / "engine.py")
    shutil.copy(validators.__file__, guardrails / "validators.py")
    (guardrails / "rules.yaml").write_text('version: "t"\nreglas: []\n', encoding="utf-8")
    (guardrails / "ficha.yaml").write_text(
        "items:\n  - id: C-90\n    criterios:\n      - tipo: inventario\n        ruta: datos.txt\n",
        encoding="utf-8")
    (tmp_path / "datos.txt").write_text("contenido de prueba\n", encoding="utf-8")
    (tmp_path / "evidencias.yaml").write_text("evidencias: {}\n", encoding="utf-8")
    return tmp_path
