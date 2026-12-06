# PLAN -- estrategia v1.9.0

<!-- Ubicacion: estrategia/meta/plan_estrategia_v1.9.0.md (v1.9.0). Sede canonica de la P del
     ciclo v1.9.0. Responde a la spec v1.9.0 y a la ficha congelada (firma 271ab9aa...). El
     Director NO valida el plan: en P solo prioriza el orden (dcepi.md §6); la cobertura
     criterio→fase la verifica GH-13 (P3: sin exigir linealidad). -->

## 1. Fases (orden de ejecución)

- **F1 — Ficha congelada (artefacto de la C):** crear `guardrails/registros/registro_conciliacion_estrategia_v1.9.0.yaml` con los 13 items C-00..C-12 y 28 criterios del catálogo cerrado; congelar y calcular la firma SHA256 que la spec publica.
- **F2 — Especificación (E):** `meta/spec_estrategia_v1.9.0.md` citando la firma y cada id C-XX y C-XX.k (la citación completa la garantiza GH-12).
- **F3 — Validadores nuevos (clase Python):** `guardrails/validators.py` +4 validadores (`trazabilidad_registro`, `ejecucion_criterios`, `calidad_estatica`, `perimetro_grafo`), cada función dentro de los umbrales de calidad que la propia regla GH-18 enforcementa.
- **F4 — Puerta del motor (skill):** `guardrails/engine.py` +4 entradas en VALIDADORES y modo `--ficha` con `--hash-ficha` (verificación E2 de la ficha), `--fase pre|final`, `--evidencias` y `--salida-veredictos`.
- **F5 — Registro de reglas:** `guardrails/rules.yaml` versión 1.9 con GH-12..GH-19 (deterministas, cable de rechazo completo, sin consultas al Director); firma nueva publicada.
- **F6 — Gauntlet de tests:** ampliar conftest/test_engine/test_reglas_parametrizado (19 reglas, 9 validadores) y añadir 4 ficheros de pruebas nuevas (uno por validador); suite 100% verde en sandbox.
- **F7 — Enmiendas de método (NH18 quirúrgicas):** `agent-context/dcepi.md` — ficha y congelación en C, citación de ids en E, cobertura no lineal en P, grafo y Gauntlet desde ficha en I, Crítico subagente independiente (P9), exención de parches menores (P11).
- **F8 — Documentación del motor e historial:** `guardrails/README.md` (motor v1.9, ficha por proyecto) y `meta/historial_versiones.md` (entrada v1.9.0, newest-first).
- **F9 — Crítico independiente (P9, dogfooding):** lanzar el subagente verificador del Gauntlet; consolida el veredicto por criterio (C-XX.k) en `guardrails/registros/veredicto_gauntlet_estrategia_v1.9.0.yaml` y las evidencias en `guardrails/registros/evidencias_estrategia_v1.9.0.yaml`.
- **F10 — Puerta de empaquetado (I.3.a):** `--fase final` del motor (GH-12..GH-19, contraste final mecánico GH-16) + puertas v1.8 vigentes (GH-03, GH-05, GH-06, GH-07, GH-08 por API) + manifiesto regenerado + zip en download/ + sentencias; asiento S122 en worklog con espejo.

## 2. Grafo de intervención (P4: se declara ANTES de tocar; GH-19 enforcementa el perímetro)

Las 23 entradas del grafo congelado de la ficha (22 ficheros + la carpeta de registros; incluye la modificación pre-cíclica de la S119 en herramientas.md que viaja en esta entrega) (motor, registros, tests, método, historial, spec, plan, manifiesto, worklogs). NADA fuera del grafo; los canales `download/` y `upload/` del workspace quedan excluidos en params de GH-19 (no son repo). La regresión (C-05.2) garantiza no romper el código existente: la suite completa debe seguir en verde tras cada fase.

## 3. Cobertura criterio→fase (P3: cobertura completa, sin linealidad; GH-13 la verifica)

| Criterio | Fase | Nota |
|---|---|---|
| C-00.1 | F2 | la spec nombra el ciclo CEPIC |
| C-00.2, C-00.3 | F3 | validadores de trazabilidad y ejecución existen |
| C-01.1 | F1 | la ficha existe en su sede |
| C-01.2 | F2 | la spec publica la firma congelada |
| C-01.3 | F4 | el motor verifica la firma al cargar |
| C-02.1 | F5 | regla GH-12 en el registro |
| C-02.2 | F2 | la spec cita el item C-02 |
| C-03.1 | F5 | regla GH-13 en el registro |
| C-03.2 | P (esta fase) | el plan se cita por id — la tabla de cobertura es la prueba |
| C-04.1 | F5 | regla GH-14 en el registro |
| C-04.2 | F3 | validador perimetro_grafo |
| C-04.3 | P (esta fase) | el grafo declarado (sección 2) — el plan se emite ANTES de intervenir |
| C-05.1 | F5 | regla GH-15 en el registro |
| C-05.2 | F6 | suite pytest verde (exit 0) |
| C-06.1 | F5 | regla GH-16 en el registro |
| C-06.2 | F4 | modo --fase final en engine.py |
| C-07.1 | F5 | tipos de criterio en el registro |
| C-07.2 | F5 | barrido de ausencia sobre el registro (0 consultas al Director) |
| C-07.3 | F6 | el motor carga el registro en verde (test_existente) |
| C-08.1 | F5 | regla GH-18 en el registro |
| C-08.2 | F3 | validador calidad_estatica |
| C-09.1 | F5 | regla GH-17 en el registro |
| C-09.2 | F7 | enmienda del Crítico en dcepi.md |
| C-09.3 | F9 | veredicto del Gauntlet del Crítico subagente |
| C-10.1 | F8 | README del motor con la ficha por proyecto |
| C-11.1 | F7 | exención de parches menores en dcepi.md |
| C-12.1 | F8 | entrada v1.9.0 en el historial |

Nota de no-linealidad (P3): las fases F3 y F5 se resuelven en código distinto del lugar donde la spec fija los criterios (F2); la cobertura es por asignación, no por orden — exactamente el caso conciliado (tareas resueltas en módulos distintos, otras cambiando una regla).

## 4. Verificación por fase (Gauntlet intermedio, MAX_ITER 5)

- F1-F5: carga del motor en verde tras cada fichero tocado (python3 -c carga).
- F6: pytest completo 100% verde; cuenta de reglas 19 y validadores 9 asertada.
- F7-F8: greps de presencia de cada enmienda (C-09.2, C-11.1, C-10.1, C-12.1).
- F9: veredicto del Crítico sin items_fallados (umbral cero).
- F10: --fase final exit 0 + puertas v1.8 + GH-06 zip↔repo↔manifiesto 100% + umbral cero SHA256.
