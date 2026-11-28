# ESPECIFICACIÓN ESTRATEGIA v1.8 — elemento E del ciclo v1.8

<!-- Sede: estrategia/meta/spec_estrategia_v1.8.md. Emitida en la E del ciclo v1.8 (2026-11-28),
     tras el cierre de la conciliación del Director (S112-S113: motor único, decisiones
     vinculantes). Este fichero es la memoria integral de la E; la respuesta al Director la
     resume en lenguaje natural. El código vive en guardrails/; esta spec recuerda, no
     sostiene (AP18): la sede operativa del enforcement es el motor y el contrato. -->

## 0. Origen

Dos fallos REALES del ciclo v1.7 en producción (post-mortem CZAI, conciliado por el
Director en S112-S113):

- **F1 — auto-veredicto aceptado sin evidencia:** un Crítico aceptó el "verde" declarado por
  el subagente sin exigir las salidas reales de las sentencias del baremo. Juez y parte: la
  verificación que debía existir no existía como control mecánico.
- **F2 — zip con carpetas ausentes no detectadas:** la entrega incluyó un paquete con
  carpetas completas faltantes; la checklist verificó FICHEROS modificados, no carpetas
  completas, y el faltante viajó hasta producción.

Conciliación del Director (S112-S113, vinculante): la Capa 3 del contrato (verificación
programática post-hoc) se convierte en **enforcement EN VUELO** mediante un **MOTOR ÚNICO**
(criterio del Director: pequeño y reutilizable), con las reglas como datos en un registro
conciliado. La estadística externa de fracaso de proyectos de IA (el "94%" que circula en
informes externos) se cita SOLO como motivación externa NO verificada en disco (NH25):
jamás como criterio, evidencia o umbral del método.

## 1. El motor único (propiedades E1-E4 completas)

Sede: `guardrails/engine.py` (+ biblioteca `guardrails/validators.py`). API única:
`validar(regla, objetivo, contexto) -> Veredicto` (dataclass: `estado, regla_id, mensaje,
remediacion`).

- **E1 — Fail-closed:** el validador determinista que falla devuelve VIOLACIÓN (con el cable
  de rechazo del registro: mensaje y remediación). Cualquier excepción interna — regex
  inválida, validador desconocido, contexto roto — se convierte en ERROR TÉCNICO (bloqueo,
  exit 2). Ningún fallo técnico deja pasar nada.
- **E2 — Integridad del registro:** `verificar_hash_registro(ruta, hash_esperado)` (SHA256).
  El registro conciliado es un objeto de la conciliación: alterado → el motor no arranca.
- **E3 — Toda regla lleva cable de rechazo:** `cargar_registro()` valida la estructura
  completa (`id, nh, descripcion, clase, validador, params, rechazo{accion, mensaje,
  remediacion}`); falta cualquier campo → `ErrorRegistroInvalido` (no hay regla sin
  consecuencia mecánica).
- **E4 — Sin consultas al Director en vuelo:** las únicas acciones de rechazo válidas son
  `bloquear` (exit 2) y `duda` (permitir + registrar en audit.log). Una acción
  `preguntar_director` — o cualquier texto de rechazo que consulte al Director — invalida el
  registro. El Director interviene SOLO en la conciliación (P4 intacto).

CLI: `python3 guardrails/engine.py --rules guardrails/rules.yaml --staged
[--hash-esperado HEX]`. Valida los ficheros staged (`git diff --cached --name-only`; sin
repo git: stdin o lista vacía), imprime cada veredicto no-OK como
`GH-XX [VIOLACION|DUDA] mensaje. Remediación: ...`, asienta las DUDA en
`guardrails/audit.log` y sale 0 (todo OK o solo dudas) / 2 (alguna VIOLACIÓN o ERROR
TÉCNICO). Sin dependencias externas: Python 3 estándar con parser YAML mínimo propio.

## 2. Semántica de veredictos

| Veredicto | Cuándo | Efecto |
|---|---|---|
| OK | sin incidencia | continuar |
| VIOLACIÓN | regla DETERMINISTA incumplida | bloquear (exit 2) con mensaje y remediación del registro |
| DUDA | regla HEURÍSTICA coincidente | permitir + registrar en audit.log; JAMÁS bloquea en vuelo (E4) |
| ERROR TÉCNICO | excepción interna o registro inválido | bloquear (exit 2), fail-closed (E1) |

Calibración de veredictos (D4 del INFORME-EP-002): lo DETERMINISTA bloquea porque su fallo
es verificable mecánicamente; lo HEURÍSTICO solo advierte y se registra, para calibrar sus
patrones con datos reales (audit.log) sin frenar el trabajo legítimo. La calibración se
concilia en la C, nunca se improvisa en vuelo.

