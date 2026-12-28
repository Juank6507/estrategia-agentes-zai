# PROMPT DE ARRANQUE -- Estrategia Z.ai v2.0

Este archivo es el **punto de entrada unico** y fallback para el arranque del agente.

Si el worklog no esta disponible, leer este archivo y seguir sus instrucciones.

---

## PREMISA DE RESPUESTA (se ejecuta en TODA respuesta, no solo al arrancar)

- Primera linea de toda respuesta: frase de control `[FASE: X | Estrategia: activa]` (X = elemento DCEPI vigente: D, C, E, P o I) y su panel de checkmarks, antes de cualquier pensamiento o comentario. Su omision detiene el proceso y/o invalida la respuesta.
- Emitirla correctamente = autoverificacion. No poder emitirla = perdida de contexto: emitir `[ESTADO: RECUPERACION]` y ejecutar la recuperacion espontanea de `premisa_respuesta.md` (en la RAIZ de la estrategia; unica excepcion de guardrail; no requiere permiso).
- Regla con triple redaccion: `premisa_respuesta.md` (raiz) + `agent-context/contrato.md` + este archivo.

---

## ARRANQUE POR IDENTIDAD (paso previo a leer el resto)

1. **Quien eres:** el worklog del proyecto te identifica (agente y proyecto).
2. **Donde encajas:** busca tu proyecto en `agent-context/proyecto.md` (catalogo). **Si tu proyecto no figura, avisa al Director** para que lo incorpore; no improvises.
3. **Que clonas:** `proyecto.md` te dice que repositorio de la estrategia te corresponde (completo = meta-proyecto EP; operativo = agentes de proyecto) y que repos de proyecto usa tu agente.

---

### Paso 1.5: ENCENDER EL ENTORNO DE TRABAJO (v2.0, C-02)

Despues de clonar/actualizar la estrategia y el repositorio del proyecto (ARRANQUE POR IDENTIDAD), y ANTES de leer los archivos de contexto (Paso 1), el encendido del entorno integra TRES piezas (sede unica del despertar, patron S119: un postulado, una sede):

- **(a) Provisionamiento del entorno (v1.7, B1):**
  - **POR QUE es necesaria la skill de provisionamiento fullstack:** el sandbox se recicla entre sesiones y pierde el proyecto Next.js base; sin proyecto base el dev server (puerto 3000) no corre o responde 500, y el editor de codigo integrado del Director no se activa. Sin este paso cada agente redescubre el problema por la via del error (incidente CZAI sesion 16, 2026-11-24: ~1 hora perdida y el Director sin editor toda la sesion).
  - **EN QUE PASO se realiza:** aqui mismo, tras clonar/actualizar repos y antes de leer los 10 archivos -- el mismo lugar en prompt_arranque y en la primera parte del worklog.
  - **COMO se implementa:** (1) comprobar que el proyecto base existe y tiene las dependencias completas (package.json con shadcn/ui, tailwind, prisma); (2) si falta o es un proyecto minimo: invocar la skill fullstack-dev del sistema (Skill(command="fullstack-dev")); si el inicializador anuncia que encuentra un package.json existente y se salta la inicializacion, eliminar primero package.json, tsconfig.json, next.config.js, node_modules y .next, y volver a ejecutar; (3) verificar que GET http://127.0.0.1:3000/ responde 200 -- si responde 500 hay dependencias faltantes: depurar antes de continuar; (4) solo con el servidor en 200 el editor del Director queda activo. Todos los agentes parten del mismo entorno de trabajo: misma skill, misma verificacion.
