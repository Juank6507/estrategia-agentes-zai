# LECCIONES APRENDIDAS

<!-- Criterio de inclusion: solo lecciones que el agente aprendio y que son aplicables a sesiones futuras.
     Consolidacion v1.2: experiencias.md fue fundido en este archivo (6 -> 4 archivos). -->

---
### L001 -- Repo de estrategia puede estar desactualizado
- **Sesion:** Multiple
- **Contexto:** Al iniciar sesion, el repo puede tener archivos de versiones anteriores
- **Leccion:** Siempre hacer git pull al inicio. Verificar que los archivos corresponden a la version actual (check de version en spec)
- **Aplica cuando:** Inicio de sesion
- **destino:** chequeo

---
### L002 -- Entrega de archivos siempre por /download/
- **Sesion:** Multiple
- **Contexto:** Se intento usar otras rutas o metodos de entrega
- **Leccion:** /download/ es la UNICA ruta de entrega. REGLA ABSOLUTA. No usar /upload/ ni ninguna otra ruta
- **Aplica cuando:** Cualquier entrega de archivos al Director
- **destino:** regla

---
### L003 -- EP trabaja en sandbox sin acceso a repo privado
- **Sesion:** Multiple
- **Contexto:** El agente intento acceder a repositorios privados o con credenciales
- **Leccion:** El repo operativo es publico (GitHub). Los archivos sensibles van en meta/ del repo completo (local del Director). EP-1: solo repo operativo
- **Aplica cuando:** Acceso a repositorios o distribucion de cambios
- **destino:** chequeo

