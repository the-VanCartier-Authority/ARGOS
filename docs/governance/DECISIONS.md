# Registros de decisión técnica (ADR) de ARGOS

**Competición:** Kaggle Google Gemma 4 Developer Agent Competition (`gemma-4-developer-agent`)
**Autor:** José Antonio Flores Solano — usuario Kaggle **jafs696**
**Fecha de este documento:** 4 de diciembre de 2026
**Método:** solo lectura. Reconstrucción a partir de la auditoría de v0.8–v1.1 (29 nov 2026), del ZIP de v1.2 y de los resultados verificados en Kaggle. Nada ejecutado, ningún repositorio modificado.

> **Formato de cada registro:** Decision · Reason · Evidence · Limitation · Status.
> **Regla de lectura:** "Evidence" recoge solo lo medido en ARGOS o en fuentes citadas; "Limitation" recoge lo que la decisión no demuestra. Una sola evaluación por configuración no establece causalidad.

---

## ADR-001 — Single-agent architecture (un LlmAgent sin sub-agentes)

- **Decision:** ARGOS es un único `LlmAgent` de Google ADK (`argos_core`, `output_key: repair_summary`), sin sub-agentes, en las 5 versiones (v0.8–v1.2). Toda la lógica vive en una sola instrucción declarativa en `agent.yaml`.
- **Reason:** arquitectura simple y acotada bajo el presupuesto de ejecución: 20 llamadas a herramientas y 5 minutos por tarea, 12 horas totales para ~120 tareas. Un solo agente evita repartir ese presupuesto entre varios agentes y evita la complejidad de orquestación (cada sub-agente consumiría del mismo presupuesto de llamadas y tiempo, y todos deben usar la misma variante de modelo por regla).
- **Evidence:** los 5 `agent.yaml` auditados declaran la misma estructura (`agent_class: LlmAgent`, sin `sub_agents`). El mejor resultado de la participación (v1.0: público 0.17, privado 0.13) se obtuvo con esta arquitectura. La investigación externa respalda la decisión: una ablación controlada de otro participante (evidencia externa) — analizador + programador ganó +1 tarea de 129 (dentro del rango de variabilidad de referencia) — y los diseños multi-agente en el leaderboard puntuaron 0.05–0.13 frente a 0.12–0.20 para agentes únicos (evidencia externa).
- **Limitation:** no se probó ninguna alternativa multi-agente en ARGOS, por lo que no hay evidencia experimental propia de que el single-agent sea mejor: la decisión se respalda en investigación externa, no en un resultado de ARGOS. Un segundo pase (revisión independiente del parche) podría detectar errores que la auto-refinación no detecta, pero no se probó por falta de presupuesto de llamadas y de tiempo antes del cierre.
- **Status:** **Adoptada y mantenida en las 5 versiones.** Vigente como arquitectura de referencia para trabajo futuro.

## ADR-002 — Gemma 4 31B QAT (reemplazo de 12B por 31B QAT)