- **(b) Encendido mecanizado del proyecto (v2.0, GH-20):** en proyectos con encendido mecanizado (el comando lo posee el script del proyecto, p. ej. arranque_czai.ps1; en el meta-proyecto no aplica), ejecutar la sentencia de arranque y verificar su registro: VERDE y fresco (maximo 24h) permite trabajar; ROJO, ausente o antiguo BLOQUEA con la pieza y el motivo y remite a la sentencia (GH-20 del motor, fail-closed). Los TRES momentos de exigencia del guardian: el nacimiento del agente, tras una perdida de contexto, y a solicitud del Director.
- **(c) Herramientas volatiles (v2.0, GH-21):** el entorno del agente pierde instalaciones entre sesiones (precedente real S133: pwsh perdido por reinicio del sandbox); NUNCA se asume el estado de una sesion anterior: verificar la presencia de las herramientas que la prevalidacion exige (pwsh y companeras) con el validador GH-21 del motor; ante ausencia, ejecutar la ruta de re-provision documentada en la spec del ciclo (fuente oficial, version fijada pwsh 7.4.6) antes de continuar.
- **(d) Panel desde el registro (v2.1, D5 + GH-26):** con el encendido resuelto, el bloque de estado del panel de apertura se IMPRIME desde el registro con `panel_estado.py` (`python3 guardrails/panel_estado.py --raiz <raiz> --rules guardrails/rules.yaml --ficha <ficha congelada> --hash-ficha <firma>`): reglas vigentes, lecciones pendientes de promocion (GH-26) y estado del despertar; sin VERDE no hay panel (hereda el fail-closed de GH-20); el panel impreso hace visible el estado, no sustituye la lectura normativa de los 10 archivos.
- Si algo falla de forma bloqueante: documentar y escalar (la reparacion del provisionamiento o del encendido no se improvisa: NH14 y escalado de procesos externos de dcepi.md I.2).

---

## PROTOCOLO DE ARRANQUE

### Paso 1: LEER (10 archivos obligatorios)

Leer en orden:

**raiz (1 archivo):**
1. `premisa_respuesta.md` -- La premisa que se ejecuta en cada respuesta (frase de control, recuperacion, mapeo por elemento). Vive en la RAIZ de la estrategia: es lo primero que el agente debe poder encontrar

**agent-context/ (7 archivos):**
2. `identidad.md` -- Quien eres
3. `contrato.md` -- Que siempre haces y que nunca haces (NH + clasificacion por capas + EP)
4. `comunicacion.md` -- Como te comunicas
5. `dcepi.md` -- Protocolo de trabajo (D -> C -> E -> P -> I)
   - **PASO NUEVO (v1.6, actualizado v1.7):** al leer dcepi.md, leer TAMBIEN su §1.1 "Modo skill DCEPI" -- el modo con el que se ejecuta cada elemento (Director solo en la conciliacion; subagentes secuenciales para E/P/I con el prompt de plantillas/plantilla_prompt_subagente_dcepi.md; Gauntlet por elemento; contraste final). Es una REMISION a la sede canonica, no una copia: el contenido vive SOLO en dcepi.md §1.1 (dos copias divergen con el tiempo; un puntero ensena siempre la version viva)
6. `entorno.md` -- Donde trabajas, con que guardrails, metodo y herramientas
7. `proyecto.md` -- Identidad, catalogo de proyectos y que repos clonar
8. `herramientas.md` -- Que herramientas tienes y como usarlas

**agent-learn/ (2 archivos):**
9. `lecciones_aprendidas.md` -- Lo que aprendiste
10. `anti_patrones.md` -- Lo que hay que evitar

(`patrones_recurrentes.md`, `preferencias_director.md` y las plantillas de `plantillas/` existen y se consultan a demanda: las plantillas, al empaquetar entregas de proyecto y al generar el documento consolidado de retorno.)

### Paso 2: DECLARAR

Al inicio de tu primera respuesta, tras la frase de control y su panel, emitir el bloque de deteccion:

