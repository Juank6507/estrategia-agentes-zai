# VISIÓN INTEGRAL DEL PROCESO — estrategia + método DCEPI (ciclo v2.1)

- **Mandato (condición de cierre de la conciliación, veredicto del Director, trace 1a2ba2d0926085fd):** "Apruebo D1 a D5 con tus precisiones y la secuencia A; adelante, pero necesito que antes de cerrar la conciliación hagas esto: Hoy la estrategia y el método DCEPI es un proceso complejo que se ha ido derivando de necesidades puntuales, que necesita una visión integral de todo con la premisa fundamental que todo lo que se implemente responde a un plan que vino de una especificación que garantiza que todo lo conciliado se ha implementado con todas las garantías que exige el método. Al principio cada elemento conciliado trataba de ser garantizado por normas pero al generar problemas reales eso derivó en el uso de hook y Gauntlet que ofrecieran garantía más reales por código no por voluntad de agente y su LLM."
- **Estado:** documento de la fase C de la v2.1. No introduce decisiones nuevas: ordena, verifica y sella lo ya conciliado. Es la sede de la visión integral que la ficha v2.1 cita (C-00).
- **Fuente de la cerradura:** propuesta_cerradura_entrega_garantia_mecanica_v1.0.md del agente CZAI (solicitante; trazas 1a2b8382916b5401 documento, 1a2b8a424498866d asesoría, 1a2ba2d0926085fd veredicto).

---

## 1. Las cuatro generaciones de garantía (la evolución, con evidencia)

**G1 — Normas (texto).** La primera generación conciliaba un elemento y lo protegía con una norma escrita: el agente debe leerla, recordarla, interpretarla bien y aplicarla. Evidencia de sus tres modos de fallo, documentados en el registro: **(1) no llegan** — el contexto muere con cada reciclado del sandbox (ocurrencias S23/L025, S47, S48); **(2) no se tienen en cuenta** — la lección L005 (ASCII en scripts ps1) existía desde la v1.1 y la v8.0 la violó igual; **(3) no se interpretan bien** — "las sentencias deben ser portables" se interpretó como `import pathlib as P; P('ruta')`: sintácticamente legítimo, semánticamente roto en Windows. Balance: cinco entregas rechazadas en la PC del Director entre v7.1 y v8.0 (v7.1 prefijos de ruta, v7.1.2 diez items, v7.7 manifiesto ausente del zip, v7.8 dos items, v8.0 seis causas de una vez).

**G2 — Hooks (código en el momento de la acción).** Los problemas reales del entorno (reciclados del sandbox que borran herramientas y estado) produjeron la segunda generación: guardias que no se recuerdan, corren. GH-20 (guardián del despertar): sin `_encendido.json` VERDE y fresco no hay trabajo — tres momentos de exigencia (nacimiento, pérdida de contexto, solicitud del Director). GH-21 (herramientas volátiles): el encendido verifica pwsh y compañeras, nunca asume el estado de una sesión anterior, y ante ausencia remite a la ruta de re-provision (fuente oficial, versión fijada 7.4.6). Precedente real: la pwsh de la S132 desapareció con un reinicio y la S133 la reinstaló con demo `-Prueba` VERDE.

**G3 — Gauntlet (la conciliación se ejecuta).** La tercera generación convirtió la garantía de implementación en ejecución: la ficha de conciliación se congela con firma SHA256; su gramática cerrada (presencia | ausencia | test_existente | inventario) deja sin espacio la interpretación libre; el Gauntlet ejecuta la ficha criterio a criterio (GH-14), la spec cita cada criterio (GH-12), el plan cubre cada criterio con fase y grafo (GH-13, GH-19), un Crítico subagente independiente verifica con umbral cero (GH-17) y la calidad estática se mide por umbrales conciliados (GH-18). Balance: la v2.0 entregó 54/54 criterios VERDE con puerta final EXIT=0.

**G4 — Cerradura (v2.1, lo que falta: el único eslabón que quedaba en texto).** La cadena G2+G3 protegía todo el ciclo MENOS el paso donde nace lo que viaja: el empaquetado. Los cinco rechazos tuvieron un origen común — el artefacto fabricado en Linux se estrenaba en la PC del Director. La cerradura (aprobada D1-D5 + secuencia A) monta el Gauntlet en ese punto: banco de ensayo `--fase embarque` con GH-22..GH-26, paso 0 del empaquetador ("sin VERDE no hay zip"), sentencias como datos congelados (quinto tipo `sentencia_python`) y panel impreso desde el registro (panel_estado.py dentro del encendido). Con la G4, ninguna generación queda pendiente: la garantía es código en todos los eslabones.

