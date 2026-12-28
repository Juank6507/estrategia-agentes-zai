# ESPECIFICACION -- estrategia v2.1

<!-- Ubicacion: estrategia/meta/spec_estrategia_v2.1.md (v2.1). Sede canonica de la E del ciclo
     v2.1 del meta-proyecto. Conciliacion cerrada: S138 estudio de la propuesta CZAI (verificacion
     mecanica contra GitHub), S139 asesoria D1-D5 con garantia de implementacion como criterio
     primero, S140 rectificacion de comunicacion + vision integral, S141 VEREDICTO del Director
     (Apruebo D1 a D5 con tus precisiones y la secuencia A; adelante + condicion: vision integral
     antes de cerrar la conciliacion), S142 pregunta del Director sobre la vision integral y orden
     de completar la implementacion con E-P-I. La ficha congelada es la materia prima de esta E
     (GH-12 verifica la citacion). -->

## 0. Identificacion del ciclo

- **Elemento DCEPI:** E (especificacion) del ciclo **v2.1** del meta-proyecto estrategia (secuencia A aprobada: ciclo dedicado del EP; CZAI hereda al distribuir guardrails/ en su siguiente ciclo, nada implementa ahora — un dato, un dueño).
- **Origen:** propuesta "CERRADURA DE ENTREGA — garantia mecanica" v1.0 del agente CZAI (`upload/propuesta_cerradura_entrega_garantia_mecanica_v1.0.md`, pedido de origen del Director trace 1a2b82627e0269f9); veredicto del Director S141 (D1-D5 + precisiones del EP + secuencia A).
- **Ficha de conciliacion congelada:** `guardrails/registros/registro_conciliacion_estrategia_v2.1.yaml` — **firma SHA256 congelada: `88dc0fc0830ac5fb13a915eabc0bb2cef74e4b247fda34e2e8c6c6536f5df3fd`** (el motor la verifica al cargar, `--hash-ficha`; ficha alterada → no arranca, fail-closed E1/E2). La ficha v2.0 (firma `a080ed006a998060d953a76a8aeef7cf568afd7ecc4449403f30e7f5710c9e9c`) queda HISTORICA; su cadena C-00..C-08 permanece VIGENTE como canon implementado (Gauntlet 54/54, commit 22378c9).
- **Vision integral (condicion de cierre cumplida):** `meta/vision_integral_proceso_v2.1.md` — cuatro generaciones de garantia (normas → hooks → Gauntlet → cerradura), mapa de la cadena en 10 eslabones con el unico eslabon abierto que esta entrega cierra (el empaquetado), premisas con su dueño mecanico, un dato, un dueño. La ficha la cita en C-00.
- **Precisiones aprobadas del EP (S141):** (1) GH-26 con validador; (2) panel_estado.py integrado DENTRO del guardian del despertar (sin VERDE no hay panel); (3) re-umbral GH-18 conciliado en C-07 (520 → 720); (4) orden interno gramatica-primero (la gramatica 4→5 tipos ANTES del banco que la ejecuta).

## 1. Que falla y por que (factores 1-5)

1. **Que falla:** el unico eslabon del ciclo que garantizaba por TEXTO: el empaquetado (I.3.a). Cinco entregas rechazadas en la PC del Director entre v7.1 y v8.0 comparten un origen: el artefacto fabricado en Linux se ESTRENABA en Windows (v7.1 prefijos de ruta; v7.1.2 diez items; v7.7 manifiesto ausente del zip; v7.8 dos items; v8.0 seis causas de una vez).
2. **Por que falla:** las reglas-texto fallan en tres modos documentados — no llegan (contexto muerto por reciclado), no se tienen en cuenta (L005 sabida desde v1.1 y violada igual en v8.0), no se interpretan bien ("portable" interpretado como `import pathlib as P`); mientras la garantia es un parrafo, el fallo es estructural.
3. **Donde falla:** el paso de empaquetado no ejecutaba bateria alguna sobre lo que viaja; las sentencias se escribian como texto libre en I; las lecciones no tenian destino obligatorio; el panel de apertura se reconstruia de memoria; GH-06b vivia como circunstancia de ciclo y no como regla permanente.
4. **Como reproducirlo:** v8.0 — `import pathlib as P` en 6 sentencias, literal `b'C:\Users\'`, P1-P5 sin `cd /d`, tests con layout del sandbox, `chmod 0600` imposible en Windows, tests que exigen servicios encendidos.
5. **Que debe pasar despues:** nada se embarca si no corrio antes aqui, exactamente como correra alla; **sin verde no hay zip**; las sentencias son datos congelados declarados en la conciliacion; toda leccion lleva destino; el panel se IMPRIME desde el registro.

