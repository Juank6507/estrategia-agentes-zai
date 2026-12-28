# PLAN -- estrategia v2.1

<!-- Ubicacion: estrategia/meta/plan_estrategia_v2.1.md (v2.1). Sede canonica de la P del ciclo
     v2.1. Materia prima: la especificacion v2.1 (GH-13 verifica la cobertura criterio->fase) y
     la ficha congelada firma 88dc0fc0830ac5fb13a915eabc0bb2cef74e4b247fda34e2e8c6c6536f5df3fd
     (GH-19: los ficheros modificados reales quedan dentro del grafo declarado). Orden interno
     aprobado: GRAMATICA-PRIMERO (la gramatica 4->5 tipos antes del banco que la ejecuta). -->

## 0. Identificacion

- **Elemento DCEPI:** P (planificacion) del ciclo v2.1; secuencia A (ciclo dedicado del EP).
- **Cobertura:** los 42 criterios (C-00.1..C-08.5) de los 9 items (C-00..C-08) de la ficha congelada tienen fase; la especificacion v2.1 cita cada id (GH-12) y este plan asigna cada criterio a SU fase (GH-13, cobertura completa sin exigir linealidad).

## 1. Fases (cada criterio con su fase)

**F-E — Especificacion (COMPLETADA):** `meta/spec_estrategia_v2.1.md` escrita con citacion completa.
- Criterios resueltos aqui: C-03.2 (sin verde no hay zip), C-03.3 (12 pasos), C-05.4 (panel), C-06.2 (sentencia_python), C-06.3 (manifiesto de sentencias), C-07.3 (720), C-08.2 (autoverificacion), C-08.3 (sentencia de actualizacion).

**F1 — Registro conciliado v2.1 (`guardrails/rules.yaml`):** version 2.0 → 2.1; reglas nuevas GH-22 (sentencias_ejecutables, con las sentencias del banco de la autoverificacion congeladas como params), GH-23 (portabilidad_sentencias), GH-24 (portabilidad_tests, catalogo cerrado de disparadores), GH-25 (diagnostico_salida), GH-26 (leccion_promovida), GH-06b (portabilidad_rutas, promovida a permanente); umbral max_lineas_modulo 520 → 720. Cada regla con su cable de rechazo completo {accion, mensaje, remediacion} (E3) y sin accion preguntar (E4).
- Criterios resueltos aqui: C-01.1, C-01.2, C-02.1, C-02.2, C-02.3, C-02.4, C-04.1, C-07.1, C-07.2.

**F2 — Validadores y gramatica en codigo (`guardrails/validators.py`; GRAMATICA-PRIMERO):** primero la gramatica: esquema sentencia_python (validacion de campos fijos) y su ejecucion en `_ejecutar_criterio` (quinto tipo del catalogo cerrado); despues los seis validadores: sentencias_ejecutables, portabilidad_sentencias, portabilidad_tests (AST, catalogo cerrado de disparadores y de maquinaria portable), diagnostico_salida, leccion_promovida, portabilidad_rutas. Funciones atomicas dentro de umbrales (GH-18).
- Criterios resueltos aqui: C-01.3, C-02.5, C-02.6, C-04.2, C-06.1.

**F3 — Motor (`guardrails/engine.py`):** import y despacho de los validadores nuevos; `ORDEN_PUERTA['embarque']` = [GH-22, GH-23, GH-24, GH-25, GH-26, GH-06, GH-06b, GH-07, GH-17] con --evidencias exigido (fail-closed); `_cargar_ficha` valida la gramatica de todos los criterios AL CARGAR (tipo fuera del catalogo cerrado o sentencia incompleta → ErrorRegistroInvalido, E1/E2); contexto de puerta para los validadores nuevos; CLI --fase acepta embarque.
- Criterios resueltos aqui: C-01.4 (soporte de ejecucion de C-06.1).

**F4 — Cerradura y panel (`guardrails/empaquetador.py` NUEVO, `guardrails/panel_estado.py` NUEVO):** empaquetador con paso 0 obligatorio (invoca --fase embarque con ficha + firma + evidencias; sin VERDE no hay zip), regeneracion del manifiesto SHA256 umbral cero, zip sin .git (L022), verificacion inventario zip==manifiesto==arbol, salida por download/ (GH-02); panel_estado.py que lee rules.yaml, ficha congelada, lecciones con destino (pendiente impresa) y _encendido.json (sin VERDE no hay panel; en el meta-proyecto lo declara).
- Criterios resueltos aqui: C-03.1, C-05.1, C-05.2.

