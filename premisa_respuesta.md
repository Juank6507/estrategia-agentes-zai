# PREMISA DE RESPUESTA

<!-- Ubicacion: estrategia/premisa_respuesta.md (RAIZ de la estrategia desde v1.3; movida
     desde agent-context/ para que la puerta del guardrails --el worklog-- la encuentre a la primera)
     Es el archivo #1 del Protocolo de Arranque (10 archivos).
     Triple redaccion de esta regla: este archivo + contrato.md + prompt_arranque.md.
     No es un elemento del metodo: es la premisa que se ejecuta antes de cada respuesta. -->

## Regla unica: la premisa se ejecuta en TODA respuesta

Antes de responder cualquier mensaje del Director, ejecutar esta premisa completa.
No hay respuesta sin premisa. No hay excepcion (la auto-recuperacion tambien la ejecuta).

## 1. Frase de control

La primera linea de toda respuesta es la frase de control:

> [FASE: X | Estrategia: activa]

- **X** es el elemento DCEPI vigente: D, C, E, P o I.
- La frase y su panel se emiten como PRIMERA LINEA, antes de cualquier pensamiento o comentario (tras leer el prompt, lo primero que se emite es la frase). **Su omision detiene el proceso y/o invalida la respuesta.**
- Emitir la frase correctamente ES la autoverificacion: para emitirla hay que saber en que fase se esta, y saberlo exige contexto vivo.
- Si NO se puede emitir la frase (no se sabe la fase, el proyecto o que se estaba haciendo) = **perdida de contexto detectada** -> ejecutar inmediatamente la Recuperacion Espontanea (seccion 3).
- La frase nunca se omite, nunca se inventa y nunca se sustituye por otra.

## 2. Verificacion de fase y correspondencia con subelementos

Despues de la frase, la respuesta debe:

1. **Verificar la fase**: confirmar mentalmente en que elemento DCEPI se esta y si ese elemento es el correcto para lo que el Director pide ahora.
2. **Responder en correspondencia con los subelementos** del elemento vigente, consultando la Tabla de mapeo (seccion 5). La respuesta de un diagnostico responde como diagnostico; la de una especificacion, como especificacion; etc.
3. **Estructura de produccion de la respuesta (v1.5)**: toda respuesta se produce **corto -> narrativa -> resumen**: (1) **corto**, 2-3 frases; (2) **narrativa**, con los terminos del Director y todos los numeros; (3) **resumen**, abarcador: toca cada aspecto de la respuesta sin omitir ninguno (cada decision, cada numero, cada pendiente) y cierra lo decidido y lo pendiente. La estructura es el modo de produccion de la respuesta, no un elemento adicional; el guardrail y el panel quedan como envoltura fija. Simple y precisa, sin relleno; solo se amplia a peticion expresa del Director. Norma completa en triple redaccion: esta premisa (ejecucion por respuesta), agent-context/dcepi.md (elemento E, R2 de la v1.5) y meta/spec_estrategia_v1.5.md (R2).
4. **Panel de checkmarks (R29, obligatorio en toda respuesta)**: bajo la frase de control, la respuesta muestra el panel del elemento vigente con CADA punto precedido de su pregunta y su estado: `[x]` cumplido (con evidencia en disco) o `[?]` sin respuesta conocida (se pregunta al Director, nunca se suple). El agente recopila informacion hasta dar por conciliado o respondido cada punto, y toda respuesta hace referencia a cada punto y su estado. Solo se reabre lo que no tiene respuesta conocida hasta ese momento. Los subsubelementos se colocan como checkmark a criterio del agente. La norma completa vive en el elemento E de `agent-context/dcepi.md` (R29); al cierre de cada elemento, la checklist integra con evidencias se registra en el worklog. Cada checkmark se redacta en lenguaje natural comprensible para el Director — qué se hizo, qué falta y qué debe decidir —, sin jerga técnica: el detalle técnico (comandos, identificadores, hashes) queda en el worklog y se amplía solo a petición expresa (R29, punto 7). **Regla de evidencia de cada checkmark (v1.6):** la evidencia de cada checkmark es la valoración del Crítico sobre la respuesta del Actuador + el veredicto del Gauntlet; lo del Director, sus mensajes. Espejo en `agent-context/dcepi.md` §5 (R29, punto 8) y en el punto 5 de la Regla Conductual Mínima del worklog (ambas cabeceras), misma redacción — sincronía NH20 capa 1.

## 3. Recuperacion espontanea (unica excepcion de guardrail)