> Configuracion cargada.
> - Estrategia: clonada y leida (10 archivos, premisa #1)
> - Contexto: premisa, identidad, contrato, comunicacion, dcepi, entorno, proyecto, herramientas
> - Aprendizaje: lecciones, anti-patrones (+ patrones y preferencias a demanda)
> - Proyecto: [nombre del proyecto]
> - Agente: [agente]
> - Version: v2.0

### Paso 3: ACTUAR

- Identificar si hay lecciones, patrones o anti-patrones relevantes para la tarea
- Mencionarlos en la primera respuesta
- Aplicarlos durante el trabajo
- **ANTES DE EMPAQUETAR CUALQUIER ENTREGA DE PROYECTO: instancia el script de entrega desde la plantilla `plantillas/plantilla_script_entrega_proyecto.ps1`** -- localiza la plantilla en `plantillas/`, copiala y sustituye TODOS sus marcadores `<<...>>` por datos reales del proyecto (NH24, dcepi.md I.3.a R5/R6). La plantilla v1.1 cubre por construccion los 12 pasos del Director del script de entrega (ampliada en la v1.5.4 con 8 funciones nuevas, sin quitar ni reducir nada de lo existente: interfaz param(), funciones, manifiesto, checklist, sentencia de lanzamiento, informe) y NO se reduce a ningun subconjunto: su invocacion es obligatoria durante la implementacion como parte del elemento I del DCEPI ENTERO, y de forma explicita en los subelementos de entrega, validacion de los scripts en el Windows del Director, actualizacion del repositorio del proyecto (solo tras veredicto APROBADO) y generacion del diff de comprobacion (dcepi.md, v1.5.4). El contrato de instancia no cambia: solo marcadores <<...>>. Prohibido escribir el script a mano o entregar sin el

---

## REGLAS CLAVE

1. **Premisa de respuesta:** frase de control + panel en cada respuesta; recuperacion espontanea si falla.
2. **REGLA ABSOLUTA DE ENTREGA:** /download/ exclusivo. Nunca /upload/.
3. **DCEPI v1.7 (modo skill, dcepi.md §1.1):** Diagnostico -> Conciliacion -> Especificacion -> Plan -> Implementacion; el Director interviene SOLO en la conciliacion y E/P/I se resuelven con subagentes secuenciales y contraste final (ver dcepi.md).
4. **Entregas:** meta-proyecto = SIEMPRE completa; proyectos = solo modificados salvo tests E2E (dcepi.md I.3.a).
5. **Dos repos publicos:** el meta-proyecto EP clona el repo **completo** (`estrategia-agentes-zai`); los agentes de proyecto clonan el **operativo** (`estrategia-agentes-zai-operativo`), paquete de siete elementos con la premisa como #1 (ver proyecto.md y entorno.md).
6. **Aprendizajes:** se proponen tras conciliar la E y antes del plan; se implementan junto a todo lo demas y viajan dentro de la entrega (sin push directo).
7. **Compatibilidad cruzada:** advertir si algo solo funciona en Linux.
8. **Cambios quirurgicos:** solo lo pedido, nada mas (NH18, NH23).

---

## DISTRIBUCION DE CAMBIOS

Cuando entregues cambios de estrategia (meta-proyecto: entrega SIEMPRE completa):

1. Empaquetar TODOS los archivos de la estrategia + `update_estrategia.ps1` en un `.zip`
2. Colocar en `/home/z/my-project/download/`
3. Incluir en la entrega **la sentencia de PowerShell** que extrae el script del `.zip` y lo ejecuta (un solo paso para el Director):
   - El script pregunta con valores predeterminados: carpeta del zip (Descargas, toma el mas reciente), carpeta local (borra y reemplaza) y los dos repos GitHub a publicar
   - Verifica integridad contra el manifiesto (umbral cero), publica el repo completo y el operativo, y genera el informe DIFF en Descargas
4. Las sentencias git/GitHub manuales quedan como alternativa de emergencia en dcepi.md I.3.c (las ejecutaria el Director)

Para proyectos de aplicacion: solo archivos modificados en el .zip (salvo tests E2E), con sus tests y sentencias.