## 3. El registro conciliado (rules.yaml, version 1.8)

Encabezado del registro: solo el Director lo modifica (NH28/E2); hash verificado por el
motor al cargar (E2); toda regla DEBE llevar cable de rechazo (E3); ninguna acción puede
ser preguntar al Director (E4).

Hash SHA256 del registro v1.8 (fichero íntegro): `fa94dfc62a2bd4312127f17d5f8d3ef19c65a89d889c45f54fcd90bc4188b556`.

| Regla | NH | Contenido | Clase | Validador | Cable de rechazo |
|---|---|---|---|---|---|
| GH-01 | NH5 | commit/push bloqueados; merge permitido | determinista | guardia_comando | bloquear |
| GH-02 | NH6 | entregables solo por download/ (marcador I.3.a) | determinista | guardia_ruta | bloquear |
| GH-03 | NH12 | completitud: modificados vs incluidos, baseline manifiesto anterior | determinista | comparacion_inventario | bloquear |
| GH-04 | NH20 | worklog EP append-only; reescritura bloqueada | determinista | guardia_ruta | bloquear |
| GH-05 | NH29 | tests superados en DOS entornos antes de empaquetar | determinista | evidencia_requerida | bloquear |
| GH-06 | sin NH directa (mecanismo CZAI/L021) | inventario recursivo zip↔repo↔manifiesto | determinista | comparacion_inventario | bloquear |
| GH-07 | NH27 | veredicto Gauntlet desde EJECUCIÓN mecánica (campo `ejecucion`), no asentimiento | determinista | evidencia_requerida | bloquear |
| GH-08 | sin NH directa (mecanismo CZAI) | contraste auditoría↔workspace sin pendientes antes de done | determinista | evidencia_requerida | bloquear |
| GH-09 | NH18 | parche quirúrgico (indicadores de reescritura completa) | heurística | patron_advertencia | duda |
| GH-10 | NH21 | sin hardcoding (rutas absolutas de usuario, de Windows, credenciales) | heurística | patron_advertencia | duda |
| GH-11 | NH25 | datos reales sin sintéticos en contextos reales | heurística | patron_advertencia | duda |

Nota de transparencia (NH21/baremo): los patrones de GH-10 se escriben en el registro con
clases de carácter (`/hom[e]/...`, `C:[\\]`) para que el propio registro no contenga los
literales que el barrido anti-hardcoding grep-a en guardrails/; la semántica de detección
es idéntica.

**Indecidibles sin hook en Capa 1/2** (quedan en las capas de consulta y veredicto JSON;
no son mecánicamente decidibles en vuelo): la calidad de la conciliación misma (C), el
veredicto del Crítico y su contraste final contra lo conciliado (Capa 2), NH28 (solo el
Director concilia), NH1/NH2 (lectura de premisa y contexto), la honestidad de los
checkmarks y la sincronía de espejos entre documentos. El motor no los sustituye: los
refuerza liberando la atención para lo que solo un agente puede juzgar.

## 4. Biblioteca de 5 validadores (validators.py)

| Validador | Objetivo | Contexto | Reglas | Comportamiento |
|---|---|---|---|---|
| guardia_ruta | ruta | {"operacion": entrega/escritura/append, contenidos} | GH-02, GH-04 | ubicación autorizada (download/); append-only por comparación de contenidos (prefijo/subcadena) |
| guardia_comando | comando string | — | GH-01 | `permitidos` se evalúan ANTES; `prohibidos` violan |
| comparacion_inventario | — | {"modificados"/"incluidos"} o {"esperadas"/"presentes"} | GH-03, GH-06 | delta de inventarios recursivos (ficheros Y carpetas); faltantes/extras; sin inventarios → violación (no se puede declarar completitud sin datos) |
| evidencia_requerida | — | {"evidencias": {clave: {presente, fuente, ...}}} | GH-05, GH-07, GH-08 | puerta de avance: presente + fuente; `params.campos_requeridos` exige campos de ejecución (GH-07: `ejecucion`) |
| patron_advertencia | contenido string | — | GH-09, GH-10, GH-11 | regex del registro → DUDA (registra, no bloquea); regex inválida → ERROR TÉCNICO |

Cero hardcoding (NH21): ningún validador contiene rutas ni valores del proyecto; todo
entra por los `params` de la regla y por el `contexto` que aporta quien invoca.

## 5. Regla de oro de consulta (lista cerrada + E4)

