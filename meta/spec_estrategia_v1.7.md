# ESPECIFICACIÓN ESTRATEGIA v1.7 — elemento E del ciclo v1.7

<!-- Sede: estrategia/meta/spec_estrategia_v1.7.md. Emitida en la S100 (2026-11-25) tras el
     cierre de la C (ratificaciones P4-P7 del Director en el chat, trazas S98-S100).
     Estado: PENDIENTE de validación del Director (enmendada en la S101: cuarta entrada del
     prompt de lanzamiento — los elementos anteriores — a petición del Director). Este fichero
     es la memoria integral de la E; la respuesta al Director la resume en lenguaje natural
     (R29 punto 7). -->

## 0. Alcance del ciclo (los 3 bloques conciliados)

- **B1 — Provisionamiento fullstack en el arranque** (informe CZAI sesión 16 del 2026-11-24 +
  enmienda de sede del Director): la skill de aprovisionamiento fullstack se explica BIEN CLARO
  en la PRIMERA PARTE del worklog — el POR QUÉ es necesaria, EN QUÉ PASO se realiza y CÓMO se
  implementa — al mismo nivel en que se pide clonar la estrategia y el repositorio del proyecto,
  para que TODOS los agentes partan del mismo entorno de trabajo.
- **B2 — El método DCEPI convertido en SKILL** (capa nueva de automatismo): el Director interviene
  SOLO en la conciliación (lenguaje natural); agente y Director debaten lo mejor para el proyecto,
  la resolución de cada funcionalidad y la dirección estratégica; el agente lanza SUBAGENTES que
  resuelven E, P e I DE FORMA SECUENCIAL con un prompt de lanzamiento de 4 entradas + 1 derivado;
  ciclo Gauntlet por elemento (Actuador = subagente, Crítico = el propio agente); CONTRASTE FINAL
  contra lo conciliado entregado como checklist con garantía de 100% conciliado; si el contraste
  falla, POR DEFECTO fallan los pasos intermedios y se re-ejecuta el elemento fallido; SOLO si la
  conclusión es que la conciliación estuvo mal desde el inicio (mal conciliada o no del todo
  entendida de la mejor forma), SE REPITE LA CONCILIACIÓN (Director, S100-P5). La conciliación es
  el punto de partida y el punto final de la implementación. Desaparece la intervención del
  Director en cualquier elemento distinto de la C (S100-P4). Alcance: cualquier proyecto DCEPI,
  sobre todo en codificación (S99).
- **B3 — Portabilidad dual** (exigencia del Director, S99-P3/S100): el agente o subagente que
  implemente debe garantizar 100% de funcionalidad en AMBOS entornos (Windows del Director +
  sandbox Linux), con reglas permanentes que NO se pierden entre versiones (modo de fallo
  verificado en disco en la S98: contrato de test v1.5 = 0 coincidencias en v1.6.1).
- **Transición conciliada:** el modo skill rige los ciclos de todos los proyectos DESPUÉS de
  publicarse la v1.7; el propio ciclo v1.7 se ejecuta bajo el modo vigente (D→C→E→P→I con
  validación del Director en la E). Número de versión: 1.7 (S100-P7).

## 1. Cambios por archivo (alcance)