## 2. El mapa integral de la cadena (eslabón por eslabón)

| # | Eslabón | Guardián mecánico | Generación | Estado |
|---|---|---|---|---|
| 1 | Despertar del agente | GH-20 (encendido) + GH-21 (volátiles) + panel_estado (v2.1) | G2/G4 | Cerrado |
| 2 | Conciliación (decisión del Director) | ficha congelada con firma SHA256; carga fail-closed E1/E2 | G3 | Cerrado |
| 3 | Especificación | GH-12: la spec cita cada criterio por su id | G3 | Cerrado |
| 4 | Planificación | GH-13: cobertura criterio→fase; GH-19: perímetro del grafo, nada fuera | G3 | Cerrado |
| 5 | Implementación | Gauntlet GH-14 (ficha ejecutada) + GH-17 (Crítico independiente, umbral cero) + GH-18 (umbrales) | G3 | Cerrado |
| 6 | Empaquetado | **v2.1: paso 0 "sin VERDE no hay zip" + GH-22..GH-25 (banco) + manifiesto de sentencias congelado** | G4 | **Se cierra en v2.1** (era el único abierto) |
| 7 | Entrega en la PC del Director | plantilla de 12 pasos (v1.2, congelada; contrato R6: solo marcadores) | G1 congelada a propósito | Cerrado (no cambia) |
| 8 | Actualización (última palabra) | sentencia de actualización del Director; único lugar con push (NH5) | Soberanía | Cerrado |
| 9 | Verificación post-push | re-clonado (I.3.e) + triple contraste zip↔repo↔manifiesto (GH-06) | G3 | Cerrado |
| 10 | Aprendizaje | agent-learn + **v2.1: toda lección con destino (GH-26); pendientes impresas en cada panel** | G4 | Se cierra en v2.1 |

## 3. Las premisas fundamentales del Director y su dueño mecánico

| Premisa del Director | Quién la garantiza, mecánicamente |
|---|---|
| "Nada se implemente sin decisión del Director" | NH8 + ficha congelada: el Gauntlet compara la implementación contra la ficha (jamás contra la memoria del agente); sin criterio conciliado no hay obra |
| "Todo lo que se implemente responde a un plan" | GH-13 (todo criterio tiene fase) + GH-19 (todo fichero modificado dentro del grafo declarado) |
| "El plan vino de una especificación" | GH-12 (la spec cita cada id) + GH-17 (Crítico independiente verifica con umbral cero) |
| "Que todo lo conciliado se ha implementado" | GH-14 (ejecución de la ficha criterio a criterio) + en v2.1 la autoverificación: la fase embarque corre sobre el PROPIO zip de la entrega |
| "Garantía por código, no por voluntad del agente y su LLM" | G2+G3+G4: fallar-cerrado en todo el recorrido (carga E1/E2, encendido GH-20, embarque paso 0, sentencia única del Director) |
| "Un dato, un dueño" (L015) | Registro de dueños de la sección 4 |

## 4. Un dato, un dueño (registro de dueños)

| Dato | Único dueño (sede) |
|---|---|
| Qué se concilia y sus criterios | ficha de conciliación congelada (`guardrails/registros/registro_conciliacion_estrategia_v2.1.yaml`) |
| Qué reglas existen y cómo bloquean | `guardrails/rules.yaml` (propiedad del Director; hash verificado al cargar) |
| Contratos de la implementación | spec del ciclo (`meta/spec_estrategia_v2.1.md`) |
| Fases y grafo de intervención | plan del ciclo (`meta/plan_estrategia_v2.1.md`) |
| Visión integral del proceso | este documento (`meta/vision_integral_proceso_v2.1.md`) |
| Historia del trabajo | worklog (`worklog_EP.md` + espejo; NH20 append-only) |
| Lecciones aprendidas y su destino | `agent-learn/lecciones_aprendidas.md` (campo destino por lección, GH-26) |
| Inventario de la entrega | MANIFIESTO_ENTREGA.txt (SHA256 al 100%) |
| La actualización real | la sentencia del Director en su entorno (update_estrategia.ps1) |

## 5. La complejidad acumulada: derivadas puntuales y su estado (inventario honesto)

El proceso se construyó por necesidad real, punto a punto. Este es el inventario de las derivadas y de dónde quedan tras la visión integral:

