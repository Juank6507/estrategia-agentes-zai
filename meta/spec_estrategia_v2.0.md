# ESPECIFICACION -- estrategia v2.0

<!-- Ubicacion: estrategia/meta/spec_estrategia_v2.0.md (v2.0). Sede canonica de la E del ciclo
     v2.0 del meta-proyecto. Conciliacion cerrada punto por punto por el Director (S131 propuesta
     del EP en 4 movimientos; S132 veredictos M1/M2+3er momento/M3; S133 aclaracion M4 -- el EP no
     puede hacer la actualizacion real en GitHub, la ultima palabra la dice la sentencia de
     actualizacion en su entorno -- y version 2.0 en lugar de v1.10.0; S134 adicion de C-08,
     leccion pwsh; S135 veredicto de lado -- la verificacion vive en el MOTOR de la estrategia).
     La ficha congelada es la materia prima de esta E (GH-12 verifica la citacion). -->

## 0. Identificacion del ciclo

- **Elemento DCEPI:** E (especificación) del ciclo **v2.0** del meta-proyecto estrategia.
- **Origen:** informe del agente CZAI v2.0 (guardrails del despertar) + respuesta CZAI (14 solicitudes SOL-01..14) + conciliación del Director en 4 movimientos (S131-S135).
- **Ficha de conciliación congelada:** `guardrails/registros/registro_conciliacion_estrategia_v2.0.yaml` — **firma SHA256 congelada: `a080ed006a998060d953a76a8aeef7cf568afd7ecc4449403f30e7f5710c9e9c`** (el motor la verifica al cargar, `--hash-ficha`; ficha alterada → no arranca, fail-closed E1/E2). Re-congelaciones asentadas: S133 (rectificación v2.0), S134 (+C-08), S135 (veredicto de lado C-08); firmas previas e3d3301f... y 403b2611... históricas.
- **Fuente de las solicitudes:** `upload/solicitudes_implementacion_estrategia_v1.0.md` del agente CZAI (solicitante; S130: 14/14 verificadas contra la v1.9.0, commit 8a9f123).

## 1. Qué falla y por qué (factores 1-5)

1. **Qué falla:** la estrategia v1.9.0 no conoce el despertar mecanizado de proyectos: el registro `_encendido.json` del script de arranque (arranque_czai.ps1, 977 líneas) no tiene regla ni validador en el motor; el Paso 1.5 del arranque solo PROVISIONA (no ENCENDIDO); el operativo llega sin guardrails (7 elementos); la plantilla del subagente declara el modelo "Crítico = el agente" en contradicción con P9/GH-17; y el entorno del agente pierde herramientas instaladas (precedente real S133: pwsh se perdió por reinicio del sandbox).
2. **Por qué falla:** las v1.9.1/v7.9 del proyecto CZAI avanzaron sin gobernanza (rectificación S130, sello M1 en S132); las sedes del despertar nunca se conciliaron como contenido de la estrategia; el operativo $OPERATIVO_KEEP quedó en 7 elementos; y nada obligaba a verificar el propio entorno del agente al encender.
3. **Dónde falla:** en rules.yaml (sin GH-20/GH-21), validators.py (sin validador del registro de encendido), prompt_arranque.md (Paso 1.5 con sede incompleta), update_estrategia.ps1 ($OPERATIVO_KEEP sin guardrails), plantilla del subagente (4 renglones al modelo v1.7), y 17 sedes de texto divergentes (SOL-04..14).
4. **Cómo reproducirlo:** arrancar un agente con el proyecto en ROJO — ningún hook lo bloquea (0 referencias a _encendido en guardrails/ v1.9.0); instalar pwsh en una sesión y asumirlo en la siguiente — se pierde silenciosamente.
5. **Qué debe pasar después:** el motor enforcementa el despertar (GH-20 lee el registro, GH-21 verifica herramientas volátiles con ruta de re-provision documentada); el Paso 1.5 ENCENDER EL ENTORNO DE TRABAJO es sede única; guardrails viaja como octavo elemento del operativo ($OPERATIVO_KEEP); la plantilla del subagente apunta al Crítico SUBAGENTE INDEPENDIENTE; y la entrega prevalidacion pwsh/-Prueba llega a tiro hecho a la sentencia de actualizacion del Director.

