# -*- coding: utf-8 -*-
"""Panel de estado desde el registro (v2.1, D5 + precision del EP aprobada).

El bloque de estado del panel de apertura se IMPRIME leyendo los registros
(rules.yaml vigente, ficha congelada con su firma, lecciones con destino,
_encendido.json) en vez de reconstruirse de memoria -- el 'no llegan' se
convierte en estructura: el dato llega porque una herramienta lo imprime.
Vive DENTRO del guardian del despertar: el encendido lo invoca como parte de
su veredicto -- sin VERDE no hay panel (hereda el fail-closed de GH-20). En
una raiz sin encendido mecanizado (meta-proyecto) lo declara explicitamente.

CLI:
  python3 guardrails/panel_estado.py --raiz . --rules guardrails/rules.yaml \
    [--ficha guardrails/registros/registro_conciliacion_estrategia_v2.1.yaml
     --hash-ficha <SHA256 de la ficha>] [--lecciones agent-learn/lecciones_aprendidas.md]
Exit 0 = panel impreso; exit 2 = estado ROJO o registro ilegible (fail-closed).
"""
import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone

from engine import _cargar_yaml


def _fecha_iso(valor):
    """Convierte una fecha ISO-8601 a datetime con zona; None si no es valida."""
    try:
        fecha = datetime.fromisoformat(str(valor).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    return fecha if fecha.tzinfo else fecha.replace(tzinfo=timezone.utc)


def _estado_encendido(raiz):
    """(estado, detalle) del despertar segun _encendido.json (contrato GH-20):
    VERDE y fresco (<24h); ausente = raiz sin encendido mecanizado; ROJO si el
    registro esta ROJO, ilegible o antiguo (sin VERDE no hay panel)."""
    ruta = os.path.join(raiz, "_encendido.json")
    if not os.path.exists(ruta):
        return None, "sin registro de encendido en la raiz (proyecto sin encendido mecanizado)"
    try:
        with open(ruta, "r", encoding="utf-8") as manejador:
            registro = json.load(manejador)
    except (OSError, ValueError) as exc:
        return "ROJO", f"registro de encendido ilegible: {exc}"
    veredicto = str(registro.get("veredicto") or "").strip().upper()
    if veredicto != "VERDE":
        return "ROJO", f"veredicto del despertar: {veredicto or 'SIN VEREDICTO'}"
    fecha = _fecha_iso(registro.get("fecha_iso"))
    if fecha is None:
        return "ROJO", "fecha_iso ausente o no ISO-8601"
    horas = (datetime.now(timezone.utc) - fecha).total_seconds() / 3600.0
    if horas < 0 or horas > 24:
        return "ROJO", f"registro antiguo: {horas:.1f}h > 24h"
    return "VERDE", f"VERDE y fresco ({horas:.1f}h)"


def _lecciones(raiz, registro_lecciones):
    """(total, pendientes de promocion) del registro de lecciones (GH-26)."""
    ruta = os.path.join(raiz, registro_lecciones)
    if not os.path.exists(ruta):
        return 0, []
    with open(ruta, "r", encoding="utf-8") as manejador:
        texto = manejador.read()
    pendientes = []
    bloques = re.split(r"^### ", texto, flags=re.M)[1:]
    for bloque in bloques:
        coincide = re.search(r"\*\*destino:\*\*\s*([A-Za-z_]+)", bloque)
        if coincide and coincide.group(1).strip() == "pendiente":
            pendientes.append((bloque.splitlines() or ["?"])[0].strip())
    return len(bloques), pendientes


def main(argv=None):
    parser = argparse.ArgumentParser(description="Panel de estado desde el registro (v2.1)")
    parser.add_argument("--raiz", default=".", help="raiz del proyecto")
    parser.add_argument("--rules", required=True, help="ruta relativa de rules.yaml")
    parser.add_argument("--ficha", default=None, help="ruta relativa de la ficha congelada")
    parser.add_argument("--hash-ficha", default=None, help="SHA256 congelado de la ficha")
    parser.add_argument("--lecciones", default="agent-learn/lecciones_aprendidas.md",
                        help="ruta relativa del registro de lecciones (GH-26)")
    args = parser.parse_args(argv)
    raiz = os.path.abspath(args.raiz)
    ruta_rules = os.path.join(raiz, args.rules)
    if not os.path.exists(ruta_rules):
        print("PANEL [ROJO] sin rules.yaml en la raiz indicada: sin registro no hay panel")
        return 2
    reglas = _cargar_yaml(ruta_rules).get("reglas") or []
    ids = [str(regla.get("id")) for regla in reglas]
    if args.ficha and args.hash_ficha:
        ruta_ficha = os.path.join(raiz, args.ficha)
        digesto = hashlib.sha256(open(ruta_ficha, "rb").read()).hexdigest()
        if digesto != args.hash_ficha.strip().lower():
            print("PANEL [ROJO] la firma de la ficha no coincide (E2): ficha alterada")
            return 2
        ciclo = _cargar_yaml(ruta_ficha).get("ciclo") or "?"
        ficha_txt = f"ciclo {ciclo} -- firma {digesto[:16]}... verificada al cargar"
    else:
        ficha_txt = "sin ficha indicada (--ficha/--hash-ficha)"
    total, pendientes = _lecciones(raiz, args.lecciones)
    estado, detalle = _estado_encendido(raiz)
    print("===== PANEL DE ESTADO (desde el registro) =====")
    print(f"- Reglas vigentes: {len(reglas)} ({', '.join(ids)})")
    print(f"- Ficha congelada: {ficha_txt}")
    print(f"- Lecciones: {total} registradas; pendientes de promocion: "
          f"{', '.join(pendientes) if pendientes else 'ninguna'}")
    print(f"- Encendido: {detalle}")
    if estado == "ROJO":
        print("PANEL [ROJO] sin VERDE no hay panel ni trabajo (GH-20): remite a la sentencia de arranque")
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # fail-closed total
        print(f"PANEL [ERROR_TECNICO] fallo no previsto: {type(exc).__name__}: {exc}")
        sys.exit(2)