| Archivo | Acción | Contenido |
|---|---|---|
| agent-context/dcepi.md | Modificar | §1.1 reescrita como "Modo skill DCEPI (v1.7)" (8 puntos, §2 de esta spec); elemento E: la frase "el Director valida la E" se reescribe por la del contraste final con nota de vigencia; I.3.b referencia la checklist de portabilidad; los 5 elementos y su Gauntlet se mantienen |
| agent-context/contrato.md | Modificar | +NH28 (modo skill) y +NH29 (portabilidad dual, §4) al final de la tabla (NH1-NH27 verificados: numeración continua); capa 1 ampliada con NH28/NH29 |
| premisa_respuesta.md | Modificar (mínimo) | SOLO la tabla §5: NH28/NH29 añadidos a las filas C e I (espejo del listado capa 1 de contrato.md); §2.3 y §3 sin cambios |
| prompt_arranque.md | Modificar | paso nuevo de provisionamiento (tras clonar/actualizar repos, antes de leer los archivos de contexto), redacción de §3 |
| agent-context/entorno.md | Modificar | §5: ficha de la skill fullstack-dev (qué hace, cuándo se invoca, dependencia editor↔servidor 200) |
| plantillas/worklog_template.md | Modificar | primera parte: paso de provisionamiento con POR QUÉ / EN QUÉ PASO / CÓMO (§3) |
| plantillas/plantilla_prompt_subagente_dcepi.md | NUEVO | plantilla del prompt de lanzamiento del subagente: huecos (a) subelementos, (b) ideas conciliadas, (c) forma de resolver según la estrategia (incluye portabilidad), (d) elementos anteriores — la construcción acumulada tras la conciliación (enmienda S101), (e) baremo abarcador derivado de a+b+c+d |
| plantillas/plantilla_script_entrega_proyecto.ps1 | Modificar | paso 8 AMPLIADO con la checklist de portabilidad ENUMERADA (§4); sin reducir nada: interfaz param(), funciones, manifiesto, checklist y sentencia intactos (L017) |
| agent-learn/lecciones_aprendidas.md | Modificar | +L018 y +L019 (§5) — requieren autorización del Director |
| agent-learn/anti_patrones.md | Modificar | +AP18 (§5) — requiere autorización del Director |
| meta/historial_versiones.md | Modificar | entrada v1.7 (al frente) |
| meta/tareas_inmediatas.md | Modificar | pendientes actualizados; "worklogs adaptados v1.4" absorbido por la regeneración v1.7 |
| estrategia/worklog_EP.md + worklog_EP.backup.md | Modificar | cabecera (primera parte) con el provisionamiento + sesiones del ciclo; entradas históricas intactas |
| /home/z/my-project/worklog.md (raíz, cabecera del EP) | Modificar | primera parte con el provisionamiento (la sincronía de entradas S62+ NO entra: vestigio S59, decisión aparte) |
| update_estrategia.ps1 | Modificar (si procede) | REQUIRED_FILES / OPERATIVO_KEEP si la plantilla nueva entra en el paquete operativo; decisión en la P |
| MANIFIESTO_ENTREGA.txt | Regenerar | VERSION: 1.7, verificación interna 100% |
| download/estrategia_v1.7.zip + download/sentencias_actualizacion_v1.7.txt | NUEVO | entrega I.3.a (reemplazo total) + sentencia de lanzamiento |
| download/worklogs_adaptados_v1.7.zip | NUEVO | cabeceras nuevas para czai/mb/apa; secciones de entradas byte-idénticas (verificación por diff) |

## 2. La skill DCEPI — redacción íntegra para dcepi.md §1.1

**Modo skill DCEPI (v1.7) — el método automatizado.** El DCEPI se ejecuta como una SKILL de
automatismo para crear, corregir y modificar funcionalidades en cualquier proyecto, sobre todo
en codificación. Los elementos siguen siendo SOLO cinco (D, C, E, P, I); lo que cambia es CÓMO
se ejecutan:

1. **El Director interviene SOLO en la conciliación (C).** En lenguaje natural explica lo que
   quiere; agente y Director debaten lo mejor para el proyecto, la resolución de cada
   funcionalidad y la dirección estratégica. La conciliación es el PUNTO DE PARTIDA y el PUNTO
   FINAL de la implementación.
2. **Los elementos restantes (E, P, I) los resuelve el agente lanzando SUBAGENTES de forma
   SECUENCIAL**: primero el subagente de E, luego el de P, luego el de I; cada uno responde a su
   elemento y ninguno salta el orden.
3. **Prompt de lanzamiento de cada subagente** (plantilla: plantillas/plantilla_prompt_subagente_dcepi.md),
   con CUATRO entradas y un derivado: (a) los subelementos que componen el elemento que va a
   solucionar; (b) las ideas conciliadas — el factor más importante, pero no el único; (c) la
   forma en que tiene que resolver la tarea, identificada en los archivos de la estrategia
   (reglas NH, guardrails, plantillas, factor 6 de protección); (d) los ELEMENTOS ANTERIORES:
   todo lo ya construido después de la conciliación (la E aprobada, el plan de la P, los
   artefactos parciales de la I y los hallazgos de iteraciones Gauntlet previas), para que el
   subagente absorba la construcción acumulada y no solo su propio encargo (enmienda del
   Director, S101); (e) un BAREMO abarcador de resolución construido a partir de
   (a)+(b)+(c)+(d).
4. **Ciclo Gauntlet por elemento:** el Actuador es el subagente; el Crítico es el propio agente;
   máximo 5 iteraciones por elemento (MAX_ITER); agotadas, informe de TODAS las iteraciones una
   a una y escalado al Director.