## 2. Solución (qué se construye)

**Reglas nuevas del registro (versión 2.0, catálogo GH-01..GH-21):**

| Regla | Validador | Garantía mecánica (punto conciliado) |
|---|---|---|
| GH-20 | registro_encendido | guardián del despertar: lee el registro `_encendido.json` del proyecto (contrato = código del script; VERDE y fresco permite trabajar; ROJO, ausente o antiguo bloquea con pieza y motivo, remite a la sentencia). TRES momentos de exigencia: nacimiento del agente, tras perdida de contexto, y a solicitud del Director (M2, S132) |
| GH-21 | herramienta_volatil | herramientas volátiles del encendido (C-08, S134/S135): verificación mecánica en el MOTOR de la estrategia (validators.py) — el encendido verifica pwsh y compañeras, nunca asume el estado de una sesión anterior; ante ausencia bloquea y remite a la ruta de re-provision (fuente oficial, versión fijada pwsh 7.4.6). La pieza en el script del proyecto es opcional-informativa |

**Alcance completo del despertar (C-02, P2 adjudicado):** el Paso 1.5 de prompt_arranque.md pasa a **ENCENDER EL ENTORNO DE TRABAJO** (provisionamiento + encendido mecanizado + herramientas volátiles, sede única patrón S119) con remisiones cortas en entorno.md, herramientas.md y worklog_template.md; la sentencia del comando sigue siendo del script del proyecto.

**Distribución (C-03, SOL-02, opción a):** guardrails/ entra como **octavo elemento** del `$OPERATIVO_KEEP` en update_estrategia.ps1 (que sube a v4.3.0); llegada homogénea sin duplicar la definición en dos repos; el MANIFIESTO se regenera en la misma pasada.

**Enmienda de plantilla (C-04, SOL-03):** los 4 renglones con el modelo v1.7 de plantillas/plantilla_prompt_subagente_dcepi.md pasan al Crítico SUBAGENTE INDEPENDIENTE con veredicto JSON de origen subagente (GH-17); enmienda quirúrgica, nada más se toca.

**Pasada única de texto (C-05, SOL-04..14, P11):** 17 correcciones de sede exacta (tabla §4); rango NH por remisión al contrato completo.

**Entrega prevalidacion (C-06, M4 aclarado S133):** todo artefacto PowerShell de la entrega se prueba en el sandbox con pwsh (PowerShell Core 7.4.6) y el modo `-Prueba` del script de arranque ANTES del empaquetado (demo real S133: exit 0 VERDE, 20 piezas); la mitad Windows del Director es confirmación final, no depuración; el EP no puede hacer la actualización real en GitHub — la **sentencia de actualizacion** ejecutada en su entorno es la única que toca los repos (NH5; push solo en la sentencia, L567/L628).

**Versión (C-07):** esta evolución es la **estrategia v2.0**, versión adjudicada por el Director (S133) en sustitución de la propuesta EP v1.10.0; artefactos: spec v2.0, plan v2.0, historial actualizado, ficha congelada y firmada, veredicto y evidencias del Gauntlet.

## 3. Validadores nuevos (clase Python, sin dependencias externas, NH29)

1. **`registro_encendido` (GH-20):** carga el registro JSON del despertar (ruta por params de la regla, sin rutas fijas — NH21); verifica claves mínimas del contrato (el contrato lo posee el código del script, la regla no copia comandos — un dato, un dueño); veredicto VERDE + fecha fresca (max_horas) → OK; ROJO/ausente/antiguo/claves faltantes → VIOLACION con pieza y motivo en el mensaje. Fail-closed.
2. **`herramienta_volatil` (GH-21):** para cada herramienta exigida (lista por params, p. ej. pwsh) verifica su presencia en el PATH del entorno (resolución multiplataforma); ausente → VIOLACION con la remisión a la ruta de re-provision documentada en la spec (fuente oficial, versión fijada pwsh 7.4.6). Nunca asume el estado de una sesión anterior. Fail-closed.