---
### L004 -- Protocolo de Arranque previene sesiones desactualizadas
- **Sesion:** v1.1
- **Contexto:** Agente comenzo a trabajar sin leer los archivos de estrategia
- **Leccion:** LEER los 10 archivos al inicio es obligatorio (premisa de respuesta como #1). Previene trabajar con contexto stale y violar reglas desconocidas
- **Aplica cuando:** Inicio de cada sesion, sin excepciones
- **destino:** chequeo

---
### L005 -- Scripts PowerShell requieren ASCII puro en Windows
- **Sesion:** v1.1
- **Contexto:** update_estrategia.ps1 tenia em-dash y smart quotes que causaron errores de parsing en Windows PowerShell
- **Leccion:** Para scripts .ps1 que se ejecutan en Windows: solo ASCII. Reemplazar em-dash (--) con doble guion (--), evitar comillas tipograficas, usar UTF-8 sin BOM
- **Aplica cuando:** Crear o modificar scripts .ps1 para el Director
- **destino:** regla

---
### L006 -- El worklog puede ser truncado externamente
- **Sesion:** v1.2 (meta-proyecto)
- **Contexto:** El worklog del sandbox fue truncado entre escrituras propias; la copia de respaldo local tambien fue eliminada
- **Leccion:** Verificar continuidad del worklog en cada arranque (premisa). Las copias locales no son proteccion duradera: la proteccion duradera es el repo GitHub y la entrega completa que siempre incluye el worklog. Restaurar verbatim desde el contexto de sesion y documentar lo no recuperable
- **Aplica cuando:** Inicio de sesion y cualquier discrepancia de registros
- **destino:** chequeo

---
### L007 -- Automatizacion del Director: minimas acciones, cero preguntas
- **Sesion:** v1.2 (meta-proyecto)
- **Contexto:** El Director corrigio el script v2.0 (interactivo, con purga ELIMINADOS) definiendo el flujo exacto: "yo solo tengo que extraer del zip el update_estrategia.ps1 y ejecutarlo"
- **Leccion:** Los scripts para el Director se disenian SIN preguntas y con las minimas acciones humanas posibles; su orden literal define el flujo. La purga quirurgica de eliminados se sustituye por borrado total (salvo .git) + descompresion integra del zip
- **Aplica cuando:** Diseniar o modificar automatizaciones para el Director
- **destino:** criterio

---
### L008 -- Verificacion externa en ambos entornos cierra la entrega
- **Sesion:** v1.2 (meta-proyecto)
- **Contexto:** Tras ejecutar el script en su Windows, el Director pidio verificar el repo de GitHub desde el sandbox
- **Leccion:** Clonar el repo GitHub y verificar (diff -r contra el zip, manifest hash a hash, blobs operativo vs main) cierra I.3c con evidencia en los dos entornos. Criterio diff cero de entrega: local == GitHub == entrega zip
- **Aplica cuando:** Cierre de entregas que publican a GitHub
- **destino:** regla

---
### L009 -- Los aprendizajes se actualizan DENTRO de la implementacion
- **Sesion:** v1.2 (meta-proyecto)
- **Contexto:** Orden del Director en I.3d: la actualizacion de los ficheros de aprendizaje debe producirse dentro de la implementacion y por tanto ANTES de la actualizacion de los repositorios, para que quede dentro del ciclo DCEPI completo
- **Leccion:** El llenado de agent-learn (I.3d) es parte de la I y viaja en la entrega zip: se escribe antes de que el Director actualice los repos con el script. Nunca se pospone fuera del metodo; asi el ciclo DCEPI cierra completo con los aprendizajes ya poblados
- **Aplica cuando:** Cierre de toda implementacion (I.3d, antes de I.3c del Director)
- **destino:** chequeo

---
### L010 -- La compresion de contexto es invisible; el re-anclaje vive embebido
- **Sesion:** v1.3 (meta-proyecto)
- **Contexto:** El contexto se agoto sin senal detectable para el agente (compresion automatica); la memoria del resumen quedo obsoleta y mato conductas prescritas mientras la sesion seguia (diagnostico S34/S35: la memoria decia una cosa y el disco mandaba otra)
- **Leccion:** No se puede detectar la compresion ni confiar en la memoria: el re-anclaje DEBE vivir embebido en los artefactos. Frase de control como primera linea (si no puedes emitirla = perdida de contexto -> recuperacion sin pedir permiso); bloque de Regla Conductual Minima en la cabecera del worklog; recuperacion por ficheros (premisa 3 + herramientas.md 8); read-back tras cada escritura. Asi el agente en crisis se re-ancla con lo que leera de todos modos
- **Aplica cuando:** Inicio de cualquier sesion y ante cualquier duda de continuidad
- **destino:** regla

---
### L011 -- Sin baremo fijado en C, la I se invalida
- **Sesion:** v1.3 (meta-proyecto)
- **Contexto:** La primera implementacion de la v1.3 se ejecuto sin el baremo estrategico fijado en C y el Director la invalido por vicio de procedimiento (S45: "queda invalidada la implementacion de la v1.3, no aplica"); la segunda ejecucion (S48) se hizo tras fijarlo (S46) y fue aceptada. Precedente: v1.2/S21
- **Leccion:** El baremo (como se verificara el cumplimiento, con datos reales del chat) se concilia y fija en C ANTES de entrar en I. Implementar sin baremo = vicio de procedimiento = el trabajo no aplica, aunque el contenido sea bueno
- **Aplica cuando:** Cierre de C y orden de entrada en I
- **destino:** criterio

---
### L012 -- Checklist exigible vs referencia consultable
- **Sesion:** v1.3 (meta-proyecto)
- **Contexto:** Reglas prescritas (frase de control, orden de subelementos, protocolo de arranque) existian como documentos consultables pero se dejaban de ejecutar bajo compresion de contexto; el Director ordeno el protocolo checkmark R29 (S45-S46): "no queda nada a la imaginacion o entendimiento del LLM"
- **Leccion:** Una norma que solo vive como referencia consultable no se cumple bajo perdida de contexto: cada punto debe ser un checkmark exigible y visible en cada respuesta (panel: pregunta + [x]/[?]). Lo que no aparece en el panel no se puede verificar, y lo no verificado se escala, nunca se suple
- **Aplica cuando:** Redaccion de la E y ejecucion de cualquier elemento del metodo
- **destino:** chequeo

---
### L013 -- El panel de checkmarks se redacta en el lenguaje del Director
- **Sesion:** v1.3 (meta-proyecto)
- **Contexto:** Los paneles de las sesiones S48-S49 cumplian la estructura de R29 (puntos, preguntas, estados) pero cada checkmark iba redactado con jerga tecnica (identificadores de commit, comandos, hashes, "diff CERO", "read-back", "perimetro"); el Director lo corrigio (S50): incumplia las normas de comunicacion (NH3 + comunicacion.md) y dificultaba entender cada subelemento tocado del metodo. El aprendizaje I.3d se habia poblado en S49, ANTES de esa orden, y no recogia la leccion: el Director lo constato en S51 ("Al Aprendizajes v1.3 (I.3d) le falta esta parte referente al lenguaje")
- **Leccion:** El panel de checkmarks es lo que ve el Director: cada checkmark se redacta en lenguaje natural (que se hizo, que falta, que debe decidir); la jerga y el detalle tecnico quedan en el worklog como evidencia y se amplian solo a peticion expresa. Un punto tecnicamente cierto pero redactado en jerga se considera NO conforme (R29 punto 7). Ademas: al cierre de cada sesion se releen los aprendizajes; si una orden nueva introduce una leccion, el agent-learn se completa ANTES de regenerar la entrega
- **Aplica cuando:** Redaccion de todo panel de checkmarks y cierre de cada sesion
- **destino:** chequeo

---
### L014 -- Cero errores conocidos: todo defecto detectado se corrige en cuanto se autoriza
- **Sesion:** v1.3.1 (meta-proyecto)
- **Contexto:** El mojibake CP850 del informe DIFF_ENTREGA se detecto en S49 (con prueba matematica y correccion propuesta), se repitio en la segunda pasada y se reconfirmo en S52; quedo listado como pendiente de decision. El Director ordeno (S53): "No pueden haber errores por lo tanto se corrige y se vuelve a actualizar el repo"
- **Leccion:** El estandar del Director es cero errores conocidos: un defecto detectado no se archiva como pendiente sin mas; se re-presenta en cada panel hasta que el Director decide, y cuando autoriza, se corrige y se re-entrega de inmediato (la correccion viaja en la siguiente entrega, antes de cualquier otro trabajo)
- **Aplica cuando:** Cierre de cada sesion con defectos detectados y preparacion de entregas
- **destino:** chequeo

---
### L015 -- Un dato, un dueño
- **Sesion:** v1.4 (meta-proyecto)
- **Contexto:** La revision integral del ciclo v1.4 encontro que el mismo dato (esquema de repos, flujo del script, composicion del paquete operativo, instrucciones de extraccion) vivia repetido en varios archivos sin regla de sede unica; al cambiar una decision, se actualizaba un archivo y los otros quedaban con la version vieja (origen de V1, V3, V4, V6 y V8)
- **Leccion:** Todo dato repetido en varios archivos sin regla expresa acaba divergiendo. Cada dato tiene UN archivo sede (proyecto.md: identidad y URLs; entorno.md: flujo de actualizacion; dcepi.md: metodo; premisa/contrato/prompt_arranque: guardrail por triple redaccion) y los demas archivos remiten; ninguna repeticion sin regla expresa que la justifique
- **Aplica cuando:** Redaccion o modificacion de cualquier archivo de la estrategia y revisiones integrales
- **destino:** criterio

---
### L016 -- Menos pasos manuales del Director, menos errores
- **Sesion:** v1.4 (meta-proyecto)
- **Contexto:** El flujo de actualizacion exigia al Director extraer a mano update_estrategia.ps1 del .zip antes de ejecutarlo, con tres instrucciones distintas segun el archivo que se leyera; el Director lo concilio (V6): "solo me vas a entregar la sentencia de powershell para que lo extraiga y lo ejecute; de esta forma el proceso es mas automatico y con menos errores"
- **Leccion:** Todo paso manual del Director que se pueda automatizar sin perder control se automatiza; las entregas llevan la instruccion canonica unica (sentencia que extrae y ejecuta) y ninguna variante paralela
- **Aplica cuando:** Diseno de entregas y protocolos de actualizacion
- **destino:** criterio

### L017 -- La orden mas reciente del Director manda
- **Sesion:** v1.5.4 (meta-proyecto)
- **Contexto:** El congelamiento "LA plantilla no cambia" (v1.5.3) nacio para impedir una reduccion de la plantilla y de su invocacion; despues el Director fijo los 12 pasos del script de entrega y la plantilla quedo corta (8 brechas en el cruce de CZAI, informe conciliado). El EP no decidio por su cuenta: presento el choque (A ampliar / B instancia con deuda / C generador) y el Director concilio la A
- **Leccion:** Ante un choque entre una norma vigente y una orden nueva del Director, el EP no decide: presenta el choque con opciones y costes, concilia con el Director, y asenta la sustitucion en el metodo; lo protegido por la norma anterior (no reducir) se conserva en la redaccion nueva
- **Aplica cuando:** Normas que limitan cambios futuros y ordenes nuevas del Director sobre lo mismo
- **destino:** chequeo

---
### L018 -- Provisionamiento fullstack obligatorio en el arranque
- **Sesion:** v1.7 (meta-proyecto)
- **Contexto:** El sandbox se recicla y pierde el proyecto Next.js base; sin el el dev server no corre (o responde 500) y el editor integrado del Director no se activa; el agente CZAI redescubrio el problema por la via del error (informe sesion 16, 2026-11-24: ~1 hora perdida y el Director sin editor toda la sesion)
- **Leccion:** El provisionamiento se ejecuta tras clonar repos y antes de leer contexto (Paso 1.5 de prompt_arranque): invocar la skill fullstack-dev, verificar 200 en el puerto 3000 y solo entonces continuar; esta escrito en la primera parte del worklog y en prompt_arranque — no se redescubre por la via del error
- **Aplica cuando:** Inicio de cada sesion y arranque de cualquier agente de proyecto
- **destino:** chequeo

---
### L019 -- Todo requisito conciliado aterriza como regla exigible
- **Sesion:** v1.7 (meta-proyecto)
- **Contexto:** El contrato de tests conciliado en la v1.5 tenia 0 coincidencias en la v1.6.1 y "portabilidad" solo vivia en 2 documentos historicos de meta/ — verificado en disco en la S98: un acuerdo que solo vive en documentos historicos (specs, planes) SE PIERDE entre versiones
- **Leccion:** Al cerrar cada E se verifica donde queda cada requisito como regla exigible (contrato NH, plantilla o metodo); sin sede operativa, no esta implementado; los historicos recuerdan, no sostienen
- **Aplica cuando:** Cierre de la E de cualquier ciclo y revisiones integrales
- **destino:** regla

### L020 -- Toda verificacion que deba existir es exigida por una herramienta que bloquea el avance
- **Sesion:** v1.8 (meta-proyecto)
- **Contexto:** Fallo real del ciclo v1.7 en produccion — el Critico acepto el auto-veredicto del subagente sin validar evidencia alguna, y una checklist verifico ficheros modificados pero no las carpetas completas del zip: dos controles que "existian" en el metodo pero nada los exigia en el momento de la operacion
- **Leccion:** Una regla que pide verificar no es verificacion — quien pide y quien cumple no pueden ser la misma parte (juez y parte); el empaquetado debe NEGARSE a continuar sin veredicto-evidencia desde ejecucion mecanica (GH-07) y sin inventario recursivo completo (GH-06); la verificacion necesaria se aterriza como herramienta que bloquea el avance, no como frase en un documento
- **Aplica cuando:** Diseno de cualquier control de calidad del metodo y revision de entregas
- **destino:** regla

### L021 -- La completitud de una entrega se comprueba por inventario recursivo de carpetas
- **Sesion:** v1.8 (meta-proyecto)
- **Contexto:** El mismo fallo del ciclo v1.7 — zip entregado con carpetas ausentes que la checklist no detecto porque su unit de verificacion era el fichero modificado, no la carpeta
- **Leccion:** La completitud se verifica comparando inventarios RECURSIVOS de ficheros Y carpetas zip↔repo↔manifiesto (GH-06), nunca listas planas de ficheros modificados (GH-03); la unidad correcta de la verificacion de entrega es el arbol completo del paquete, con delta explicito de ausentes y extras
- **Aplica cuando:** Empaquetado y verificacion de entregas
- **destino:** regla

### L022 -- El zip de entrega NUNCA incluye .git (causa Access denied en Windows)
- **Sesion:** v7.1.1 → v7.1.2 (contexto_zai)
- **Contexto:** El staging del zip copio `.git` por error (`cp -r .git .`). El script `Remove-RepoLocal` conserva el `.git` existente del repo local; al descomprimir el zip que tambien trae `.git`, `Expand-Archive` choco con los archivos read-only de `.git/objects/` y aborto con "Access to the path .git/objects/... is denied" en Windows del Director
- **Leccion:** El zip de entrega SIEMPRE se genera sin `.git` (patron correcto: `cp -r contexto_zai/* staging/` sin copiar `.git`). Adicionalmente, `Remove-RepoLocal` y `Expand-Zip` del script de entrega limpian atributos read-only de `.git` antes de operar (medida defensiva). El `.git` del repo local se conserva intacto; el del zip colisiona y aborta
- **Aplica cuando:** Generacion de cualquier zip de entrega de proyecto (meta-proyecto o proyecto de aplicacion)
- **destino:** chequeo

### L023 -- Las sentencias de prueba del script de entrega requieren prefijo de paquete + PYTHONPATH=parent
- **Sesion:** v7.1.2 → v7.1.3 (contexto_zai)
- **Contexto:** El veredicto RECHAZO la entrega v7.1.2 con 10 items fallados. 9 de 10 eran `ModuleNotFoundError: No module named 'contexto_zai'`. Causa raiz: el codigo usa imports absolutos `from contexto_zai.platforms.interfaces import ...` que requieren el directorio PADRE del repo en `sys.path`. Solo `pipeline.py` tenia auto-config de `sys.path` (lineas 43-64); los demas modulos (`pipeline_cascada`, `pipeline_w3`, `pipeline_d7`, `pipeline_archivos`, `platforms/zai/zai_llm`, `coordinador/__init__`) no la tenian. Las sentencias de prueba hacian `cd /d <repo> && python -c "from pipeline_cascada import ..."` (cwd=repo, sin PYTHONPATH=parent), por lo que los imports absolutos dentro de esos modulos fallaban. Adicionalmente, las sentencias usaban imports sin prefijo (`from pipeline_cascada import`) mientras el codigo usa `from contexto_zai.pipeline_cascada import`, creando dos arboles de modulos distintos cuando ambos estilos coexistian — eso causaba tambien `issubclass(ZaiLLM, PlatformLLM) == False` (dual class loading)
- **Leccion:** Las sentencias de prueba del script de entrega SIEMPRE: (1) usan el prefijo de paquete completo (`from contexto_zai.pipeline_cascada import`, nunca `from pipeline_cascada import`); (2) el script setea `$env:PYTHONPATH = (dir padre del repo)` antes de ejecutar Test-Funcionamiento. Esto vale para cualquier proyecto Python con estructura de paquete. Las sentencias con prefijo `contexto_zai.` cargan todo desde el mismo arbol de modulos (PYTHONPATH parent), eliminando el dual module loading que causaba `issubclass == False` y `ModuleNotFoundError`
- **Aplica cuando:** Diseno de sentencias de prueba para cualquier script de entrega de proyecto Python con estructura de paquete
- **destino:** regla

### L024 -- SubagentTask (y BaseModel de pydantic) NO son dataclass: usar model_fields o __fields__
- **Sesion:** v7.1.2 → v7.1.3 (contexto_zai)
- **Contexto:** El veredicto RECHAZO la entrega v7.1.2 con 1 item: `TypeError: must be called with a dataclass type or instance` al usar `dataclasses.fields(SubagentTask)`. `SubagentTask` es `pydantic.BaseModel`, no `dataclass`
- **Leccion:** Los modelos de pydantic NO se introspectan con `dataclasses.fields()`. Usar `SubagentTask.model_fields` (pydantic v2) o `SubagentTask.__fields__` (pydantic v1), con deteccion dinamica: `set((SubagentTask.model_fields if hasattr(SubagentTask, 'model_fields') else SubagentTask.__fields__).keys())`. Antes de escribir una sentencia de prueba que introspecta campos, verificar si el modelo es dataclass o BaseModel
- **Aplica cuando:** Diseno de sentencias de prueba que introspectan campos de modelos Python
- **destino:** pendiente