## 2. Solucion (que se construye) — las cuatro capas de la cerradura

**Capa 1 — Banco de ensayo (D1, D2; reglas nuevas del registro, version 2.1, catalogo GH-01..GH-21 + GH-06b + GH-22..GH-26):** fase nueva `--fase embarque` del motor; nada se embarca sin compilar y correr aqui.

| Regla | Validador | Garantia mecanica (punto conciliado) |
|---|---|---|
| GH-22 | sentencias_ejecutables | cada sentencia declarada se COMPILA (`compile()`) y se EJECUTA en el banco (cwd=raiz+cd, codigo de retorno y stdout esperados) ANTES de crear el zip; fallo = embarque bloqueado. Cierra: v8.0 TypeError P('ruta'), literal `b'C:\Users\'` |
| GH-23 | portabilidad_sentencias | cada comando trae su propio mundo: campo `cd` propio y toda ruta citada en el codigo existe bajo raiz+cd. Cierra: v7.1 prefijos, v8.0 P1-P5 sin cd |
| GH-24 | portabilidad_tests | analisis AST de los tests con catalogo CERRADO de disparadores (chmod restrictivo 0600/0400, st_mode, arbol vivo del sandbox `/home/` y `C:\Users\`, servicios: socket/urlopen/localhost/127.0.0.1); la presencia del disparador exige maquinaria de mundo portable en el mismo fichero (tmp_path, monkeypatch, skipif, pytest.mark.skip, platform.system, os.name, sys.platform); sin ella → violacion. Cierra: v8.0 chmod 0600, layout del arbol, servicios ON |
| GH-25 | diagnostico_salida | el fallo habla por stdout: la sentencia exitosa emite `OK ...` en stdout y al fallar su diagnostico es visible en stdout (nunca solo stderr; evita el informe ciego de PowerShell 5.1); el stdout_esperado de toda sentencia exitosa contiene OK |
| GH-26 | leccion_promovida | toda leccion derivada de un defecto real lleva campo `destino` ∈ {regla, criterio, chequeo, pendiente} en el registro de lecciones; sin destino o fuera de catalogo → violacion; las `pendiente` las imprime el panel en cada apertura hasta decision del Director. Cierra: L005 sabida y no aplicada |
| GH-06b | portabilidad_rutas | PROMOVIDA a permanente: toda ruta de fichero citada en los ps1 de la entrega existe en el inventario del paquete (manifiesto/arbol). Cierra: v7.1 manifiesto con rutas inexistentes |

**Capa 2 — La cerradura en I.3.a (D2, el corazon):** el empaquetador (`guardrails/empaquetador.py`, NUEVO) gana un **paso 0 obligatorio**: invoca al motor con `--fase embarque --ficha <ficha congelada> --hash-ficha <firma>` y solo con VERDE crea el zip — **sin verde no hay zip** (fail-closed en la fuente; la garantia vive cableada en el unico camino que produce entregas, no en la memoria del agente). Despues: regenera el manifiesto SHA256 (umbral cero), construye el zip SIN `.git` (L022), verifica inventario zip==manifiesto==arbol y entrega por download/ (GH-02). **La plantilla del script de entrega (12 pasos, v1.2) NO cambia** (congelada v1.5.3; contrato R6: solo marcadores <<...>>; el criterio C-03.4 de ausencia lo PRUEBA); en la PC del Director la bateria pasa a ser re-ejecucion de lo ya ensayado y su veredicto APROBADO sigue siendo el acto soberano.

**Capa 3 — Sentencias como datos (D3, cura de raiz; orden interno GRAMATICA-PRIMERO):** la gramatica cerrada de la ficha se amplia 4→5 tipos con `sentencia_python`, campos fijos {id, descripcion, cd, codigo (o ruta de fichero), stdout esperado, codigo de retorno esperado}; el **manifiesto de sentencias** viaja CONGELADO con SHA256 dentro de la ficha (igual que los criterios hoy); el motor valida el esquema AL CARGAR (fail-closed E1/E2: tipo fuera del catalogo cerrado presencia | ausencia | test_existente | inventario | sentencia_python, o campo sentencia ausente = ficha rechazada); el banco ejecuta las sentencias congeladas, NUNCA una re-interpretacion del agente. Consecuencia de diseño: las sentencias se DECLARAN en la conciliacion (C) y dejan de escribirse como texto libre en I — lo que corre en la PC del Director es lo que el Director aprobo.

**Capa 4 — Panel desde el registro (D4, D5):** `guardrails/panel_estado.py` (NUEVO) genera el bloque de estado del panel de apertura LEYENDO los registros (rules.yaml vigente, ficha congelada con su firma, lecciones con destino — las `pendiente` impresas — y `_encendido.json`) en vez de reconstruirlo de memoria; vive DENTRO del guardian del despertar: el encendido lo invoca como parte de su veredicto — **sin VERDE no hay panel** (hereda el fail-closed de GH-20); en el meta-proyecto (sin encendido mecanizado) lo declara explicitamente. Remision unica en prompt_arranque.md Paso 1.5 (patron S119).

## 3. Validadores nuevos (clase Python, sin dependencias externas, NH29)

1. **`sentencias_ejecutables` (GH-22):** params `{'sentencias': [...]}` — cada elemento con el esquema sentencia_python (validado al inicio: campo ausente o fuera de esquema = error de regla, fail-closed); compila el codigo inline (`-c`) y ejecuta cada sentencia con `cwd = raiz + cd`; verifica codigo de retorno == esperado y stdout esperado como subcadena. Rechazo completo con la sentencia culpable y su salida.
2. **`portabilidad_sentencias` (GH-23):** mismas entradas; exige `cd` declarado en cada sentencia y que toda ruta citada en el codigo exista bajo raiz+cd (el comando trae su propio mundo).
3. **`portabilidad_tests` (GH-24):** params `{'rutas': [...]}`; analisis AST por fichero; catalogo cerrado de disparadores y catalogo cerrado de exenciones (maquinaria portable), ambos documentados aqui; disparador sin maquinaria portable en el fichero → VIOLACION con fichero y disparador.
4. **`diagnostico_salida` (GH-25):** re-ejecuta las sentencias del banco y exige el contrato de salida (OK en stdout; diagnostico nunca solo en stderr); `stdout_esperado` de una sentencia exitosa debe contener OK.
5. **`leccion_promovida` (GH-26):** params `{'registro': ..., 'destinos_validos': [...]}`; parsea el registro de lecciones (bloques `### LXXX`); toda leccion lleva `destino` valido; faltantes → VIOLACION con la lista.
6. **`portabilidad_rutas` (GH-06b):** params `{'rutas_ps1': [...], 'inventario': ...}`; extrae tokens de fichero (extensiones conocidas, sin comodines ni variables) de los ps1 y verifica que existan en el inventario del paquete; token ausente → VIOLACION con la ruta.
7. **Quinto tipo `sentencia_python` en `_ejecutar_criterio`:** el banco ejecuta la sentencia congelada del criterio (cd, codigo o ruta, stdout esperado, codigo de retorno esperado) con el mismo esquema y semantica de GH-22 — una sola gramatica para la ficha y el banco.
8. **Esquema al cargar (E1/E2):** `_cargar_ficha` valida la gramatica de TODOS los criterios al cargar la ficha: tipo fuera del catalogo cerrado o sentencia incompleta → `ErrorRegistroInvalido` (ficha rechazada, fail-closed).

## 4. Tabla de criterios de la ficha congelada (sede exacta de cada C-XX.k)

| Id | Tipo | Sede (objetivo) | Patron / comprobacion | Garantiza |
|---|---|---|---|---|
| C-00.1 | presencia | worklog_EP.md | trace 1a2ba2d0926085fd | veredicto S141 registrado verbatim |
| C-00.2 | presencia | meta/vision_integral_proceso_v2.1.md | cerradura | vision integral: la G4 citada |
| C-00.3 | presencia | meta/vision_integral_proceso_v2.1.md | Gauntlet | vision integral: la G3 citada |
| C-00.4 | test_existente | guardrails/tests | pytest -q → exit 0 | bateria verde |
| C-01.1 | presencia | guardrails/rules.yaml | GH-22 | regla del banco declarada |
| C-01.2 | presencia | guardrails/rules.yaml | sentencias_ejecutables | validador cableado en el registro |
| C-01.3 | presencia | guardrails/validators.py | sentencias_ejecutables | validador implementado |
| C-01.4 | presencia | guardrails/engine.py | embarque | fase del banco en el motor |
| C-01.5 | test_existente | guardrails/tests | pytest -q → exit 0 | bateria verde |
| C-02.1 | presencia | guardrails/rules.yaml | GH-23 | portabilidad de sentencias |
| C-02.2 | presencia | guardrails/rules.yaml | GH-24 | portabilidad de tests |
| C-02.3 | presencia | guardrails/rules.yaml | GH-25 | diagnostico por stdout |
| C-02.4 | presencia | guardrails/rules.yaml | GH-06b | promovida a permanente |
| C-02.5 | presencia | guardrails/validators.py | portabilidad_tests | validador implementado |
| C-02.6 | presencia | guardrails/validators.py | diagnostico_salida | validador implementado |
| C-02.7 | test_existente | guardrails/tests | pytest -q → exit 0 | bateria verde |
| C-03.1 | presencia | guardrails/empaquetador.py | embarque | paso 0 llama al banco |
| C-03.2 | presencia | meta/spec_estrategia_v2.1.md | sin verde no hay zip | cerradura conciliada en la spec |
| C-03.3 | presencia | meta/spec_estrategia_v2.1.md | 12 pasos | la plantilla congelada citada |
| C-03.4 | ausencia | plantillas/plantilla_script_entrega_proyecto.ps1 | embarque (0) | la plantilla 12 pasos NO se toca |
| C-04.1 | presencia | guardrails/rules.yaml | GH-26 | promocion de lecciones |
| C-04.2 | presencia | guardrails/validators.py | leccion_promovida | validador implementado |
| C-04.3 | presencia | agent-learn/lecciones_aprendidas.md | destino | campo destino en el registro |
| C-04.4 | test_existente | guardrails/tests | pytest -q → exit 0 | bateria verde |
| C-05.1 | presencia | guardrails/panel_estado.py | rules.yaml | el panel lee el registro |
| C-05.2 | presencia | guardrails/panel_estado.py | _encendido | el panel lee el despertar |
| C-05.3 | presencia | prompt_arranque.md | panel_estado | remision en Paso 1.5 (patron S119) |
| C-05.4 | presencia | meta/spec_estrategia_v2.1.md | panel | contrato del panel conciliado |
| C-05.5 | test_existente | guardrails/tests | pytest -q → exit 0 | bateria verde |
| C-06.1 | presencia | guardrails/validators.py | sentencia_python | quinto tipo implementado |
| C-06.2 | presencia | meta/spec_estrategia_v2.1.md | sentencia_python | gramatica ampliada conciliada |
| C-06.3 | presencia | meta/spec_estrategia_v2.1.md | manifiesto de sentencias | congelacion declarada |
| C-06.4 | test_existente | guardrails/tests | pytest -q → exit 0 | bateria verde |
| C-07.1 | presencia | guardrails/rules.yaml | max_lineas_modulo: 720 | re-umbral conciliado |
| C-07.2 | ausencia | guardrails/rules.yaml | max_lineas_modulo: 520 (0) | umbral antiguo retirado |
| C-07.3 | presencia | meta/spec_estrategia_v2.1.md | 720 | re-umbral declarado en la spec |
| C-07.4 | test_existente | guardrails/tests | pytest -q → exit 0 | bateria verde |
| C-08.1 | presencia | meta/historial_versiones.md | v2.1 | version del ciclo asentada |
| C-08.2 | presencia | meta/spec_estrategia_v2.1.md | autoverificacion | I-close con el motor sobre su propio paquete |
| C-08.3 | presencia | meta/spec_estrategia_v2.1.md | sentencia de actualizacion | ultima palabra del Director vigente |
| C-08.4 | inventario | guardrails/registros/registro_conciliacion_estrategia_v2.1.yaml | existe | la ficha congelada presente |
| C-08.5 | test_existente | guardrails/tests | pytest -q → exit 0 | bateria verde |

## 5. Fase embarque del motor (contrato de la puerta)

- `ORDEN_PUERTA['embarque'] = ['GH-22', 'GH-23', 'GH-24', 'GH-25', 'GH-26', 'GH-06', 'GH-06b', 'GH-07', 'GH-17']` — el banco completo: sentencias compiladas y corridas, mundos propios, tests portables, diagnostico por stdout, lecciones con destino, inventario manifiesto↔arbol (GH-06 pre-zip), rutas de ps1 dentro del inventario, veredicto desde ejecucion y Crítico independiente.
- `--fase embarque` EXIGE `--evidencias` (GH-07 y GH-17 viven en la fase; fail-closed sin ellas).
- La verificacion GH-06 en embarque corre PRE-ZIP: manifiesto congelado ↔ arbol real que se embarcara (la verificacion con el zip real la re-ejecuta la puerta `--fase final`, GH-16).
- Las sentencias del banco de ESTA autoverificacion v2.1 (congeladas como params de GH-22 en rules.yaml, propiedad del Director): S-01 pytest de la bateria; S-02 importacion de la cerradura completa (engine, validators, empaquetador, panel_estado); S-03 puerta `--fase pre` del motor sobre la ficha v2.1 con su firma. El motor se autoverifica: sus reglas corren sobre su propio paquete.

## 6. Calidad estatica re-conciliada (C-07)

- validators.py pasara de 456 a ~690 lineas con los 5 validadores + esquema; el umbral `max_lineas_modulo` se re-concilia **520 → 720** en rules.yaml (GH-18); los demas umbrales NO cambian (max_lineas_funcion 60, max_parametros 7, max_decisiones_funcion 20); engine.py permanece dentro del umbral. La obra nueva NO comprime codigo para caber: el umbral se concilia, no se esquiva.

## 7. Pruebas (la bateria crece con la obra)

- Cada validador nuevo con sus casos: esquema completo/incompleto, banco VERDE y con fallo (compile, retorno, stdout), mundo propio (cd y rutas), disparadores con y sin maquinaria portable, lecciones con y sin destino, rutas citadas dentro y fuera del inventario, panel con y sin VERDE, empaquetador paso 0 fail-closed (embarque ROJO → sin zip), puerta embarque completa.
- Conteo del registro 21 → 27 reglas asentado en test_engine.py; casos minimos de las reglas nuevas en test_reglas_parametrizado.py; bateria esperada ~118 pruebas.

## 8. Calidad de la entrega y autoverificacion (I-close)

- Orden de cierre: pytest VERDE → puerta `--fase pre` VERDE → Crítico SUBAGENTE INDEPENDIENTE con umbral cero (GH-17, Task sin permisos de escritura) → evidencias v2.1 → veredicto v2.1 (42 criterios OK) → empaquetador con paso 0 (embarque VERDE) → zip v2.1 → **autoverificacion**: el paquete extraido pasa su propia bateria (pytest dentro del arbol extraido del zip; el motor se autoverifica sobre su propio paquete) → puerta `--fase final` VERDE con evidencias.
- La entrega viaja por el flujo oficial (download/, GH-02); su ultima palabra es la **sentencia de actualizacion** ejecutada en la PC del Director (NH5; jerarquia C-06 de la v2.0 vigente); CZAI hereda la cerradura al distribuir guardrails/ en su siguiente ciclo (un dato, un dueño).

## 9. Grafo de la I (dentro del grafo declarado en la ficha; GH-19)

- **Se toca:** guardrails/validators.py, guardrails/engine.py, guardrails/rules.yaml, guardrails/empaquetador.py (NUEVO), guardrails/panel_estado.py (NUEVO), guardrails/tests/* (nuevos casos), guardrails/registros/registro_conciliacion_estrategia_v2.1.yaml (ya congelada), guardrails/registros/veredicto_gauntlet_estrategia_v2.1.yaml (NUEVO), guardrails/registros/evidencias_estrategia_v2.1.yaml (NUEVO), agent-learn/lecciones_aprendidas.md (campo destino), prompt_arranque.md (remision panel_estado), meta/historial_versiones.md (v2.1), meta/spec_estrategia_v2.1.md, meta/plan_estrategia_v2.1.md, MANIFIESTO_ENTREGA.txt (regenerado), worklog_EP.md + espejo (NH20).
- **NO se toca:** update_estrategia.ps1 (v4.3.0, sin cambios), plantillas/plantilla_script_entrega_proyecto.ps1 (12 pasos congelados; C-03.4 de ausencia lo prueba), fichas y veredictos historicos, GH-01..GH-21 (solo se añaden), la sentencia del Director.

---
*Especificacion de la fase E — estrategia v2.1. Autoria EP (rector de la estrategia). Materia prima: ficha congelada firma 88dc0fc0830ac5fb13a915eabc0bb2cef74e4b247fda34e2e8c6c6536f5df3fd; nada se implementa fuera de esta especificacion (GH-12) ni fuera del grafo (GH-19).*