**F5 — Registros del ciclo:** agent-learn/lecciones_aprendidas.md (campo destino por leccion, L001..L024; las sin promocion quedan `pendiente`); prompt_arranque.md (remision panel_estado en el Paso 1.5, cirugia minima, patron S119); meta/historial_versiones.md (entrada v2.1).
- Criterios resueltos aqui: C-04.3, C-05.3, C-08.1.

**F6 — Pruebas (`guardrails/tests/`):** casos nuevos por validador (esquema completo/incompleto; banco VERDE y fallo por compilacion/retorno/stdout; mundo propio cd+rutas; disparadores con y sin maquinaria portable; lecciones con y sin destino; rutas dentro y fuera del inventario; panel con y sin VERDE; empaquetador paso 0 fail-closed; puerta embarque); test_engine.py: conteo del registro 21 → 27; test_reglas_parametrizado.py: casos minimos de las 6 reglas nuevas.
- Criterios resueltos aqui: C-00.4, C-01.5, C-02.7, C-04.4, C-05.5, C-06.4, C-07.4, C-08.5.

**F7 — I-close (verificacion y cierre):** pytest VERDE; puerta `--fase pre` VERDE sobre la ficha v2.1; Crítico SUBAGENTE INDEPENDIENTE umbral cero (GH-17, Task sin permisos de escritura); evidencias v2.1; veredicto v2.1 con los 42 criterios OK desde ejecucion mecanica; C-00.1/C-00.2/C-00.3 re-verificados (asiento S141 y vision integral ya asentados); C-03.4 (la plantilla 12 pasos permanece sin la palabra embarque); C-08.4 (ficha presente).
- Criterios resueltos aqui: C-00.1, C-00.2, C-00.3, C-03.4, C-08.4.

**F8 — Empaquetado y entrega:** empaquetador paso 0 (embarque VERDE) → zip estrategia_v2.1.zip en download/ (GH-02) + MANIFIESTO_ENTREGA.txt regenerado (SHA256 umbral cero, VERSION 2.1); autoverificacion final: el paquete extraido pasa su propia bateria (pytest dentro del arbol extraido); puerta `--fase final` VERDE con evidencias; entrega al Director con la sentencia de actualizacion (ultima palabra; NH5); CZAI hereda al distribuir guardrails/ en su siguiente ciclo.
- Verificacion global aqui: GH-14 (veredicto completo), GH-16 (contraste final), GH-17 (Critico), GH-18 (umbrales), GH-19 (perimetro del grafo).

## 2. Grafo de intervencion (GH-19; excluidos download/, upload/)

 validators.py · engine.py · rules.yaml · empaquetador.py (NUEVO) · panel_estado.py (NUEVO) · tests (nuevos) · registros v2.1 (veredicto, evidencias; ficha ya congelada) · lecciones_aprendidas.md · prompt_arranque.md · historial_versiones.md · spec/plan v2.1 · MANIFIESTO_ENTREGA.txt · worklog_EP.md + espejo (NH20).
 **Fuera del grafo (sin cambios):** update_estrategia.ps1, plantillas/plantilla_script_entrega_proyecto.ps1, fichas historicas, GH-01..GH-21, la sentencia del Director.

## 3. Riesgos y orden interno

1. **Orden gramatica-primero:** la gramatica (F2 esquema + F3 carga) ANTES del banco que la ejecuta; sin esquema no hay sentencia que correr.
2. **Umbral 720:** la obra nueva crece a ~690 lineas en validators.py; el umbral se concilia (C-07), no se comprime codigo.
3. **Plantilla congelada:** ninguna fase toca la plantilla 12 pasos; C-03.4 de ausencia lo prueba en el cierre.
4. **pwsh volatil (GH-21):** re-provision en curso al inicio del ciclo (fuente oficial, version fijada 7.4.6); si el sandbox no lo permite, los ps1 NO cambian en este ciclo y la prevalidacion se hereda byte a byte de la v2.0 (PARSE_OK asentado); se asienta con honestidad en las evidencias.

---
*Plan de la fase P — estrategia v2.1. Autoria EP. Cobertura completa de los 42 criterios (GH-13); intervencion quirurgica dentro del grafo (GH-19).*
