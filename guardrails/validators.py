# -*- coding: utf-8 -*-
"""Biblioteca de validadores de guardrails (v1.8).

Cinco tipos de validador, cada uno una funcion pequena y reutilizable por el
motor unico (engine.py). Ningun validador contiene rutas ni valores fijos del
proyecto (NH21): todo entra por los params de la regla (rules.yaml) y por el
contexto que aporta quien invoca.

Semantica de veredictos (spec v1.8, E1):
  - OK            sin incidencia; no bloquea.
  - VIOLACION     regla DETERMINISTA incumplida -> bloqueo (exit 2), con el
                  cable de rechazo del registro (mensaje y remediacion).
  - DUDA          regla HEURISTICA coincidente -> permitir + registrar en
                  audit.log; JAMAS bloquea en vuelo (E4).
  - ERROR_TECNICO cualquier excepcion interna -> bloqueo fail-closed; el motor
                  lo produce, los validadores solo deben devolver Veredicto.
"""
import os
import re
from dataclasses import dataclass

OK = "OK"
VIOLACION = "VIOLACION"
DUDA = "DUDA"
ERROR_TECNICO = "ERROR_TECNICO"


@dataclass
class Veredicto:
    """Resultado de validar un objetivo contra una regla del registro."""
    estado: str
    regla_id: str
    mensaje: str
    remediacion: str


def _con_rechazo(regla, estado, detalle=""):
    """Construye el veredicto no-OK usando el cable de rechazo de la regla (E3)."""
    rechazo = regla.get("rechazo") or {}
    mensaje = str(rechazo.get("mensaje", ""))
    if detalle:
        mensaje = f"{mensaje} {detalle}".strip()
    return Veredicto(estado=estado, regla_id=str(regla.get("id", "?")),
                     mensaje=mensaje, remediacion=str(rechazo.get("remediacion", "")))


def _aprobado(regla, mensaje="sin incidencias"):
    return Veredicto(estado=OK, regla_id=str(regla.get("id", "?")), mensaje=mensaje, remediacion="")


def _ruta_normalizada(objetivo):
    return str(objetivo).replace("\\", "/").lstrip("/")


def guardia_ruta(regla, objetivo, contexto=None):
    """Reglas de ubicacion/operacion sobre rutas (GH-02 y GH-04).

    El objetivo es una ruta; el contexto trae flags de operacion:
    {"operacion": "entrega"|"escritura"|"append"}. Para GH-04 compara el
    contenido propuesto contra el existente: si el nuevo NO contiene el
    antiguo como prefijo/subcadena hay reescritura -> violacion.
    """
    params = regla.get("params") or {}
    contexto = contexto or {}
    ruta = _ruta_normalizada(objetivo)
    if "operacion" in params and "destino_autorizado" in params:
        if contexto.get("operacion") != params["operacion"]:
            return _aprobado(regla, "la regla no aplica a esta operacion")
        destino = _ruta_normalizada(params["destino_autorizado"]).rstrip("/")
        if ruta == destino or ruta.startswith(destino + "/"):
            return _aprobado(regla, "entrega por el canal autorizado")
        return _con_rechazo(regla, VIOLACION, f"(ruta: {ruta})")
    if "ficheros" in params:
        nombre = os.path.basename(ruta)
        if nombre not in params["ficheros"]:
            return _aprobado(regla, "fichero no protegido por esta regla")
        if contexto.get("operacion") == params.get("permitido"):
            return _aprobado(regla, "operacion permitida por la regla")
        propuesto = contexto.get("contenido_propuesto")
        existente = contexto.get("contenido_existente")
        if propuesto is None:
            return _con_rechazo(regla, DUDA, "(sin contenidos para comparar; se registra, no bloquea)")
        if not str(existente or ""):
            return _aprobado(regla, "fichero nuevo, sin historia que reescribir")
        if str(propuesto).startswith(str(existente)) or str(existente) in str(propuesto):
            return _aprobado(regla, "append: la historia se conserva")
        return _con_rechazo(regla, VIOLACION, f"(reescritura detectada en {nombre})")
    raise ValueError("guardia_ruta exige params 'operacion'+'destino_autorizado' o 'ficheros'")


def guardia_comando(regla, objetivo, contexto=None):
    """El objetivo es un comando string. Los params definen 'prohibidos'
    (patrones que violan) y 'permitidos' (patrones OK que se evaluan ANTES:
    un comando permitido no viola aunque contenga la palabra de uno prohibido).
    """
    params = regla.get("params") or {}
    comando = str(objetivo)
    for patron in params.get("permitidos") or []:
        if patron in comando:
            return _aprobado(regla, f"comando permitido explicitamente ({patron})")
    for patron in params.get("prohibidos") or []:
        if patron in comando:
            return _con_rechazo(regla, VIOLACION, f"(patron hallado: {patron})")
    return _aprobado(regla, "comando sin patrones prohibidos")