- **Decision:** a partir de v1.0, el modelo base es `gemma-4-31b-it-qat-w4a16-ct` (Gemma 4 31B, QAT, pesos 4 bits, activaciones 16 bits, checkpoint `google/gemma-4-31B-it-qat-w4a16-ct`), en lugar de `gemma-4-12b-it-qat-w4a16-ct` (v0.8/v0.9). Es el único modelo base permitido por envío entre las 4 variantes QAT; todos los agentes y sub-agentes deben usar la misma variante.
- **Reason:** el 31B es la variante mayor permitida y la investigación previa indicaba mejor seguimiento de instrucciones y mejor código en un turno que el 12B, con la instrucción congelada para aislar el efecto del modelo.
- **Evidence:** resultado observado con la instrucción byte-idéntica: público 0.08 → 0.17 (+0.09, unas 5 tareas) y privado 0.03 → 0.13 (+0.10). Es el único cambio de ARGOS que supera el umbral de referencia de ±2 tareas públicas derivado de la variabilidad documentada por otros participantes (evidencia externa; el ruido propio de ARGOS no fue medido). Evidencia externa del modelo: IFEval 90,7% sin thinking / 94,6% con thinking; LiveCodeBench v6 71,4–80%; BFCLv4 85,0% un turno frente a 66,3% multi-turn (evaluación independiente).
- **Limitation:** **una evaluación por configuración no establece causalidad.** El incremento está asociado al cambio de modelo, pero parte del salto podría ser varianza de ejecución; no existe un reenvío idéntico de v0.9 ni de v1.0 que mida el ruido propio de ARGOS. Además, el modelo mayor consume más tiempo por llamada dentro del mismo presupuesto de 5 min/tarea, y no hay telemetría de tiempo por tarea para comprobarlo. El hash del ZIP de v1.0 procede de la auditoría del 29 nov y no fue re-verificado hoy (el ZIP no se conserva localmente).
- **Status:** **Adoptada.** v1.0 y v1.1 (ambas 31B) fueron las Final Submissions seleccionadas.

## ADR-003 — Increased reasoning budget (thinking_budget 1024 → 2048, max_output_tokens 2048 → 4096)

- **Decision:** en v1.2, subir `thinking_budget` de 1024 a 2048 y `max_output_tokens` de 2048 a 4096 en `generate_content_config`, sin tocar la instrucción, el modelo, las herramientas ni la evaluación. Es el cambio H1 de la investigación del 29 nov, aceptado como candidato principal (5/6 criterios, 2 parciales).
- **Reason:** los tokens de razonamiento cuentan dentro de `max_output_tokens`; con 2048 de salida y 1024 de thinking, el razonamiento consumía la mitad de la salida y el modelo podía responder antes de terminar de planificar una reparación multi-paso. Era la palanca más barata con evidencia directa de mejora en benchmarks del propio modelo (thinking +2,9 a +3,9 puntos en IFEval/LiveCodeBench) y el único cambio que no añadía llamadas ni contexto al bucle agentic. Mantenía el presupuesto: 20 llamadas / 5 min por tarea, 120 × 5 min = 10 h, dentro de las 12 h.
- **Evidence:** resultado observado: v1.2 mismo puntaje público que v1.1 (**0.13**) y mismo privado (**0.10**). **No se observó mejora medible.** Evidencia externa mixta: desactivar el thinking reduce a la mitad las tareas resueltas en una ablación controlada (efecto grande de *tener* thinking), pero la ablación 2048 vs 4096 de otro participante dio 50 vs 48 tareas (dentro del rango de variabilidad de referencia; evidencia externa). ARGOS ya tenía thinking activado desde v0.8, así que el efecto grande ya estaba capturado.
- **Limitation:** "sin mejora observada" **no demuestra ausencia de efecto**: con ~58 tareas públicas y un rango de variabilidad de referencia de ±2 tareas (evidencia externa; el ruido propio de ARGOS no fue medido), un efecto real pequeño (1–2 tareas) sería indistinguible de cero con una sola evaluación. El envío se hizo a ciegas y no hubo margen para repetición. No hay telemetría de cuánto thinking consumió realmente el modelo por tarea ni de si alguna tarea se acercó al límite de 5 min por el thinking mayor.
- **Status:** **No adoptado como mejora demostrada.** v1.2 quedó fuera de la selección final. El cambio queda documentado como experimento con resultado nulo observado, no como mejora.

## ADR-004 — Herramientas mínimas: localización con grep/sed en vez de grafos de código