5. **Contraste final (validación circular):** al terminar la I, el agente CONTRASTA la solución —
   código o solución a cada elemento conciliado — contra lo conciliado y la entrega al Director
   como CHECKLIST con garantía de 100% conciliado, en lenguaje natural (R29 punto 7).
6. **Si el contraste falla:** se revisa QUÉ ELEMENTO del método falló. Por defecto el fallo es de
   los PASOS INTERMEDIOS (E, P o I) y el elemento fallido SE RE-EJECUTA con su presupuesto del
   punto 4. SOLO si la conclusión es que la conciliación estuvo mal desde el inicio (mal
   conciliada o no del todo entendida de la mejor forma), SE REPITE LA CONCILIACIÓN con el
   Director (el bucle C→E→P→I→C).
7. **Los subagentes quedan sometidos al contrato entero (NH1-NH29):** el ítem (c) del prompt les
   transmite las reglas; la portabilidad dual (NH29) y los datos reales (NH25) viajan siempre.
8. **Vigencia:** rige para TODOS los proyectos DCEPI (estrategia, CZAI, APA, MB) desde la
   publicación de la v1.7. La regla anterior "el Director valida la E" queda SUSTITUIDA por el
   contraste final del punto 5 a partir de esa publicación.

## 3. Provisionamiento — redacción íntegra (cabeceras del worklog y prompt_arranque)

- **POR QUÉ es necesaria:** el sandbox se recicla entre sesiones y pierde el proyecto Next.js
  base; sin proyecto base el dev server (puerto 3000) no corre o responde 500, y el editor de
  código integrado del Director no se activa. Sin este paso cada agente redescubre el problema
  por la vía del error (incidente CZAI sesión 16, 2026-11-24: ~1 hora perdida y el Director sin
  editor toda la sesión).
- **EN QUÉ PASO se realiza:** después de clonar/actualizar la estrategia y el repositorio del
  proyecto, y ANTES de leer los archivos de contexto — el mismo lugar en prompt_arranque y en la
  primera parte del worklog.
- **CÓMO se implementa:** (1) comprobar que el proyecto base existe y tiene las dependencias
  completas (package.json con shadcn/ui, tailwind, prisma); (2) si falta o es un proyecto mínimo:
  invocar la skill fullstack-dev del sistema (Skill(command="fullstack-dev")); si el
  inicializador anuncia que encuentra un package.json existente y se salta la inicialización,
  eliminar primero package.json, tsconfig.json, next.config.js, node_modules y .next, y volver a
  ejecutar; (3) verificar que GET http://127.0.0.1:3000/ responde 200 — si responde 500 hay
  dependencias faltantes: depurar antes de continuar; (4) solo con el servidor en 200 el editor
  del Director queda activo; (5) si algo falla de forma bloqueante, documentar y escalar (la
  reparación del provisionamiento no se improvisa: NH14 y escalado de procesos externos de I.2).
  Todos los agentes parten del mismo entorno de trabajo: misma skill, misma verificación.

## 4. Portabilidad dual — NH28/NH29 y checklist enumerada

**NH28 — Modo skill DCEPI (v1.7):** ejecutar el método fuera del modo skill: el Director
interviniendo en elementos distintos de la conciliación; elementos E/P/I sin subagente secuencial
con las cuatro entradas (a)-(d) y el baremo derivado (e); contraste final omitido; o entrega sin
la checklist de garantía 100%.

**NH29 — Portabilidad dual (v1.7):** implementar sin funcionalidad 100% en ambos entornos
(Windows del Director + sandbox Linux), o dejar un requisito de portabilidad solo en documentos
históricos sin sede operativa. Reglas mínimas exigibles:
1. La funcionalidad al 100% en ambos entornos es parte del baremo de toda implementación
   (exigencia del Director).
2. Rutas: prohibidas las rutas absolutas del entorno; rutas relativas a la raíz del proyecto;
   separadores portables.
3. Codificación: UTF-8 sin BOM en textos y código; los scripts que escriben ficheros declaran la
   codificación.
4. Fines de línea: definidos y normalizados; los diffs comparan normalizando CRLF↔LF (práctica
   vigente).
5. Comandos de test y baremo: deben existir y ejecutarse en AMBOS entornos; prohibido un baremo
   que solo corra en uno; si un comando no existe en un entorno, se declara su equivalente
   documentado.
