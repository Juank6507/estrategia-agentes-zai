# PLANTILLA DEL PROMPT DE LANZAMIENTO DEL SUBAGENTE — modo skill DCEPI (v2.0)

<!-- Ubicacion: estrategia/plantillas/plantilla_prompt_subagente_dcepi.md (v2.0, enmienda C-04).
     Sede del prompt de lanzamiento del subagente (dcepi.md §1.1, punto 3). El Crítico
     SUBAGENTE INDEPENDIENTE del ciclo (P9/GH-17; el agente EP lanza al subagente Crítico y
     deja de ejercer de Crítico) lanza CADA subagente (Actuador) de los elementos E, P e I
     en cadena secuencial con esta plantilla. Sustituir TODOS los marcadores <<...>>
     con datos reales del ciclo; NINGUNA entrada se omite ni se deja con marcador:
     un subagente lanzado sin una de las entradas (a)-(e) viola NH28. -->

## Contrato de la plantilla (v2.0)

- **Quién instancia:** el Crítico SUBAGENTE INDEPENDIENTE del ciclo (dcepi.md §1.1 punto 4; GH-17: veredicto JSON con origen subagente) para cada subagente Actuador de E, P e I, en ese orden secuencial; el agente EP lanza al subagente Crítico y no ejerce de Crítico; ninguno salta el orden.
- **Qué se sustituye:** SOLO los marcadores `<<...>>`; nada se añade ni se quita a la estructura de las cuatro entradas y el derivado.
- **Sometimiento:** el subagente queda sometido al contrato entero (NH1-NH29); el ítem (c) transmite las reglas; la portabilidad dual (NH29) y los datos reales (NH25) viajan SIEMPRE.
- **Ciclo:** Actuador = el subagente; Crítico = SUBAGENTE INDEPENDIENTE (P9/GH-17); máximo 5 iteraciones por elemento (MAX_ITER); agotadas, informe de TODAS las iteraciones una a una y escalado al Director.
- **Lo conciliado manda:** nada se implementa fuera de lo conciliado; lo mejorable sobre lo conciliado se explica y SE RE-CONCILIA con el Director antes de implementar (C1).

## Texto del prompt (instanciar con datos reales del ciclo)

**ELEMENTO A RESOLVER:** `<<ELEMENTO: E | P | I>>`

**(a) Subelementos que componen el elemento:** `<<SUBELEMENTOS: la lista oficial de subelementos del elemento según dcepi.md — E: 13 factores + reglas + R29; P: fase técnica; I: I.1/I.2/I.3 con I.3.a-I.3.e>>`

**(b) Ideas conciliadas — el factor más importante, pero no el único:** `<<IDEAS_CONCILIADAS: literal de la C del ciclo vigente, punto por punto>>`

**(c) Forma de resolver la tarea (identificada en los archivos de la estrategia):** `<<FORMA_RESOLVER: reglas NH exigibles del elemento, guardrails, plantillas aplicables, factor 6 de protección; citar archivo y sección de cada regla>>`

**(d) Elementos anteriores — la construcción acumulada tras la conciliación:** `<<ELEMENTOS_ANTERIORES: la E aprobada y su spec; el plan de la P con su orden de fases; los artefactos parciales de la I; los hallazgos y veredictos de las iteraciones Gauntlet previas>>`

**(e) Baremo abarcador de resolución (derivado de a+b+c+d):** `<<BAREMO: cómo se verificará el cumplimiento, punto por punto, con datos reales (NH25); cada criterio verificable (greps, tests, diffs con umbral cero)>>`

## Portabilidad dual — checklist NH29 que viaja SIEMPRE dentro del ítem (c) (v1.7)

El 100% de funcionalidad en AMBOS entornos (Windows del Director + sandbox Linux) es parte del baremo de toda implementación:

- [P1] Imports sin rutas absolutas ni dependencias exclusivas de un solo entorno.
- [P2] Rutas relativas a la raíz del proyecto; separadores portables.
- [P3] Textos y código en UTF-8 sin BOM; escrituras de ficheros con codificación declarada.
- [P4] Fines de línea definidos; diffs normalizando CRLF↔LF.
- [P5] Sentencias de prueba y tests del baremo ejecutables en AMBOS entornos; equivalente documentado si alguno difiere.
- [P6] Ningún comando del baremo que solo exista en uno de los dos entornos.

## Cierre del prompt (verbatim en cada lanzamiento)

> Trabaja SOLO sobre lo conciliado (entrada b) dentro del perímetro de tu elemento (entrada a), con la forma prescrita (entrada c), absorbiendo toda la construcción acumulada (entrada d) y demostrando el cumplimiento con el baremo (entrada e). Si detectas algo mejorable fuera de lo conciliado: NO lo implementes; explícalo para re-conciliación (C1). Tu resultado pasa a la valoración del Crítico SUBAGENTE INDEPENDIENTE (GH-17).