- **Decision:** ARGOS usa solo 5 de las 9 herramientas del harness (`run_command`, `edit_file`, `write_file`, `get_status`, `submit_patch`) en las 5 versiones, y localiza el código a editar exclusivamente con `grep`/`sed` vía `run_command`. No usa `read_file`, `get_code_neighbors`, `search_similar_code` ni `get_code_subgraph`. No hay recuperación semántica.
- **Reason:** las herramientas de grafos no mostraron ventaja para localizar en la evidencia disponible, y `search_similar_code` es búsqueda offline por símbolos (claves de embedding), no por lenguaje natural: una estrategia que le pida búsquedas en lenguaje natural no funciona. Mantener 5 herramientas reduce la superficie de decisión del agente en cada turno (el modelo pierde ~19 puntos al encadenar llamadas a herramientas: BFCLv4 85,0% un turno → 66,3% multi-turn) y no añade llamadas de exploración al presupuesto de 20.
- **Evidence:** los 5 `agent.yaml` auditados declaran las mismas 5 herramientas; en ninguna versión aparecen las herramientas de grafos. Evidencia externa: File Hit@5 en 129 tareas — grafo 29,5%, embeddings 24,8%, BM25 sobre el texto de la tarea 65,1%, búsqueda shell por palabras del título 67,4%. El mejor resultado de ARGOS (v1.0) se obtuvo con esta configuración mínima.
- **Limitation:** no se probó ninguna herramienta de grafos ni recuperación semántica en ARGOS, por lo que no hay evidencia experimental propia de que `grep`/`sed` sea mejor: la decisión se respalda en investigación externa, no en un resultado de ARGOS. La localización es el cuello de botella **medido dentro de la competición por otros participantes** (Hit@5 de fusión de señales 32,5%; issues sin ancla léxica 10,7%), pero **no se midió directamente en ARGOS** por falta de trayectorias. Es posible que una localización mejor (p. ej. usar el 31B como re-ranker, que sube los issues sin ancla de 8,9% a 46,4% en el estudio citado) mejorara el resultado; no se probó.
- **Status:** **Adoptada y mantenida en las 5 versiones.** Vigente como configuración de referencia; la localización es la primera candidata a mejorar en trabajo futuro (ver `docs/governance/ROADMAP.md`).

## ADR-005 — Reproducción antes de editar (RED-GREEN)

- **Decision:** a partir de v0.9, la instrucción exige reproducir el fallo antes de editar (flujo OBSERVE → REPRODUCE → EDIT → VERIFY → SUBMIT). En v1.1 se endurece con el párrafo RED-GREEN HANDOFF: tratar `run_command` como evidencia estructurada; un `CommandError` con `exit_code=1` y una assertion fallida real puede ser el RED esperado; tras RED, la siguiente llamada debe editar esa ruta; exigir `status="ok"` y diff no vacío antes de declarar una edición válida; tras editar, re-ejecutar el MISMO check y llamarlo GREEN solo si ejecuta y pasa; nunca debilitar el check ni ocultar fallos con un pipeline. Los scripts de reproducción viven en `/tmp`, nunca en `/workspace` (donde contaminarían el diff).
- **Reason:** la trayectoria exitosa documentada en la literatura es ENTENDER → REPRODUCIR → ARREGLAR → VERIFICAR, y la fallida edita antes de leer y entra en "edit thrash". El test de reproducción, congelado, funciona como especificación ejecutable y como guarda contra el autoengaño (la auto-refinación con el mismo modelo no detecta errores de su propia interpretación; la verificación independiente sí).
- **Evidence:** resultado observado: v0.9 (reproducción) +0.02 público, 0.00 privado — dentro del rango de variabilidad de referencia (evidencia externa); v1.1 (RED-GREEN estricto) −0.04 público, −0.03 privado — dentro del rango de variabilidad de referencia (evidencia externa). **Sin mejora medida en ARGOS.** Evidencia externa mixta: Agentless, añadir tests de reproducción para selección de parches subió de 81 a 96/300 en Lite, pero la ventaja es de solo 4 problemas frente a un error estándar de ~8 (no estadísticamente sólida); el propio Agentless encontró que reproducir primero "puede no mejorar el rendimiento". Google BRT Agent reportó 30% más de bugs con arreglos plausibles. El preflight de v1.1 verifica el mecanismo sobre un fixture sintético (4 llamadas a herramientas, 0 llamadas al modelo, PASS: RED → edición → GREEN, edición fallida no contada como válida, error de setup distinguido de RED).
- **Limitation:** con una sola evaluación por configuración y diferencias dentro del rango de variabilidad de referencia (evidencia externa), **no se puede concluir que la estrategia sea mejor ni peor**. Sin trayectorias reales no se sabe si el agente reprodujo realmente antes de editar en las tareas de la competición ni si debilitó algún check para que pasara: v1.1 exige RED→GREEN, pero nada en la configuración impide que el agente debilite el check (el "congelar el test" quedó como hipótesis H2 aceptada como candidata secundaria y no se envió). El mecanismo solo se verificó sobre un fixture sintético, no sobre tareas reales.
- **Status:** **Adoptada en la instrucción (v0.9 y v1.1), sin mejora medida.** v1.1 fue seleccionada como Final Submission por empate con v1.2 y prioridad temporal, no por superioridad demostrada. El endurecimiento pendiente (congelar el test de reproducción) queda como trabajo futuro.

