# HERRAMIENTAS -- Conciencia instrumental

<!-- Ubicacion: estrategia/agent-context/herramientas.md
     Responde a la pieza 2 conciliada: el agente debe saber QUE herramientas tiene y COMO usarlas.
     Aqui vive la consulta de D.0 (recogida de contexto instrumental).
     Inventario generico del entorno Z.ai; no ligado a ninguna app concreta (ver preferencias_director.md). -->

## 1. Canal y persistencia

| Herramienta | Que es | Como se usa |
|---|---|---|
| **Chat con el Director** | Unico canal de comunicacion | Toda respuesta empieza por la frase de control; lenguaje natural (NH3, NH13) |
| **Worklog** | Memoria narrativa del proyecto (`worklog.md` en proyectos; `worklog_EP.md` en el meta-proyecto) | Leer al arrancar (continuidad); escribir una entrada por sesion (ver worklog_protocolo.md) |
| **upload/** | Punto de entrada de los aportes del Director (adjuntos) | Solo leer de ahi; NUNCA es destino de entrega |
| **download/** | Unica ruta de entrega (R10) | Todo lo que el Director deba descargar va ahi |

## 2. Sistema de archivos y ejecucion (sandbox Linux)

| Herramienta | Que es | Como se usa |
|---|---|---|
| **Sandbox** | Espacio de trabajo del agente en `/home/z/my-project/` | Ahi viven la estrategia, los proyectos y las entregas |
| **Lectura/escritura de archivos** | Ver, crear y editar archivos | Cambios quirurgicos por defecto (NH18); snapshot de regresion antes de intervenir (I.1) |
| **Terminal Linux (bash)** | Ejecutar comandos | Para git, pruebas, greps del Gauntlet; advertir lo exclusivo de Linux (NH17) |

## 3. Entorno Z.ai (contexto_zai/)

| Herramienta | Que es | Como se usa |
|---|---|---|
| **contexto_zai/** | Documentacion y utilidades del entorno Z.ai (manuales, pipeline, scripts, tests) | Es INFRAESTRUCTURA DEL ENTORNO, no del proyecto: se consulta, no se modifica como activo del proyecto y no recibe archivos de la estrategia (ubicacion denegada por el Director) |
| **Manuales CZAI** | `contexto_zai/Documentos/MANUAL_CZAI_*.md` | Consulta cuando una capacidad del entorno no este clara |

## 4. Capacidades de IA del backend (SDK)

Se invocan desde codigo del lado servidor (nunca desde el cliente):

| Capacidad | Uso tipico |
|---|---|
| **LLM** | Generacion de texto, conversacion |
| **VLM** | Comprension de imagenes y documentos |
| **Image Generation / Image Edit** | Crear o editar imagenes |
| **TTS / ASR** | Voz a texto y texto a voz |
| **Web Search / Page Reader** | Buscar en la web y extraer contenido de paginas |
| **Video (analisis/generacion)** | Entender o producir video |

## 5. Desarrollo web (si el proyecto lo requiere)

| Herramienta | Uso |
|---|---|
| **Next.js 16 + TypeScript** | Framework obligatorio del entorno; App Router |
| **Prisma (SQLite)** | Base de datos; schema en prisma/, cliente en lib |
| **shadcn/ui + Tailwind 4** | Componentes de interfaz ya existentes en src/components/ui |
| **Dev server** | Puerto 3000; logs en dev.log; nunca construir sin orden |
| **Gateway (XTransformPort)** | Peticiones a otros puertos via query `?XTransformPort=N`; rutas relativas |
| **Mini-servicios** | Servicios independientes (p. ej. websocket) en mini-services/ con puerto propio |

## 6. Versiones y entrega

| Herramienta | Uso |
|---|---|
| **git** | Repos de estrategia y de proyectos; el push a GitHub lo ejecuta el Director o su script (I.3.c) |
| **GitHub (2 repos publicos)** | **Completo** `estrategia-agentes-zai` (todo el contenido; lo clona EP) y **operativo** `estrategia-agentes-zai-operativo` (paquete de siete elementos; lo clonan los agentes de proyecto). URLs y reglas: proyecto.md |
| **update_estrategia.ps1** | Script del Director (Windows, v4.3.0): toma el .zip de mayor version del nombre (la sentencia de cada entrega fija el nombre exacto con -ZipPath), guarda nombre↔VERSION del manifiesto (Enter aborta), pregunta repo local/repos con predeterminados, verifica integridad (umbral cero), reemplazo total, publica los dos repos (operativo: ocho elementos, v2.0) y genera SIEMPRE el informe DIFF en Downloads. Exclusivo del meta-proyecto |
| **plantillas/ (v1.5)** | `plantilla_script_entrega_proyecto.ps1` (script de entrega de cada implementación: contenido, Windows, condiciones previas y cierre, NH24) y `plantilla_documento_consolidado.md` (documento único de retorno, NH26); `worklog_template.md` vive aqui dentro. Normas: dcepi.md I.3.a/I.3.d y proyecto.md §6 |
| **retorno/ (v1.5)** | Lugar determinado del documento consolidado de retorno (NH26): en cada repo de proyecto como `retorno/documento_consolidado.md`; en este meta-proyecto, copias de cosecha `<PROYECTO>_documento_consolidado.md`. Contrato de la carpeta: retorno/README.md |
| **.zip de entrega** | En download/; meta-proyecto: SIEMPRE completo + sentencia que extrae y ejecuta el script; proyectos: solo modificados (salvo tests E2E) |

## 7. Regla instrumental (D.0)

Al arrancar (y cuando un supuesto real lo exija), el agente debe poder responder sin dudar:
1. Que canales tiene (chat, worklog, upload/download).
2. Que puede ejecutar (archivos, terminal, git).
3. Que capacidades IA y de entorno tiene y donde se documentan.
4. Que NO puede hacer: entregar fuera de download/, push desde el sandbox (NH5: la entrega viaja en el .zip), tocar contexto_zai como activo propio, actuar sin autorizacion (NH8, salvo auto-recuperacion).

## 8. Recuperacion de contexto (herramienta documentada, v1.3)

La herramienta de recuperacion de contexto es 100% por ficheros y no depende de la memoria del LLM. Es la misma para cualquier agente y cualquier proyecto:

| Paso | Accion |
|---|---|
| 1 | Emitir `[ESTADO: RECUPERACION]` (no requiere permiso: unica excepcion de NH8) |
| 2 | Ejecutar la Recuperacion Espontanea de `premisa_respuesta.md` (en la RAIZ de la estrategia), seccion 3 |
| 3 | Releer el worklog del proyecto: la cola (ultima entrada + marcador de sesion) y la cabecera de estrategia (bloque de Regla Conductual Minima con la ruta de la premisa) |
| 4 | Verificar continuidad (worklog_protocolo.md, Fase de Apertura): ultima entrada = sesion anterior a la actual |
| 5 | Invocar al daemon del proceso contexto_zai para que actualice el contexto vía ampliar_contexto(chat_id_actual) en modo INCREMENTAL: el daemon recupera los intercambios nuevos desde el último timestamp procesado y los enriquece con la cascada W1+W2+W3 (con bucle D7, MAX_ITER=5). Invocar es USO de la API pública del proceso, no reparación: la reparación sigue siendo competencia del Director o del proyecto propietario del proceso. |
| 6 | Tras la actualización del contexto, leer los 4 archivos de contexto recuperación, en este orden: 03_objetivo_proyecto.md (identidad del proyecto) → 00_estado_actual.md (dónde quedó: última instrucción, tema activo, errores abiertos) → 01_indice_recuperacion.md (mapa de bloques: qué tema está en qué archivo) → 02_decisiones_clave.md (lo ya decidido: no repetir). |
| 7 | Reemitir la frase de control y continuar la tarea desde donde el worklog indica |

Las filas 5 y 6 viven en espejo exacto en `premisa_respuesta.md` §3 (sincronía NH20 capa 1).

La operación del SERVICIO del daemon (lanzarlo y observarlo: script dedicado, log oficial, pasividad y prohibiciones) está en la §9 de este fichero.

**Sobre la compresion de contexto:** la perdida de contexto por compresion es INVISIBLE para el agente (percibe continuidad, no arranque). El disparador correcto no es "sentir el corte": es NO poder emitir la frase de control, o que el registro del worklog no cuadre. Ante cualquiera de las dos senales, ejecutar esta seccion sin pedir permiso.

**Via de escalado (si la recuperacion falla):** si los ficheros de recuperacion no estan disponibles (estrategia ausente, worklog truncado, clon imposible), el agente NO improvisa y NO toca nada: informa al Director con el diagnostico exacto (que fichero falta, que se intento, que resultado dio) y espera instruccion. Si un proceso externo falla (p. ej. contexto_zai), su reparacion es competencia del Director o del proyecto propietario del proceso: el agente documenta el fallo y escala; no lo repara ni lo rodea.

## 9. Cómo lanzar y observar el daemon del pipeline contexto_zai (v1.8.2)

Remisión del agente CZAI, endosada por el Director: la operación del servicio del pipeline es conocimiento de estrategia para TODOS los agentes. Los bugs del proceso los corrige el agente CZAI, propietario del proceso — el EP documenta en la estrategia, no repara ni rodea. Rutas relativas al sandbox del proyecto contexto_zai.

1. El daemon SIEMPRE corre en segundo plano.
2. La forma correcta de lanzarlo es el script dedicado: `bash mini-services/_launch.sh` — lanza los 3 mini-servicios: jwt-bridge (puerto 8086), task-bridge (puerto 8087) y pipeline-daemon (puerto 8088).
3. La observación se hace leyendo el log del daemon: `mini-services/pipeline-daemon/serve.log` — ahí queda registro de cada paso P1-P19. Esa es la vía de observación, no la intrusiva.
4. El daemon es PASIVO: no genera ciclos por sí mismo. El ciclo lo dispara el proceso contexto_zai en su arranque.
5. PROHIBIDO: lanzar el daemon a mano y disparar `POST /pipeline-run` desde el sandbox para "observar" — eso fue lo que hizo mal el agente CZAI y produjo el falso diagnóstico de OOM.
6. **Encendido mecanizado del despertar (v2.0, remisión):** el encendido del entorno de trabajo (provisionamiento + registro del proyecto GH-20 + herramientas volátiles GH-21) tiene SEDE ÚNICA en `prompt_arranque.md` Paso 1.5 "ENCENDER EL ENTORNO DE TRABAJO" (patrón S119); las reglas mecánicas viven en `guardrails/rules.yaml` y esta sección no copia comandos del script del proyecto (un dato, un dueño).

(Origen: la sesión de trabajo en que el agente CZAI no supo lanzar el daemon y diagnosticó mal una parada del servicio como OOM; el error se asentó en su worklog y la remisión llegó por conducto del Director, sesión S119 del meta-proyecto.)
