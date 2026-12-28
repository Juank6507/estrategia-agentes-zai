# -*- coding: utf-8 -*-
"""Cerradura v2.1: portabilidad de tests (GH-24), lecciones (GH-26) y rutas
citadas de los ps1 (GH-06b). Casos hermeticos con tmp_path (NH25)."""
import engine
from validators import portabilidad_rutas, portabilidad_tests

REGLA_24 = {"id": "GH-24", "nh": "NH0", "descripcion": "d", "clase": "determinista",
            "validador": "portabilidad_tests", "params": {"rutas": ["tests"]},
            "rechazo": {"accion": "bloquear", "mensaje": "m", "remediacion": "r"}}
REGLA_26 = {"id": "GH-26", "nh": "NH0", "descripcion": "d", "clase": "determinista",
            "validador": "leccion_promovida",
            "params": {"registro": "lecciones.md",
                       "destinos_validos": ["regla", "criterio", "chequeo", "pendiente"]},
            "rechazo": {"accion": "bloquear", "mensaje": "m", "remediacion": "r"}}
REGLA_6B = {"id": "GH-06b", "nh": "NH0", "descripcion": "d", "clase": "determinista",
            "validador": "portabilidad_rutas",
            "params": {"rutas_ps1": ["entrega.ps1"], "inventario": "MANIFIESTO_ENTREGA.txt",
                       "exentos": []},
            "rechazo": {"accion": "bloquear", "mensaje": "m", "remediacion": "r"}}


def _preparar(tmp_path, nombre, contenido):
    carpeta = tmp_path / "tests"
    carpeta.mkdir(exist_ok=True)
    (carpeta / nombre).write_text(contenido, encoding="utf-8")
    return str(tmp_path)


def test_gh24_disparador_con_maquinaria_ok(tmp_path):
    contenido = ("import os\n"
                 "def test_con_mundo(tmp_path):\n"
                 "    os.chmod(tmp_path, 0o755)\n")
    veredicto = portabilidad_tests(REGLA_24, None, {"raiz": _preparar(tmp_path, "a.py", contenido)})
    assert veredicto.estado == "OK", veredicto.mensaje


def test_gh24_disparador_sin_maquinaria(tmp_path):
    contenido = ("import os\n"
                 "def test_rigido():\n"
                 "    os.chmod('/etc/limitado', 0o600)\n")
    veredicto = portabilidad_tests(REGLA_24, None, {"raiz": _preparar(tmp_path, "b.py", contenido)})
    assert veredicto.estado == "VIOLACION" and "chmod" in veredicto.mensaje


def test_gh24_servicio_sin_maquinaria(tmp_path):
    contenido = ("def test_servicio():\n"
                 "    assert '127.0.0.1' in '127.0.0.1'\n")
    veredicto = portabilidad_tests(REGLA_24, None, {"raiz": _preparar(tmp_path, "c.py", contenido)})
    assert veredicto.estado == "VIOLACION" and "127.0.0.1" in veredicto.mensaje


def _lecciones(tmp_path, texto):
    (tmp_path / "lecciones.md").write_text(texto, encoding="utf-8")
    return str(tmp_path)


def test_gh26_lecciones_con_destino_ok(tmp_path):
    texto = ("### L001 -- una\n"
             "- **Leccion:** algo\n"
             "- **destino:** regla\n\n"
             "### L002 -- dos\n"
             "- **Leccion:** otra\n"
             "- **destino:** pendiente\n")
    veredicto = engine.validar(REGLA_26, None, {"raiz": _lecciones(tmp_path, texto)})
    assert veredicto.estado == "OK", veredicto.mensaje


def test_gh26_leccion_sin_destino(tmp_path):
    texto = ("### L003 -- una\n"
             "- **Leccion:** sin destino\n")
    veredicto = engine.validar(REGLA_26, None, {"raiz": _lecciones(tmp_path, texto)})
    assert veredicto.estado == "VIOLACION" and "sin destino" in veredicto.mensaje


def test_gh26_destino_fuera_de_catalogo(tmp_path):
    texto = ("### L004 -- una\n"
             "- **Leccion:** rara\n"
             "- **destino:** cuando_se_pueda\n")
    veredicto = engine.validar(REGLA_26, None, {"raiz": _lecciones(tmp_path, texto)})
    assert veredicto.estado == "VIOLACION" and "fuera de catalogo" in veredicto.mensaje


def test_gh06b_rutas_citadas_ok(tmp_path):
    (tmp_path / "entrega.ps1").write_text("Copy-Item notas.md destino\n", encoding="utf-8")
    (tmp_path / "notas.md").write_text("x", encoding="utf-8")
    veredicto = portabilidad_rutas(REGLA_6B, None, {"raiz": str(tmp_path)})
    assert veredicto.estado == "OK", veredicto.mensaje


def test_gh06b_ruta_citada_ausente(tmp_path):
    (tmp_path / "entrega.ps1").write_text("Copy-Item ausente.md destino\n", encoding="utf-8")
    veredicto = portabilidad_rutas(REGLA_6B, None, {"raiz": str(tmp_path)})
    assert veredicto.estado == "VIOLACION" and "ausente.md" in veredicto.mensaje


def test_gh06b_comodines_no_se_citan(tmp_path):
    (tmp_path / "entrega.ps1").write_text("Get-ChildItem *.md\n", encoding="utf-8")
    veredicto = portabilidad_rutas(REGLA_6B, None, {"raiz": str(tmp_path)})
    assert veredicto.estado == "OK", veredicto.mensaje