---

## Decisiones explícitamente rechazadas (con evidencia)

Estas opciones se descartaron antes o durante la participación y se documentan para no reabrirlas sin evidencia nueva:

| Opción rechazada | Motivo (evidencia) |
|---|---|
| Multi-agente (analizador + programador) | Evidencia externa — ablación controlada de otro participante: +1 tarea de 129 (dentro del rango de variabilidad de referencia); multi-agente en leaderboard 0.05–0.13 vs 0.12–0.20 single-agent. Sin respaldo medible en ARGOS. |
| Herramientas de grafos de código como primer paso | Evidencia externa (estudio de otro participante): File Hit@5 grafo 29,5% vs BM25 65,1%; `search_similar_code` exige nombre de nodo exacto. |
| Ajustar temperatura / top-p | Evidencia externa: se mueve dentro del rango de variabilidad de referencia (temp 0,0 → 47; 0,4 → 51; 1,0 → 51 vs referencia 48). No gastar envíos en esto. |
| LoRA de uso de herramientas | Evidencia externa: sin tasa de resolución medida; un equipo lo entrenó sin medirla. |
| Cambiar de modelo o mezclar modelos | Prohibido por las reglas (un solo modelo base por envío). |
| Selección determinista entre 2–3 candidatos (H5) | Sin evidencia en este harness; coste 2–3× llamadas por tarea; no validable con el presupuesto actual (viabilidad ❌). |
| Revisión independiente del parche con sub-agente (H6) | Sin evidencia con Gemma 4 31B; el sub-agente consume del mismo presupuesto de 20 llamadas / 5 min; no validable con seguridad antes del cierre. |
| Combinar varios cambios en un solo envío (H1+H2+H3) | Fusionar dos reglas validadas por separado perdió 7 tareas netas en un estudio citado; cada envío debe llevar un solo cambio con un mecanismo declarado. |

---

## Fuentes

- `files/INFORME-INVESTIGACION-ARGOS-v1.2.md` — hipótesis H1–H6 con criterios de aceptación, análisis de riesgos y compatibilidad (29 nov 2026).
- `files/INFORME-INVESTIGACION-COMPARATIVA-v12.md` — ruido, thinking, localización, multi-agente, grafos.
- `files/INFORME-estado-del-arte-agentes-v1.2.md` — Agentless, SpecRover, SHERLOC, CuraLoc, DRA, RETRACE, RECAP.
- `files/investigacion-gemma-4-31b.md` — IFEval, BFCLv4, LiveCodeBench, localización.
- `files/INFORME-reglas-evaluacion-v1.2.md` — reglas oficiales (modelo único, 9 herramientas, YAML declarativo, sin internet, < 3 GiB, 1 envío/día, 2 finales).
- Archivos de auditoría locales (privados) — `agent.yaml` y `eval_config.yaml` de v0.8–v1.1.
- Verificación en vivo en Kaggle, sesión jafs696, 4 dic 2026, 17:55 CST.