Motivos legítimos de consulta al Director — SOLO en la conciliación (C), nunca en vuelo:
1. **Ambigüedad que impide continuar** (lo conciliado no alcanza para decidir).
2. **Bloqueo técnico no auto-remediable** (proceso externo caído, acceso ausente).
3. **Conflicto entre reglas conciliadas** (una norma manda A y otra B).

NUNCA son motivo las preguntas de ejecución (cómo hacer lo ya conciliado): eso se resuelve
con el método, el contrato, las lecciones y el worklog. El motor materializa E4: duda =
permitir + registrar; jamás interrumpe al Director en vuelo. El contador de consultas en
vuelo se auto-declara en el informe (`report.py --consultas N`) desde el worklog.

## 6. Instalación y portabilidad (NH29)

- `guardrails/install.sh` (bash portable) y `guardrails/install.ps1` (gemelo PowerShell
  exacto): (1) verifican `python3`; (2) `git config core.hooksPath guardrails/hooks` desde
  la raíz del repo (`git rev-parse --show-toplevel`); (3) `chmod +x` del hook (solo bash);
  (4) imprimen la instrucción post-clonado.
- **Post-clonado (I.3.e):** tras cada re-clonado se re-ejecuta el instalador — `.git/config`
  no viaja en las entregas.
- `hooks/pre-commit`: shim bash de una línea (`exec python3 .../engine.py --rules
  .../rules.yaml --staged`), sin rutas absolutas, propaga el exit code.
- Motor y biblioteca: Python puro estándar (portable por construcción); sin comandos
  Unix-only fuera del shim bash. El 100% de funcionalidad debe verificarse en AMBOS
  entornos (sandbox Linux + Windows del Director), como cualquier implementación (I.3.b).

## 7. Report y métricas

`python3 guardrails/report.py [--audit guardrails/audit.log] [--consultas N]`:
total de bloqueos (VIOLACIÓN + ERROR TÉCNICO, ambos interrumpen) vs dudas (DUDA, se
permiten y registran); tasa de duda por regla (dudas/(dudas+bloqueos) cuando hay eventos);
sección "consultas al Director en vuelo" con el contador auto-declarado (--consultas N;
objetivo E4: 0). El audit.log usa el formato `ISO8601|regla_id|estado|mensaje` y alimenta
la calibración de los patrones heurísticos (D4).

## 8. Absorción de las decisiones §5 del INFORME-EP-002

| Decisión | Absorción en la v1.8 |
|---|---|
| D1 — lotes deterministas primero | las 8 reglas deterministas (GH-01..GH-08) bloquean; las 3 heurísticas (GH-09..GH-11) solo advierten: primero lo mecánicamente verificable, después la calibración |
| D2 — estadística externa como motivación solo | el "94%" se cita SOLO en §0 como motivación externa no verificada en disco; cero criterios, umbrales o comparativas del método apoyadas en ella (NH25) |
| D3 — híbrido viaja en el repo | guardrails/ vive dentro del repo de la estrategia (no en herramienta externa): las reglas GH y sus tests viajan con cada entrega y sobreviven al re-clonado (L019) |
| D4 — calibración de veredictos | determinista→bloquea, heurística→registra; audit.log alimenta la calibración de patrones conciliada en la C (§2) |
| D5 — instalador con gemelo | install.sh + install.ps1 gemelos estructurales (§6), portabilidad dual completa (NH29) |

## 9. Aprendizajes asociados

- **L020** — Toda verificación que deba existir es exigida por una herramienta que bloquea
  el avance (lecciones_aprendidas.md).
- **L021** — La completitud de una entrega se comprueba por inventario recursivo de
  carpetas (lecciones_aprendidas.md).
- **AP19** — Aceptar el auto-veredicto del subagente como propio sin evidencia de ejecución
  (anti_patrones.md).

## 10. Invariantes

1. Las 29 NH quedan intactas (numeración NH1-NH29 sin huecos; la enmienda al contrato es
   UNA línea bajo la tabla de capas).
2. P4 intacto: el Director SOLO en la conciliación; ninguna regla GH consulta al Director
   en vuelo (E4).
3. NH28 vigente: solo el Director concilia reglas nuevas; el registro lo firma su hash (E2).
4. El motor se somete a sus propias reglas: su Gauntlet es la suite pytest de
   guardrails/tests (56 pruebas), su salida cuenta con el mismo rigor que la de cualquier
   script, y el paquete que lo entregue deberá pasar GH-05/GH-06/GH-07/GH-08.
5. NH18 respetado en el canon: contrato.md +1 línea; dcepi.md +2 notas (v1.8); historial
   +1 entrada; agent-learn en append; nada reescrito.
