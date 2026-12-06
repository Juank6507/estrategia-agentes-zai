# ESPECIFICACION -- estrategia v1.9.0

<!-- Ubicacion: estrategia/meta/spec_estrategia_v1.9.0.md (v1.9.0). Sede canonica de la E del
     ciclo v1.9.0. Conciliacion cerrada por el Director punto por punto (S121 trace
     1a24cfb951b14a15: P0-P12; S122 trace 1a24d092e37cb841: cierre P1 y P7/P8 absorbidos en
     P4/P5). La ficha congelada es la materia prima de esta E (GH-12 verifica la citacion). -->

## 0. Identificacion del ciclo

- **Elemento DCEPI:** E (especificación) del ciclo **v1.9.0** del meta-proyecto estrategia.
- **Origen:** informe del agente CZAI (lagunas DCEPI/EPI, contexto_zai v7.0→v7.4) + conciliación estructurada P0-P12 del Director (S121) con cierre en S122.
- **Ficha de conciliación congelada:** `guardrails/registros/registro_conciliacion_estrategia_v1.9.0.yaml` — **firma SHA256 congelada por el Director: `699a5c052a949a3c95c628f1ea2bddd2b7e2b5c2be06d5aa1808c3413d252d03`** (el motor la verifica al cargar, `--hash-ficha`; ficha alterada → no arranca, fail-closed E1/E2). Nota de congelación: re-congelaciones asentadas en el asiento S122 del worklog antes de la primera pasada verde de la puerta: ajuste de caso del criterio C-09.2 al texto EXACTO del método ("SUBAGENTE INDEPENDIENTE") y ampliación del grafo a 23 entradas por C1/P11 (modificación pre-cíclica de la S119 en herramientas.md que viaja en la entrega + entrada de directorio sin rastrear guardrails/registros); el contenido de la conciliación P0-P12 es intocado.

## 1. Qué falla y por qué (factores 1-5)

1. **Qué falla:** los guardrails vigentes (GH-01..GH-11) garantizan mecánica de entrega e integridad, pero NADA garantiza que lo conciliado en C llegue implementado: la cadena CEPIC se rompe en C→E y el Gauntlet prueba solo lo que el agente eligió probar (lagunas L1-L10 del informe CZAI, confirmadas contra el repo en S120).
2. **Por qué falla:** las decisiones de conciliación viven en prosa (markdown) que el motor no puede ejecutar; el Gauntlet nace de sentencias escritas por el propio agente (juez y parte en la cobertura); el contraste final es una instrucción sin enforcement; el barrido solo mira la ausencia, no la presencia.
3. **Dónde falla:** en los eslabones C→E (omisión en la spec), E→P (criterios sin fase), P→I (fases sin veredicto) y en la puerta de empaquetado (contraste final no mecánico).
4. **Cómo reproducirlo:** conciliar un punto y omitirlo en la spec — hoy ningún hook bloquea (evidencia: reglas del registro v1.8 sin validador de trazabilidad).
5. **Qué debe pasar después:** cada tarea conciliada (id C-XX) y cada subelemento (criterio C-XX.k) de la ficha congelada queda citado en la spec, asignado a alguna fase del plan, implementado y verificado mecánicamente por el motor; el Gauntlet ejecuta los criterios congelados de la ficha; el contraste final es una puerta mecánica del empaquetado.

## 2. Solución (qué se construye)

El motor `guardrails/` se amplía con **4 validadores nuevos** (clase Python, sin dependencias externas, NH29):

1. **`trazabilidad_registro`** — roles `spec`, `plan` y `veredictos`: compara los ids de la ficha congelada contra el documento objetivo (la spec debe citar C-XX y C-XX.k; el plan debe citar cada C-XX.k en ALGUNA fase, sin exigir linealidad; el veredicto del Gauntlet debe cubrir cada C-XX.k con estado OK).
2. **`ejecucion_criterios`** — ejecuta TODOS los criterios de la ficha congelada (alcance `gauntlet` y alcance `contraste`): presencia, ausencia, test_existente e inventario; los comandos de prueba solo se ejecutan si su prefijo está en la lista de prefijos autorizados de la regla (catálogo cerrado, fail-closed).
3. **`calidad_estatica`** — análisis AST mecánico con umbrales conciliados (longitud de función, parámetros, decisiones, renglones por módulo): la calidad (buenas prácticas, OOP, modularización, atomicidad) se garantiza por umbral, no por valoración.
4. **`perimetro_grafo`** — los ficheros modificados reales deben quedar DENTRO del grafo declarado en la ficha (intervención quirúrgica: nada fuera del grafo; exenciones declaradas en params de la regla).

Y con ellos **8 reglas nuevas deterministas** en el registro (versión 1.9):

| Regla | Validador | Garantía mecánica (punto conciliado) |
|---|---|---|
| GH-12 | trazabilidad_registro (rol spec) | toda la ficha citada en la spec (C-02) |
| GH-13 | trazabilidad_registro (rol plan) | todo criterio en alguna fase del plan (C-03) |
| GH-14 | trazabilidad_registro (rol veredictos) | todo criterio con veredicto OK (C-04) |
| GH-15 | ejecucion_criterios (gauntlet) | Gauntlet desde la ficha congelada (C-05) |
| GH-16 | ejecucion_criterios (contraste) | contraste final en puerta de empaquetado (C-06) |
| GH-17 | evidencia_requerida | Crítico subagente con origen (C-09) |
| GH-18 | calidad_estatica | calidad estática con umbrales (C-08) |
| GH-19 | perimetro_grafo | grafo quirúrgico respetado (C-04) |

