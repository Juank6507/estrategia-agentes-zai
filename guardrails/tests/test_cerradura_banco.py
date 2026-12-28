# -*- coding: utf-8 -*-
"""Cerradura v2.1: el banco de ensayo y la gramatica de las sentencias como datos.

Sentencias sinteticas hermeticas (tmp_path): el banco real S-01..S-03 corre en la
fase embarque, no dentro de pytest (se evita el anidamiento infinito)."""
import pytest

import engine
from engine import ErrorRegistroInvalido, _cargar_ficha
from validators import (_ejecutar_criterio, _ejecutar_sentencia,
                        diagnostico_salida, portabilidad_sentencias,
                        sentencias_ejecutables, validar_esquema_sentencia)

SENTENCIA_OK = {"id": "T-1", "descripcion": "saludo", "cd": ".",
                "codigo": "-c \"print('OK sintetico')\"",
                "stdout_esperado": "OK sintetico", "codigo_retorno_esperado": 0}


def _regla(identificador, sentencias):
    return {"id": identificador, "nh": "NH0", "descripcion": "regla sintetica",
            "clase": "determinista", "validador": identificador.lower(),
            "params": {"sentencias": sentencias},
            "rechazo": {"accion": "bloquear", "mensaje": "m", "remediacion": "r"}}


def test_esquema_completo_valido():
    esquema = validar_esquema_sentencia(SENTENCIA_OK)
    assert esquema["id"] == "T-1" and esquema["esperado"] == 0


def test_esquema_campo_faltante():
    incompleta = {k: v for k, v in SENTENCIA_OK.items() if k != "stdout_esperado"}
    with pytest.raises(ValueError):
        validar_esquema_sentencia(incompleta)


def test_esquema_codigo_invalido():
    with pytest.raises(ValueError):
        validar_esquema_sentencia(dict(SENTENCIA_OK, codigo="print('sin forma')"))


def test_esquema_retorno_no_entero():
    with pytest.raises(ValueError):
        validar_esquema_sentencia(dict(SENTENCIA_OK, codigo_retorno_esperado="cero"))


def test_banco_sentencia_ok(tmp_path):
    veredicto = sentencias_ejecutables(_regla("GH-22", [SENTENCIA_OK]), None,
                                       {"raiz": str(tmp_path)})
    assert veredicto.estado == "OK", veredicto.mensaje


def test_banco_compilacion_rota(tmp_path):
    rota = dict(SENTENCIA_OK, id="T-2", codigo="-c \"print('sin cerrar'")
    veredicto = sentencias_ejecutables(_regla("GH-22", [SENTENCIA_OK, rota]), None,
                                       {"raiz": str(tmp_path)})
    assert veredicto.estado == "VIOLACION" and "T-2" in veredicto.mensaje


def test_banco_stdout_inesperado(tmp_path):
    distinta = dict(SENTENCIA_OK, id="T-3", stdout_esperado="OTRO")
    veredicto = sentencias_ejecutables(_regla("GH-22", [distinta]), None,
                                       {"raiz": str(tmp_path)})
    assert veredicto.estado == "VIOLACION" and "stdout" in veredicto.mensaje


def test_banco_retorno_inesperado(tmp_path):
    falla = dict(SENTENCIA_OK, id="T-4",
                 codigo="-c \"import sys; print('FALLO'); sys.exit(1)\"")
    veredicto = sentencias_ejecutables(_regla("GH-22", [falla]), None,
                                       {"raiz": str(tmp_path)})
    assert veredicto.estado == "VIOLACION" and "rc=1" in veredicto.mensaje


def test_banco_sin_params_es_error_tecnico():
    regla_vacia = {"id": "GH-22", "nh": "NH0", "descripcion": "d", "clase": "determinista",
                   "validador": "sentencias_ejecutables", "params": {},
                   "rechazo": {"accion": "bloquear", "mensaje": "m", "remediacion": "r"}}
    veredicto = engine.validar(regla_vacia, None, {"raiz": "."})
    assert veredicto.estado == "ERROR_TECNICO"