def _delta(izquierda, derecha):
    faltantes = sorted(set(izquierda) - set(derecha))
    extras = sorted(set(derecha) - set(izquierda))
    return faltantes, extras


def _resumir(elementos, limite=8):
    elementos = sorted(elementos)
    vistos = elementos[:limite]
    texto = ", ".join(vistos)
    if len(elementos) > limite:
        texto += f" (+{len(elementos) - limite} mas)"
    return texto


def comparacion_inventario(regla, objetivo, contexto=None):
    """Compara dos inventarios de rutas relativas (ficheros Y carpetas) y
    reporta faltantes/extras. Modos por params['alcance']:
    - 'ficheros_modificados' (GH-03): contexto {"modificados": [...], "incluidos": [...]}.
    - 'inventario_recursivo' (GH-06): contexto {"esperadas": [...], "presentes": [...]}.
    """
    params = regla.get("params") or {}
    alcance = params.get("alcance")
    contexto = contexto or {}
    if alcance == "ficheros_modificados":
        if "modificados" not in contexto and "incluidos" not in contexto:
            return _con_rechazo(regla, VIOLACION, "(sin inventarios para verificar: la completitud no se puede declarar)")
        faltantes, _ = _delta(contexto.get("modificados") or [], contexto.get("incluidos") or [])
        if faltantes:
            return _con_rechazo(regla, VIOLACION, f"(faltantes en el paquete: {_resumir(faltantes)})")
        return _aprobado(regla, "los ficheros modificados estan incluidos en el paquete")
    if alcance == "inventario_recursivo":
        if "esperadas" not in contexto and "presentes" not in contexto:
            return _con_rechazo(regla, VIOLACION, "(sin inventarios para verificar: la integridad no se puede declarar)")
        esperadas = contexto.get("esperadas") or []
        presentes = contexto.get("presentes") or []
        faltantes, extras = _delta(esperadas, presentes)
        if faltantes or extras:
            detalle = []
            if faltantes:
                detalle.append(f"ausentes: {_resumir(faltantes)}")
            if extras:
                detalle.append(f"extras: {_resumir(extras)}")
            return _con_rechazo(regla, VIOLACION, "(" + "; ".join(detalle) + ")")
        return _aprobado(regla, f"inventarios identicos ({len(esperadas)} rutas)")
    raise ValueError("comparacion_inventario exige params 'alcance' conocido")


def evidencia_requerida(regla, objetivo, contexto=None):
    """Puerta de AVANCE: exige evidencia mecanica registrada en el contexto
    {"evidencias": {clave: {"presente": bool, "fuente": str}}} segun params
    {'evidencias_requeridas': [...]}. Si params declara 'campos_requeridos'
    (dict clave -> lista de campos, p. ej. 'ejecucion' para GH-07), cada campo
    debe existir y ser verdadero: la evidencia vale por ejecucion, no por
    asentimiento del agente. Falta o presente=false -> violacion.
    """
    params = regla.get("params") or {}
    evidencias = (contexto or {}).get("evidencias") or {}
    ausentes, incompletas = [], []
    for clave in params.get("evidencias_requeridas") or []:
        evidencia = evidencias.get(clave)
        if not isinstance(evidencia, dict) or not evidencia.get("presente") \
                or not str(evidencia.get("fuente") or "").strip():
            ausentes.append(clave)
            continue
        for campo in (params.get("campos_requeridos") or {}).get(clave) or []:
            if not evidencia.get(campo):
                incompletas.append(f"{clave}.{campo}")
    if ausentes or incompletas:
        detalle = []
        if ausentes:
            detalle.append("sin evidencia mecanica: " + ", ".join(ausentes))
        if incompletas:
            detalle.append("sin campos de ejecucion: " + ", ".join(incompletas))
        return _con_rechazo(regla, VIOLACION, "(" + "; ".join(detalle) + ")")
    return _aprobado(regla, "evidencia mecanica presente")


def patron_advertencia(regla, objetivo, contexto=None):
    """Aplica las regex de params {'patrones': [...]} sobre el contenido del
    objetivo (string). Si coincide -> DUDA (registra, no bloquea; accion del
    registro = 'duda'). Una regex invalida lanza excepcion y el motor la
    convierte en ERROR_TECNICO (fail-closed).
    """
    params = regla.get("params") or {}
    contenido = str(objetivo or "")
    patrones = params.get("patrones") or []
    hallados = [p for p in patrones if re.search(p, contenido, re.IGNORECASE)]
    if hallados:
        return _con_rechazo(regla, DUDA, "(patron(es): " + "; ".join(hallados) + ")")
    return _aprobado(regla, "sin patrones de advertencia")