**Puerta del motor (skill):** el motor gana un modo `--ficha` (`--fase pre|final`) que carga la ficha congelada con verificación de firma, ejecuta GH-12..GH-19 en orden canónico y aplica fail-closed total: `--fase pre` para el Gauntlet por elemento; `--fase final` para la puerta de empaquetado (contraste final mecánico).

## 3. Criterios verificables de la E (nacidos de la ficha congelada; GH-12 los exige citados)

| Criterio | Item conciliado | Verificación (tipo, objetivo, patrón/resultado esperado) |
|---|---|---|
| C-00.1 | C-00 premisa CEPIC/skill/hooks mecánicos | presencia `CEPIC` en esta spec |
| C-00.2 | C-00 | presencia `trazabilidad_registro` en validators.py |
| C-00.3 | C-00 | presencia `ejecucion_criterios` en validators.py |
| C-01.1 | C-01 ficha congelada con firma | inventario de la ficha en guardrails/registros/ |
| C-01.2 | C-01 | presencia de la firma (palabra `firma`) en esta spec |
| C-01.3 | C-01 | presencia de verificación `hash_ficha` en engine.py |
| C-02.1 | C-02 trazabilidad C→E | presencia `GH-12` en rules.yaml |
| C-02.2 | C-02 | presencia `C-02` en esta spec |
| C-03.1 | C-03 trazabilidad E→P | presencia `GH-13` en rules.yaml |
| C-03.2 | C-03 | presencia `C-03` en el plan |
| C-04.1 | C-04 trazabilidad P→I | presencia `GH-14` en rules.yaml |
| C-04.2 | C-04 grafo quirúrgico | presencia `perimetro_grafo` en validators.py |
| C-04.3 | C-04 | presencia `grafo` en el plan |
| C-05.1 | C-05 Gauntlet desde C | presencia `GH-15` en rules.yaml |
| C-05.2 | C-05 | test_existente `python3 -m pytest guardrails/tests -q` → exit 0 |
| C-06.1 | C-06 contraste final mecánico | presencia `GH-16` en rules.yaml |
| C-06.2 | C-06 | presencia `fase final` en engine.py |
| C-07.1 | C-07 catálogo cerrado | presencia `presencia` en rules.yaml |
| C-07.2 | C-07 barrido de ausencia | ausencia `preguntar_director` en rules.yaml = 0 |
| C-07.3 | C-07 | test_existente `python3 guardrails/engine.py --rules guardrails/rules.yaml --staged` → exit 0 |
| C-08.1 | C-08 calidad estática | presencia `GH-18` en rules.yaml |
| C-08.2 | C-08 | presencia `calidad_estatica` en validators.py |
| C-09.1 | C-09 Crítico subagente | presencia `GH-17` en rules.yaml |
| C-09.2 | C-09 | presencia `subagente independiente` en dcepi.md |
| C-09.3 | C-09 | inventario del veredicto del Gauntlet del Crítico |
| C-10.1 | C-10 ficha por proyecto | presencia `por proyecto` en README del motor |
| C-11.1 | C-11 exención / re-ciclo | presencia `exento` en dcepi.md |
| C-12.1 | C-12 versión v1.9.0 | presencia `v1.9.0` en historial_versiones.md |

## 4. Qué no se toca (factor 6)

Todo lo no listado en el grafo de la ficha congelada (21 ficheros): contrato.md, premisa_respuesta.md, prompt_arranque.md, plantillas/, update_estrategia.ps1, entorno.md, herramientas.md (§9 del daemon intacta), lecciones_aprendidas.md, tests unitarios existentes de los 5 validadores originales (excepto conftest/test_engine/test_reglas_parametrizado, que se amplían para el registro de 19 reglas y 9 validadores), auditoría del motor y el flujo instaladores.

## 5. Precondiciones e invariantes

- El registro `rules.yaml` pasa de 11 a 19 reglas (todas con cable de rechazo completo, E3; ninguna consulta al Director en vuelo, E4 — el barrido C-07.2 lo garantiza con 0 coincidencias); su firma nueva se recalcula y publica tras la edición.
- La firma de la ficha congelada NO se recalcula jamás dentro del ciclo: la ficha está congelada (C-01); cualquier cambio exigiría re-conciliación (C1).
- Portabilidad dual NH29: Python 3 estándar, sin dependencias externas; parser YAML mínimo propio; todo verificable en Linux (sandbox) y en Windows del Director con las mismas sentencias.
- Exención conciliada (C-11): los ciclos de mantenimiento menor con orden completa del Director quedan EXENTOS de ficha; el mecanismo no se aplica a ellos.
- La mitad Windows (I.3.b) viaja con las sentencias de la entrega (patrón v1.5+); el veredicto del Gauntlet de esta entrega es del sandbox Linux y se re-valida en Windows por construcción.

## 6. Barrido anti-retirados y de presencia (v1.9)

- Ausencia (patrón vigente): la notación retirada del método (§1 dcepi.md) sigue en 0 coincidencias en archivos operativos.
- Presencia (nueva): cada criterio de la sección 3 verifica que lo conciliado ESTÁ, no solo que lo retirado NO está — es la mitad que faltaba (P7).