def test_gh25_contrato_ok(tmp_path):
    veredicto = diagnostico_salida(_regla("GH-25", [SENTENCIA_OK]), None,
                                   {"raiz": str(tmp_path)})
    assert veredicto.estado == "OK", veredicto.mensaje


def test_gh25_exit0_sin_ok(tmp_path):
    callada = dict(SENTENCIA_OK, id="T-5", codigo="-c \"print('hola')\"",
                   stdout_esperado="hola")
    veredicto = diagnostico_salida(_regla("GH-25", [callada]), None,
                                   {"raiz": str(tmp_path)})
    assert veredicto.estado == "VIOLACION" and "sin contrato OK" in veredicto.mensaje


def test_gh25_diagnostico_solo_stderr(tmp_path):
    ciega = dict(SENTENCIA_OK, id="T-6",
                 codigo="-c \"import sys; sys.stderr.write('boom'); sys.exit(1)\"")
    veredicto = diagnostico_salida(_regla("GH-25", [ciega]), None,
                                   {"raiz": str(tmp_path)})
    assert veredicto.estado == "VIOLACION" and "solo en stderr" in veredicto.mensaje


def test_gh23_mundo_propio(tmp_path):
    (tmp_path / "holamundo.py").write_text("print('OK mundo')\n", encoding="utf-8")
    propia = dict(SENTENCIA_OK, id="T-7", codigo="holamundo.py",
                  stdout_esperado="OK mundo")
    veredicto = portabilidad_sentencias(_regla("GH-23", [propia]), None,
                                        {"raiz": str(tmp_path)})
    assert veredicto.estado == "OK", veredicto.mensaje


def test_gh23_cd_inexistente(tmp_path):
    lejana = dict(SENTENCIA_OK, id="T-8", cd="no/existe")
    veredicto = portabilidad_sentencias(_regla("GH-23", [lejana]), None,
                                        {"raiz": str(tmp_path)})
    assert veredicto.estado == "VIOLACION" and "cd inexistente" in veredicto.mensaje


def test_criterio_sentencia_python_ejecuta(tmp_path):
    ok, detalle = _ejecutar_criterio(dict(SENTENCIA_OK, tipo="sentencia_python"),
                                     str(tmp_path), [])
    assert ok and "exit" in detalle or ok


def test_criterio_sentencia_python_falla_por_stdout(tmp_path):
    ok, _detalle = _ejecutar_criterio(dict(SENTENCIA_OK, tipo="sentencia_python",
                                           stdout_esperado="OTRO"),
                                      str(tmp_path), [])
    assert not ok


def _ficha_yaml(texto, tmp_path):
    ruta = tmp_path / "ficha.yaml"
    ruta.write_text(texto, encoding="utf-8")
    return _cargar_ficha(str(ruta), None)


def test_cargar_ficha_acepta_sentencia_python(tmp_path):
    ficha = _ficha_yaml(
        'items:\n'
        '  - id: C-90\n'
        '    criterios:\n'
        '      - tipo: sentencia_python\n'
        '        id: T-9\n'
        '        descripcion: "prueba"\n'
        '        cd: "."\n'
        '        codigo: "-c \\"print(\'OK ficha\')\\""\n'
        '        stdout_esperado: "OK ficha"\n'
        '        codigo_retorno_esperado: 0\n', tmp_path)
    assert ficha["items"][0]["criterios"][0]["tipo"] == "sentencia_python"


def test_cargar_ficha_rechaza_tipo_fuera_de_catalogo(tmp_path):
    with pytest.raises(ErrorRegistroInvalido):
        _ficha_yaml(
            'items:\n'
            '  - id: C-91\n'
            '    criterios:\n'
            '      - tipo: sentencia_shell\n'
            '        id: T-10\n'
            '        codigo: "ls"\n', tmp_path)


def test_cargar_ficha_rechaza_sentencia_incompleta(tmp_path):
    with pytest.raises(ErrorRegistroInvalido):
        _ficha_yaml(
            'items:\n'
            '  - id: C-92\n'
            '    criterios:\n'
            '      - tipo: sentencia_python\n'
            '        id: T-11\n'
            '        codigo: "-c \\"print(\'x\')\\""\n', tmp_path)
