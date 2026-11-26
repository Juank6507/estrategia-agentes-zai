# WORKLOG

<!-- ╔══════════════════════════════════════════════════════════════╗ -->
<!-- ║  PLANTILLA DE WORKLOG (v1.7)                                 ║ -->
<!-- ║  Ubicacion: estrategia/plantillas/worklog_template.md        ║ -->
<!-- ║  (en la raiz de la estrategia hasta la v1.4.2; desde la      ║ -->
<!-- ║  v1.5 vive en plantillas/, por orden del Director).          ║ -->
<!-- ║  AGENTE NUEVO O PROYECTO NUEVO SIN WORKLOG: este archivo ES  ║ -->
<!-- ║  tu worklog de sesión. Cópialo como worklog.md en el proyecto║ -->
<!-- ║  (NUNCA lo edites in situ) y rige por él desde el minuto 1.  ║ -->
<!-- ║  El protocolo completo vive en worklog_protocolo.md.         ║ -->
<!-- ╚══════════════════════════════════════════════════════════════╝ -->

## REGLA CONDUCTUAL MÍNIMA (se ejecuta en TODA respuesta)

1. **Frase de control:** la primera línea de toda respuesta es `[FASE: X | Estrategia: activa]` (X = elemento DCEPI vigente: D, C, E, P o I), seguida de su panel de checkmarks, antes de cualquier pensamiento o comentario. Su omisión detiene el proceso y/o invalida la respuesta. Si no puedes emitirla = pérdida de contexto → aplica la Recuperación (punto 3) sin pedir permiso.
2. **Premisa de respuesta:** la regla única de conducta vive en `premisa_respuesta.md`, en la RAÍZ de la estrategia (`premisa_respuesta.md`). Ante cualquier duda de cómo responder, léela.
3. **Recuperación de contexto:** si pierdes el hilo (sesión desconocida, worklog que no cuadra), ejecuta la Recuperación Espontánea de `premisa_respuesta.md` (§3) y la sección "Recuperación de contexto" de `agent-context/herramientas.md`. No requiere permiso.
4. **Verificación:** tras cada escritura en disco, read-back (número de líneas + marcador + cola). Nada se da por escrito sin evidencia.
5. **Panel de checkmarks (R29):** toda respuesta muestra, bajo la frase de control, el panel del elemento vigente: cada punto precedido de su pregunta, con `[x]` cumplido (con evidencia en disco) o `[?]` sin respuesta conocida (se pregunta al Director, nunca se suple). Sólo se reabre lo que no tiene respuesta conocida. Los subsubelementos se colocan como checkmark a criterio del agente. Al cierre de cada elemento, la checklist íntegra con evidencias se registra en el worklog. Cada checkmark se redacta en lenguaje natural comprensible para el Director, sin jerga técnica (R29, punto 7); el detalle técnico queda en el worklog como evidencia. **Regla de evidencia de cada checkmark (v1.6):** la evidencia de cada checkmark es la valoración del Crítico sobre la respuesta del Actuador + el veredicto del Gauntlet; lo del Director, sus mensajes. (R29, punto 8; espejo en dcepi §5 y premisa §2.4 — misma redacción, sincronía NH20 capa 1.)

Al iniciar sesión, Z.ai te indicó que leyeras este archivo. Procede así:

1. **Identidad:** este worklog te identifica (agente y proyecto). Con esa identidad consulta `agent-context/proyecto.md`: si tu proyecto no figura en su catálogo, avisa al Director; si figura, él te dice qué repositorio de la estrategia clonar (completo = meta-proyecto EP; operativo = agentes de proyecto) y qué repos de proyecto usar. Si la carpeta de la estrategia no existe, clona TU repo; si existe, actualízala (git pull).
2. **Provisionamiento del entorno de trabajo (v1.7):** después de clonar/actualizar los repos y ANTES de leer los archivos de contexto (paso 4), PROVISIONA — **POR QUÉ:** el sandbox se recicla y pierde el proyecto Next.js base; sin él el dev server (puerto 3000) no corre o responde 500 y el editor integrado del Director no se activa (incidente CZAI sesión 16: ~1 hora perdida). **EN QUÉ PASO:** aquí, tras clonar/actualizar repos y antes de leer los 10 archivos. **CÓMO:** comprobar proyecto base completo (package.json con shadcn/ui, tailwind, prisma); si falta o es un mínimo que estorba, limpiar (package.json, tsconfig.json, next.config.js, node_modules, .next) e invocar la skill fullstack-dev (`Skill(command="fullstack-dev")`); verificar que GET http://127.0.0.1:3000/ responde 200; solo entonces continuar. Fallo bloqueante: documentar y escalar, no improvisar. Redacción canónica: prompt_arranque.md, Paso 1.5; ficha: entorno.md §5.
3. **Protocolo:** lee `worklog_protocolo.md` (fase de apertura: continuidad, número de sesión; fase de cierre: formato verbatim de la entrada).
4. **Arranque:** sigue el Protocolo de Arranque de `prompt_arranque.md` (10 archivos, premisa de respuesta #1).
5. **Protección de este archivo (NH20, dos capas):** la cabecera de estrategia (todo lo anterior a `--- ENTRADAS ---`) solo se actualiza por orden expresa del Director, sincronizada con esta plantilla en cada versión de la estrategia. Las entradas/historia (debajo de `--- ENTRADAS ---`) son intocables: añade tu entrada SOLO por debajo del marcador, con el formato de worklog_protocolo.md; nunca reescribir ni borrar entradas.
6. **Aprendizaje:** los aprendizajes se proponen tras conciliar la E y antes del plan, y se implementan junto a todo lo demás, viajando dentro de la entrega (sin push directo desde el sandbox, regla v1.4).

--- ENTRADAS ---

(Cada entrada de sesión usa el formato verbatim de worklog_protocolo.md:
### [YYYY-MM-DD] — Sesión N — [Agente]
- **Tarea:** lo que se pidió
- **Qué se hizo:** resumen ejecutivo
- **Archivos modificados:** lista
- **Pendiente:** lo que quedó abierto (si hay)

Al final de cada entrada, incluir siempre: `<!-- sesión: N -->`)
<!-- sesión: 0 -->
