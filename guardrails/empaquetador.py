# -*- coding: utf-8 -*-
"""Empaquetador de la entrega con la cerradura (v2.1, Capa 2/C-03).

Paso 0 obligatorio: prepara el inventario (regenera el MANIFIESTO SHA256 desde
el arbol real) e invoca al motor con --fase embarque --ficha <ficha congelada>
--hash-ficha <firma> --evidencias <evidencias>; SIN VERDE NO HAY ZIP
(fail-closed en la fuente: la garantia vive cableada en el unico camino que
produce entregas, no en la memoria del agente). Solo con verde: construye el
zip SIN .git (L022), verifica inventario zip==manifiesto==arbol y SHA256 al
100%, y deposita la entrega por el canal download/ (GH-02). La plantilla del
ps1 (12 pasos, v1.2) NO cambia: congelada (contrato R6; criterio C-03.4).

CLI:
  python3 guardrails/empaquetador.py --raiz . --version 2.1 \
    --rules guardrails/rules.yaml \
    --ficha guardrails/registros/registro_conciliacion_estrategia_v2.1.yaml \
    --hash-ficha <SHA256 de la ficha> \
    --evidencias guardrails/registros/evidencias_estrategia_v2.1.yaml \
    --salida download/estrategia_v2.1.zip
Exit 0 = zip creado y verificado; exit 2 = bloqueado (embarque ROJO, canal
ilegal o verificacion imperfecta). Nunca crea el zip sin VERDE.
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys
import zipfile

from validators import _arbol_entrega


def _regenerar_manifiesto(raiz, version):
    """Regenera el MANIFIESTO desde el arbol real de entrega (exclusion identica
    a GH-06/GH-06b: sin .git, cache, canales, audit.log; el manifiesto no se
    lista a si mismo). Devuelve el numero de ficheros inventariados."""
    rutas = _arbol_entrega(raiz)
    lineas = ["# MANIFIESTO_ENTREGA -- generado por guardrails/empaquetador.py (cerradura v2.1)",
              "# Destino: raiz del repositorio. Verificacion SHA256 umbral cero (update_estrategia.ps1).",
              "# Formato: <sha256>  <ruta relativa con / ; el manifest no se lista a si mismo>",
              f"VERSION: {version}"]
    for relativa in rutas:
        with open(os.path.join(raiz, relativa), "rb") as manejador:
            digesto = hashlib.sha256(manejador.read()).hexdigest()
        lineas.append(f"{digesto}  {relativa}")
    with open(os.path.join(raiz, "MANIFIESTO_ENTREGA.txt"), "w", encoding="utf-8",
              newline="\n") as manejador:
        manejador.write("\n".join(lineas) + "\n")
    return rutas


def _lineas_de_manifiesto(ruta):
    """Mapa {ruta: sha256} de las lineas '<hash>  <ruta>' del manifiesto."""
    pares = {}
    with open(ruta, "r", encoding="utf-8") as manejador:
        for linea in manejador:
            coincide = re.match(r"^([0-9a-f]{64})\s+(.+)$", linea.strip())
            if coincide:
                pares[coincide.group(2).strip()] = coincide.group(1)
    return pares


def _paso0_embarque(raiz, rules, ficha, hash_ficha, evidencias):
    """El banco manda: exit != 0 de la fase embarque -> no hay zip (fail-closed)."""
    argv = [sys.executable, os.path.join(raiz, "guardrails", "engine.py"),
            "--rules", rules, "--ficha", ficha, "--hash-ficha", hash_ficha,
            "--fase", "embarque", "--evidencias", evidencias, "--raiz", raiz]
    corrida = subprocess.run(argv, cwd=raiz, capture_output=True, text=True)
    print(corrida.stdout, end="")
    if corrida.stderr.strip():
        print(corrida.stderr, end="")
    return corrida.returncode == 0


def _crear_zip(raiz, rutas, salida):
    """Zip SIN .git (L022) con arcnames relativos (sin carpetas vacias)."""
    with zipfile.ZipFile(salida, "w", zipfile.ZIP_DEFLATED) as paquete:
        for relativa in rutas:
            paquete.write(os.path.join(raiz, relativa), relativa)


def _verificar_zip(salida, esperados, hash_manifiesto):
    """Umbral cero: inventario y SHA256 de CADA miembro del zip contra el
    manifiesto (el manifiesto viaja dentro del zip, leccion v7.7)."""
    with zipfile.ZipFile(salida) as paquete:
        nombres = [n for n in paquete.namelist() if not n.endswith("/")]
        faltantes = sorted(set(esperados) - set(nombres))
        extras = sorted(set(nombres) - set(esperados))
        if faltantes or extras:
            return False, (f"inventario zip!=manifiesto (ausentes: {faltantes[:8]}; "
                           f"extras: {extras[:8]})")
        for relativa in sorted(nombres):
            real = hashlib.sha256(paquete.read(relativa)).hexdigest()
            esperado = (hash_manifiesto if relativa == "MANIFIESTO_ENTREGA.txt"
                        else esperados.get(relativa))
            if real != esperado:
                return False, f"SHA256 difiere: {relativa}"
    return True, f"{len(nombres)} ficheros verificados al 100% (SHA256 umbral cero)"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Empaquetador con cerradura (v2.1): sin verde no hay zip")
    parser.add_argument("--raiz", default=".", help="raiz del repo a empaquetar")
    parser.add_argument("--version", required=True, help="version de la entrega (p. ej. 2.1)")
    parser.add_argument("--rules", required=True, help="rules.yaml del registro conciliado")
    parser.add_argument("--ficha", required=True, help="ficha de conciliacion congelada")
    parser.add_argument("--hash-ficha", required=True, help="SHA256 congelado de la ficha")
    parser.add_argument("--evidencias", required=True, help="fichero de evidencias mecanicas")
    parser.add_argument("--salida", required=True, help="zip destino (canal download/, GH-02)")
    args = parser.parse_args(argv)
    raiz = os.path.abspath(args.raiz)
    salida = args.salida.replace("\\", "/")
    if "/download/" not in salida and not salida.startswith("download/"):
        print("EMPAQUETADOR [BLOQUEO] la entrega solo sale por el canal download/ (GH-02)")
        return 2
    rutas = _regenerar_manifiesto(raiz, args.version)
    print(f"EMPAQUETADOR paso 0: inventario regenerado ({len(rutas)} ficheros); "
          f"invocando --fase embarque (sin verde no hay zip)")
    if not _paso0_embarque(raiz, args.rules, args.ficha, args.hash_ficha, args.evidencias):
        print("EMPAQUETADOR [BLOQUEO] SIN VERDE NO HAY ZIP: la fase embarque no dio verde; "
              "el zip no se crea (fail-closed en la fuente)")
        return 2
    ruta_manifiesto = os.path.join(raiz, "MANIFIESTO_ENTREGA.txt")
    esperados = _lineas_de_manifiesto(ruta_manifiesto)
    if not esperados:
        print("EMPAQUETADOR [BLOQUEO] manifiesto regenerado sin lineas SHA256")
        return 2
    with open(ruta_manifiesto, "rb") as manejador:
        hash_manifiesto = hashlib.sha256(manejador.read()).hexdigest()
    rutas_zip = sorted(set(esperados) | {"MANIFIESTO_ENTREGA.txt"})
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    if os.path.exists(args.salida):
        os.remove(args.salida)
    _crear_zip(raiz, rutas_zip, args.salida)
    verificar_contra = dict(esperados)
    verificar_contra["MANIFIESTO_ENTREGA.txt"] = hash_manifiesto
    ok, detalle = _verificar_zip(args.salida, verificar_contra, hash_manifiesto)
    with open(args.salida, "rb") as manejador:
        zip_sha = hashlib.sha256(manejador.read()).hexdigest()
    if not ok:
        print(f"EMPAQUETADOR [BLOQUEO] verificacion imperfecta: {detalle}")
        return 2
    print(f"EMPAQUETADOR [VERDE] zip en {args.salida}; {detalle}")
    print(f"EMPAQUETADOR SHA256 del zip: {zip_sha}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # fail-closed total
        print(f"EMPAQUETADOR [ERROR_TECNICO] fallo no previsto: {type(exc).__name__}: {exc}")
        sys.exit(2)