6. Imports y dependencias: sin rutas absolutas; dependencias declaradas en el proyecto; sin
   depender de herramientas presentes solo en un entorno.
7. La checklist de portabilidad viaja ENUMERADA en el paso 8 de la plantilla del script de
   entrega y en el ítem (c) del prompt de lanzamiento del subagente.
8. Anti-pérdida: cada Gauntlet de terminación verifica que NH29 y su checklist siguen presentes
   en los ficheros operativos (barrido incluido en el Gauntlet).

**Checklist de portabilidad enumerada (paso 8 de la plantilla del script de entrega):**
- [P] Imports sin rutas absolutas ni dependencias exclusivas de un solo entorno.
- [P] Rutas relativas a la raíz del proyecto; separadores portables.
- [P] Textos y código en UTF-8 sin BOM; escrituras de ficheros con codificación declarada.
- [P] Fines de línea definidos; diffs normalizando CRLF↔LF.
- [P] Sentencias de prueba y tests del baremo ejecutables en AMBOS entornos; equivalente
  documentado si alguno difiere.
- [P] Ningún comando del baremo que solo exista en uno de los dos entornos.

## 5. Aprendizajes propuestos (regla I.3.d: se proponen tras cerrar la conciliación de la E y
   antes de trazar el plan; se implementan dentro de la I; requieren autorización del Director)

- **L018 — Provisionamiento fullstack obligatorio en el arranque (v1.7, B1):** el sandbox se
  recicla y pierde el proyecto Next.js base; sin él el dev server no corre (o da 500) y el editor
  integrado no se activa. El provisionamiento se ejecuta tras clonar repos y antes de leer
  contexto: invocar la skill fullstack-dev, verificar 200 en el puerto 3000 y solo entonces
  continuar. Está escrito en la primera parte del worklog y en prompt_arranque — no se
  redescubre por la vía del error (incidente CZAI sesión 16: ~1 hora perdida).
- **L019 — Todo requisito conciliado aterriza como regla exigible (v1.7, B3):** un acuerdo que
  solo vive en documentos históricos de meta/ (specs, planes) SE PIERDE entre versiones —
  evidencia: el contrato de tests conciliado en la v1.5 tenía 0 coincidencias en la v1.6.1. Al
  cerrar cada E se verifica dónde queda cada requisito como regla exigible (contrato NH,
  plantilla o método); sin sede operativa, no está implementado.
- **AP18 — Registrar requisitos conciliados solo en documentos históricos (specs/planes de meta/)
  sin sede operativa:** modo de fallo verificado de pérdida entre versiones; la sede de los
  requisitos es el contrato, las plantillas o el método — los históricos recuerdan, no sostienen.

## 6. Los 13 factores de la E

| Tipo | Factores |
|---|---|
| **Imprescindibles (5)** | 1. Qué falla: (i) arranque sin provisionamiento documentado; (ii) método lineal sin automatismo de E/P/I ni contraste final estructurado; (iii) requisitos de portabilidad conciliados que se pierden entre versiones. — 2. Por qué falla: (i) el paso nunca estuvo escrito en el protocolo de arranque ni en la primera parte del worklog; (ii) el modo vigente solo cubre la I y depende de validaciones intermedias del Director; (iii) los acuerdos quedan en specs históricas sin sede operativa. — 3. Dónde: arranque (worklog/prompt_arranque/entorno), método (dcepi/contrato/plantillas), entregas y tests (plantilla de entrega, I.3.b). — 4. Cómo reproducirlo: reciclar sandbox sin proyecto base (servidor caído, editor inactivo); abrir dcepi.md (no hay modo skill); buscar "contrato de test" (0 coincidencias). — 5. Qué debe pasar después: arranque homogéneo con provisionamiento claro; DCEPI ejecutado como skill con Director solo en C y contraste final con garantía 100%; portabilidad al 100% en ambos entornos, permanente. |
| **Necesarios (5)** | 6. Qué no se toca: premisa §2.3 y §3; contexto_zai; entradas históricas de worklogs; PDFs de meta/; DTI específico de cada proyecto; las plantillas no se reducen (solo se amplían); regla de evidencia R29 punto 8 vigente. — 7. Precondiciones: C cerrada (S100); clon limpio v1.6.1; snapshot I.1 antes de intervenir. — 8. Invariantes: los cinco elementos no cambian de nombre ni número; la C sigue siendo punto por punto; numeración NH continua sin huecos; espejos capa 1 coherentes; la conciliación sigue siendo punto de partida y final. — 9. Impacto colateral: CZAI/APA/MB reciben cabeceras nuevas (worklogs adaptados v1.7) y adoptan el modo skill en su próximo ciclo; el Gauntlet de terminación pasa a ser el contraste final; tareas_inmediatas absorbe el pendiente de worklogs adaptados. — 10. Severidad: media-alta (metodológica, transversal a todos los proyectos). |
| **Prescindibles (3)** | 11. Evidencia: mediciones S98 (0 menciones fullstack; contrato de test = 0; portabilidad solo en 2 specs históricas) + mensajes del Director S98-S100. — 12. Antecedentes: informe CZAI S16 (2026-11-24); requisitos v1.5 perdidos (S61); Gauntlet/Crítico de la v1.6; auditorías S93-S97. — 13. Alternativas descartadas: (i) validación circular como capa añadida SIN convertir el método en skill (el Director eligió la conversión); (ii) validación por agente independiente de contexto fresco (el Crítico es el propio agente); (iii) devolver por defecto los fallos del contraste a la C (por defecto caen en los pasos intermedios); (iv) sede única de la portabilidad en la plantilla de entrega (doble sede: contrato + plantilla, para que no se pierda). |