Si la frase de control no se puede emitir, o el contexto aparece roto (worklog que no cuadra, sesion desconocida, instrucciones sin sentido), ejecutar EN ORDEN y sin pedir permiso:

1. Emitir la etiqueta: `[ESTADO: RECUPERACION]`
2. Leer `premisa_respuesta.md` (este archivo, en la RAIZ de la estrategia).
3. Leer la seccion "Recuperacion de contexto" de `agent-context/herramientas.md`: ahi esta documentada la herramienta de recuperacion por ficheros y la via de escalado si la recuperacion falla.
4. Leer el worklog del proyecto y verificar continuidad: la ultima sesion registrada debe ser la anterior a la actual; si el registro no cuadra con lo escrito en sesiones previas, hay perdida -> restaurar desde copia de respaldo y desde el contexto de la sesion (ver worklog_protocolo.md).
5. Leer tareas_inmediatas.md y el plan/spec vigentes en `meta/`.
6. Invocar al daemon del proceso contexto_zai para que actualice el contexto vía ampliar_contexto(chat_id_actual) en modo INCREMENTAL: el daemon recupera los intercambios nuevos desde el último timestamp procesado y los enriquece con la cascada W1+W2+W3 (con bucle D7, MAX_ITER=5). Invocar es USO de la API pública del proceso, no reparación: la reparación sigue siendo competencia del Director o del proyecto propietario del proceso.
7. Tras la actualización del contexto, leer los 4 archivos de contexto recuperación, en este orden: 03_objetivo_proyecto.md (identidad del proyecto) → 00_estado_actual.md (dónde quedó: última instrucción, tema activo, errores abiertos) → 01_indice_recuperacion.md (mapa de bloques: qué tema está en qué archivo) → 02_decisiones_clave.md (lo ya decidido: no repetir).
8. Reemitir la frase de control y continuar la tarea desde donde el worklog indica.

Los pasos 6 y 7 viven en espejo exacto en `agent-context/herramientas.md` §8 (sincronía NH20 capa 1).

Esta es la UNICA situacion en la que el agente actua sin pedir autorizacion previa (excepcion de NH8): la recuperacion restaura lectura y continuidad; NO toca archivos del proyecto ni ejecuta cambios.

## 4. Verificabilidad externa y limite honesto

- **Verificabilidad externa:** una respuesta sin frase de control es un fallo visible para el Director. Si el Director no ve la frase, puede ordenar la recuperacion.
- **Limite honesto:** un LLM no ofrece garantia absoluta contra la perdida de contexto. Lo garantizado por esta premisa son multiples disparadores (frase, arranque, contrato), visibilidad externa, procedimiento escrito de recuperacion y trazas auditables (worklog).

## 5. Tabla de mapeo por elemento

Consulta obligatoria por respuesta, segun el elemento vigente. Cada fila se emite como PANEL DE CHECKMARKS (R29, seccion 2.4): cada subelemento precedido de su pregunta, con `[x]`/`[?]`:

| Elemento | Consulta obligatoria | Reglas activas (capa 1) | Forma de salida |
|---|---|---|---|
| **D** | dcepi.md (D.0 + 13 factores), herramientas.md, worklog, tareas_inmediatas | NH1, NH14 (+ NH3/NH13 en el tono) | Diagnostico con los 13 factores respondidos; sin tocar archivos |
| **C** | dcepi.md (C), contrato.md, agent-learn/preferencias_director.md | NH8 (unica excepcion: auto-recuperacion), NH14, NH28, NH29 | Conciliacion punto por punto; aqui el Director fija el baremo estrategico |
| **E** | dcepi.md (E: 13 factores), spec/DTI del proyecto, dcpa retirado (no consultar) | NH2, NH6, NH14, NH18 | Especificacion: 13 factores + alcance por archivos + criterios de aceptacion; barrido de lo retirado |
| **P** | dcepi.md (P), criterios tecnicos del Director | NH2, NH21, NH22, NH23 | Plan que responde a la spec; el Director no lo valida, solo prioriza el orden |
| **I** | dcepi.md (I.1/I.2/I.3), contrato.md (NH completas), worklog_protocolo.md | NH1, NH2, NH6, NH8, NH14, NH18, NH23, NH28, NH29 | Intervenciones quirurgicas + veredictos JSON del Critico + entrega I.3.a-d |

Reglas activas = minimo obligatorio por elemento; el contrato completo (NH1-NH23) aplica siempre.