## 4. Tabla de criterios de la ficha congelada (sede exacta de cada C-XX.k)

| Id | Tipo | Sede (objetivo) | Patrón / comprobación | Garantiza |
|---|---|---|---|---|
| C-00.1 | presencia | worklog_EP.md | S132 | sello de gobierno (M1) registrado verbatim |
| C-00.2 | presencia | worklog_EP.md | solicitante | frontera CZAI solicitante asentada |
| C-01.1 | presencia | guardrails/rules.yaml | GH-20 | regla del guardián del despertar |
| C-01.2 | presencia | guardrails/validators.py | _encendido | validador que lee el registro |
| C-01.3 | presencia | guardrails/rules.yaml | nacimiento | 1er momento de exigencia |
| C-01.4 | presencia | guardrails/rules.yaml | perdida de contexto | 2.º momento de exigencia |
| C-01.5 | presencia | guardrails/rules.yaml | solicitud del Director | 3er momento de exigencia (M2) |
| C-01.6 | test_existente | guardrails/tests | pytest -q → exit 0 | batería verde |
| C-02.1 | presencia | prompt_arranque.md | ENCENDER EL ENTORNO DE TRABAJO | sede única del despertar |
| C-02.2 | ausencia | prompt_arranque.md | PROVISIONAR EL ENTORNO DE TRABAJO (0) | título antiguo retirado |
| C-02.3 | presencia | prompt_arranque.md | fullstack | provisionamiento integrado |
| C-02.4 | presencia | agent-context/entorno.md | encendido | remisión (patrón S119) |
| C-02.5 | presencia | agent-context/herramientas.md | encendido | remisión (patrón S119) |
| C-02.6 | presencia | plantillas/worklog_template.md | encendido | remisión (patrón S119) |
| C-03.1 | presencia | update_estrategia.ps1 | guardrails | octavo elemento del $OPERATIVO_KEEP |
| C-03.2 | presencia | meta/spec_estrategia_v2.0.md | OPERATIVO_KEEP | distribución conciliada en la spec |
| C-03.3 | presencia | meta/spec_estrategia_v2.0.md | octavo elemento | distribución conciliada en la spec |
| C-04.1 | ausencia | plantillas/plantilla_prompt_subagente_dcepi.md | ico = el agente (0) | modelo v1.7 retirado (renglón ciclo) |
| C-04.2 | ausencia | plantillas/plantilla_prompt_subagente_dcepi.md | ico (el agente) (0) | modelo v1.7 retirado (cierre) |
| C-04.3 | ausencia | plantillas/plantilla_prompt_subagente_dcepi.md | ) instancia esta plantilla (0) | modelo v1.7 retirado (cabecera) |
| C-04.4 | presencia | plantillas/plantilla_prompt_subagente_dcepi.md | SUBAGENTE INDEPENDIENTE | modelo P9/GH-17 instalado |
| C-04.5 | presencia | plantillas/plantilla_prompt_subagente_dcepi.md | GH-17 | regla citada |
| C-05.1 | presencia | agent-context/dcepi.md | NH23, NH27, NH28, NH29 | SOL-04 lista mínima canónica (contrato) |
| C-05.2 | ausencia | agent-context/entorno.md | la valida el Director (0) | SOL-05 sustituida por contraste mecánico |
| C-05.3 | ausencia | agent-context/dcepi.md | ico/supervisor (0) | SOL-06 bucle D7 al Crítico subagente |
| C-05.4 | ausencia | plantillas/plantilla_baremo_estrategico.md | ico/supervisor (0) | SOL-06 baremo al Crítico subagente |
| C-05.5 | ausencia | agent-context/dcepi.md | es el propio agente (0) | SOL-07 texto único punto 4 con enmienda v1.9 |
| C-05.6 | ausencia | meta/plan_estrategia_v1.9.0.md | 271ab9aa (0) | SOL-08 firma vencida retirada |
| C-05.7 | presencia | meta/plan_estrategia_v1.9.0.md | 699a5c05 | SOL-08 firma vigente fijada |
| C-05.8 | ausencia | agent-context/herramientas.md | v4.1.0 (0) | SOL-09 versión sincronizada |
| C-05.9 | ausencia | agent-context/dcepi.md | v4.1.0 (0) | SOL-09 versión sincronizada |
| C-05.10 | ausencia | premisa_respuesta.md | NH1-NH23 (0) | SOL-10 rango NH por remisión |
| C-05.11 | presencia | premisa_respuesta.md | contrato completo | SOL-10 remisión al contrato |
| C-05.12 | ausencia | prompt_arranque.md | Version: v1.7 (0) | SOL-11 etiqueta que fija la estrategia |
| C-05.13 | ausencia | agent-learn/anti_patrones.md | prompt_arranque.md v1.2 (0) | SOL-12 referencia v1.2 retirada |
| C-05.14 | ausencia | agent-learn/patrones_recurrentes.md | prompt_arranque.md v1.2 (0) | SOL-12 referencia v1.2 retirada |
| C-05.15 | ausencia | agent-learn/patrones_recurrentes.md | dcepi.md v1.2 (0) | SOL-12 referencia v1.2 retirada |
| C-05.16 | ausencia | agent-learn/patrones_recurrentes.md | nothing else (0) | SOL-13 sin inglés |
| C-05.17 | ausencia | agent-learn/preferencias_director.md | [Categor (0) | SOL-14 bloque plantilla retirado |
| C-06.1 | presencia | meta/spec_estrategia_v2.0.md | pwsh | prevalidacion en la spec (C-06) |
| C-06.2 | presencia | meta/spec_estrategia_v2.0.md | -Prueba | modo de prueba del script CZAI |
| C-06.3 | presencia | meta/spec_estrategia_v2.0.md | prevalidacion | entrega pre-validada documentada |
| C-06.4 | presencia | meta/spec_estrategia_v2.0.md | sentencia de actualizacion | última palabra del Director (S133) |
| C-07.1 | presencia | meta/historial_versiones.md | v2.0 | historial actualizado |
| C-07.2 | presencia | meta/spec_estrategia_v2.0.md | C-07 | versión documentada en la spec |
| C-07.3 | inventario | guardrails/registros/registro_conciliacion_estrategia_v2.0.yaml | existe | ficha congelada presente |
| C-07.4 | test_existente | guardrails/tests | pytest -q → exit 0 | batería verde |
| C-08.1 | presencia | guardrails/rules.yaml | GH-21 | regla de herramientas volátiles |
| C-08.2 | presencia | guardrails/rules.yaml | pwsh | herramienta clave nombrada |
| C-08.3 | presencia | guardrails/rules.yaml | volatil | volatilidad declarada en la regla |
| C-08.4 | presencia | prompt_arranque.md | volatil | sede del encendido integra la verificación |
| C-08.5 | presencia | meta/spec_estrategia_v2.0.md | re-provision | ruta de re-provisión documentada |
| C-08.6 | presencia | meta/spec_estrategia_v2.0.md | 7.4.6 | versión fijada pwsh |
| C-08.7 | presencia | guardrails/validators.py | GH-21 | conexión regla↔validador (S135) |

## 5. Fuera del alcance

Nada fuera del grafo declarado en la ficha (GH-19). H0-H9 permanecen DIFERIDOS con asiento (S126) salvo entrega del documento por el Director. El script de arranque del proyecto (arranque_czai.ps1) NO se modifica por esta E (competencia del proyecto CZAI; su pieza de pwsh es opcional-informativa, S135). La pasada de texto no altera la gobernanza v1.9 (solo las 17 sedes conciliadas).