1. **Duplicidad de sedes históricas (texto repetido entre documentos)** — corregida por el patrón S119 (un postulado, una sede + remisiones) en la pasada SOL-04..14 de la v2.0. Estado: integrado.
2. **Dos repos (estrategia y contexto_zai) con copias del motor** — el riesgo de deriva de versión se cierra con la distribución homogénea: guardrails/ viaja como octavo elemento del operativo (C-03 de la v2.0) y con la v2.1 el motor se actualiza primero en su dueño (secuencia A). Estado: integrado.
3. **Gramática de la ficha en expansión** — de 4 tipos a 5 (sentencia_python, D3) por la puerta única de la conciliación; el esquema se valida al cargar (fail-closed). Estado: se cierra en v2.1.
4. **Umbral de calidad estática desbordado por obra legítima** — validators.py 456 líneas hoy; la v2.1 lo llevará a ~650-700; re-umbral GH-18 conciliado (520 → 720). Estado: se cierra en v2.1.
5. **Panel reconstruido de memoria por cada agente** — se cierra con panel_estado.py dentro del encendido (D5 + precisión). Estado: se cierra en v2.1.
6. **Lecciones sin destino obligatorio** — se cierra con GH-26. Estado: se cierra en v2.1.
7. **Deferidos históricos (H0-H9)** — con asiento; no son parte del ciclo v2.1. Estado: deferido.
8. **Heredados operativos** — stash S123 (pre-v1.9.0, contenido obsoleto sustituido); post-clonado de otros agentes (posible desde que la v2.0 está en GitHub); audit.log configurable; operativo 0dc344e (elevado a 8 elementos por C-03). Estado: heredado sin cambios, a orden del Director.
9. **El límite honesto de la cerradura** (heredado de la propuesta CZAI, sección 8): la cerradura elimina por diseño la familia "implementación y compatibilidad de lo que viaja"; NO elimina los reciclados del sandbox (remedio ya mecanizado: GH-20, GH-21, restauración desde zip) ni produce las evidencias que solo la PC del Director puede dar (túnel T2). Estado: reconocido y asentado.

## 6. La cerradura dentro de la visión integral: por qué es cierre y no parche

La cadena de garantía tenía un único eslabón dependiente de la voluntad del agente: el empaquetado (fila 6 del mapa). Todo lo demás ya corre por código. La v2.1 no añade un proceso paralelo ni una excepción: **monta el Gauntlet existente en el único punto donde faltaba** y cierra la única puerta por la que entraban los cinco rechazos documentados. Y para que la complejidad deje de crecer por parches, la regla de puerta única queda asentada: **toda garantía nueva entra por la conciliación (ficha con gramática cerrada), se especifica (E), se planifica (P) y se implementa dentro del grafo (I); una regla que no corre no existe; una garantía que no está en la cadena no existe.** La propia v2.1 demuestra el proceso íntegro: nace de una conciliación (esta ficha), se especifica, se planifica, se implementa y se autoverifica (la fase embarque corre en VERDE sobre el propio zip de la entrega).

## 7. Qué NO cambia (la soberanía del Director, intacta)

- La plantilla del script de entrega (12 pasos, v1.2): congelada; contrato R6 (solo marcadores); criterio de ausencia en la ficha que lo prueba.
- La sentencia de actualización del Director: única que toca GitHub (NH5); última palabra (C-06 de la v2.0, vigente).
- Las reglas vigentes GH-01..GH-21: solo se añaden (GH-22..GH-26), nada se modifica ni retira.
- Las fichas congeladas históricas (v1.9.0, v2.0) y su firmas: permanecen como registro.
- El veredicto APROBADO del Director en su PC: sigue siendo el acto soberano; con la cerradura deja de ser un estreno y pasa a ser re-ejecución de lo ya ensayado.

## 8. Cierre de la condición

El Director pidió esta visión integral ANTES de cerrar la conciliación v2.1. Este documento la asienta: la evolución completa (normas → hooks → Gauntlet → cerradura), el mapa de la cadena eslabón por eslabón con su guardián mecánico, las premisas con su dueño, el inventario honesto de la complejidad acumulada y la regla de puerta única para el futuro. Con él asentado y citado por la ficha v2.1 (C-00), la condición queda cumplida y la conciliación se cierra: la ficha se congela con firma SHA256 y el ciclo pasa a E → P → I → Gauntlet → autoverificación → empaquetado → sentencia del Director.

---
*Documento de la fase C — visión integral v2.1. Autoría EP (rector de la estrategia). La firma SHA256 de la ficha v2.1 congelada queda asentada en el worklog (S141) y será citada por la especificación v2.1 (GH-12).*