## 7. Criterios de aceptación (verificables, umbral cero)

1. **B1 sedes:** el provisionamiento con POR QUÉ / EN QUÉ PASO / CÓMO aparece en las 4 sedes:
   primera parte de plantillas/worklog_template.md, primera parte del worklog EP (raíz),
   prompt_arranque.md (paso numerado tras los clones) y agent-context/entorno.md §5.
   Verificación: lectura directa de las 4 sedes.
2. **B1 lección:** L018 presente en agent-learn/lecciones_aprendidas.md (tras autorización).
3. **B2 método:** dcepi.md §1.1 contiene los 8 puntos del modo skill (subagentes secuenciales,
   entradas a-e (cuatro entradas + baremo derivado), Gauntlet por elemento con MAX_ITER=5,
   contraste final, desdoblamiento del fallo, vigencia). Verificación: lectura directa punto a punto.
4. **B2 plantillas:** existe plantillas/plantilla_prompt_subagente_dcepi.md con huecos (a)-(e) y
   sección de portabilidad; la plantilla del script de entrega NO se reduce (interfaz param(),
   funciones, manifiesto, checklist embebida y sentencia intactos; paso 8 ampliado).
   Verificación: lista de funciones/pasos contra la versión v1.6.1.
5. **B2 contrato:** NH28 y NH29 presentes; numeración NH1-NH29 continua sin huecos; en dcepi.md
   la frase "el Director valida la E" queda reescrita con nota de vigencia.
6. **B3 espejos:** capa 1 de contrato.md y tabla §5 de premisa_respuesta.md incluyen NH28/NH29 en
   las filas correspondientes (sincronía de espejos).
7. **B3 no-huérfana:** "portabilidad" con al menos 1 coincidencia en ficheros OPERATIVOS
   (contrato, plantilla de entrega, plantilla de prompt) — ya no solo en meta/ histórico.
8. **Barridos:** umbral cero de notaciones retiradas en lo tocado; cero referencias huérfanas
   (todas las remisiones nuevas resuelven); sin huecos de numeración en listados.
9. **Entrega:** MANIFIESTO íntegro contra disco (100%); diff zip↔disco CERO; sentencia v1.7
   correcta; worklogs adaptados v1.7 con secciones de entradas byte-idénticas (verificación por
   diff/SHA).
10. **Gauntlet de terminación con datos reales:** los criterios 1-8 re-verificados sobre el
    árbol final antes de empaquetar (empaquetado bloqueado hasta veredicto verde).

## 8. Fuera de alcance

- premisa_respuesta.md §2.3 (estructura de respuesta) y §3 (recuperación espontánea): sin
  cambios; solo la tabla §5 recibe NH28/NH29.
- contexto_zai y su proceso, credenciales/JWT: competencia del proyecto CZAI.
- Entradas históricas de los worklogs (solo cabeceras y plantillas se tocan).
- PDFs de meta/ (referencia externa).
- DTI específico de CZAI/APA/MB: los ajustes propios de cada proyecto van por su propio DCEPI.
- La sincronía de entradas del worklog raíz del EP (S62+): vestigio S59, decisión aparte del
  Director.
