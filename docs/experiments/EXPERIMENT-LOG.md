# Registro de experimentos de ARGOS

**Competición:** Kaggle Google Gemma 4 Developer Agent Competition (`gemma-4-developer-agent`)
**Autor:** José Antonio Flores Solano — usuario Kaggle **jafs696**
**Fecha de este documento:** 4 de diciembre de 2026
**Método:** solo lectura. Reconstrucción a partir de la auditoría de los `agent.yaml`/`eval_config.yaml` de v0.8–v1.1 (29 nov 2026), del ZIP de v1.2 y de los puntajes verificados en Kaggle. Nada ejecutado, ningún repositorio modificado.

> **Reglas de lectura de este registro:**
> - **Una sola evaluación por configuración.** Cada versión se envió una vez y se puntuó una vez. No hay repeticiones de ninguna configuración, por lo que la variabilidad entre ejecuciones **no está medida** para ARGOS.
> - **Puntuaciones públicas redondeadas.** Kaggle muestra los puntajes con dos decimales (p. ej. 0.17). Con ~58 tareas públicas, cada tarea vale ~0.017; un redondeo de ±0.005 equivale a menos de una tarea, pero las diferencias pequeñas entre versiones (0.02–0.04) equivalen a solo 1–3 tareas.
> - **No se afirma causalidad donde solo hay asociación.** Un cambio y un cambio de puntaje que ocurren juntos no demuestran que el primero causara el segundo. La única variable que cambió en cada transición está documentada; el resto es inferencia, marcada como tal.
> - **Ruido de referencia:** mediciones de otros participantes documentan que un mismo archivo sin cambios varía entre 0.12 y 0.17, y que diferencias de 0.03–0.05 entre dos envíos no distinguen un diseño de otro. El umbral práctico usado aquí es **±2 tareas públicas (~0.03)**.

---

## Experimento 1 — v0.8 (base)

| Campo | Contenido |
|---|---|
| **Fecha de envío** | 15 nov 2026, 19:55 (GMT-0600) |
| **Hipótesis** | Un agente de un solo `LlmAgent` (Google ADK), con instrucción IMPLEMENT-AND-VERIFY y 5 herramientas mínimas, puede resolver errores reales de Python dentro del presupuesto del harness (20 llamadas, 5 min/tarea). |
| **Cambio realizado** | Versión base. Instrucción IMPLEMENT-AND-VERIFY: interpretar el comportamiento, un grep estrecho, un excerpt, editar en las llamadas 4–6, ejecutar un test, diff y submit. Modelo Gemma 4 12B QAT (`gemma-4-12b-it-qat-w4a16-ct`). Herramientas: `run_command`, `edit_file`, `write_file`, `get_status`, `submit_patch`. Generación: temperature 0.2, top_p 0.95, max_output_tokens 2048, thinking_budget 1024, include_thoughts true. Evaluación: 20 llamadas, 5 min, 50 turnos. |
| **Resultado observado** | Público **0.06** (~3–4 tareas públicas). Privado **0.03** (~2 tareas privadas). Estado: Succeeded. |
| **Limitaciones** | Sin trayectorias reales del agente: el preflight es solo CPU (`gpu: false`, `inference: false`), sin llamadas al modelo ni a herramientas sobre tareas reales. No se puede reconstruir en qué paso pierde cada tarea (localización, edición, verificación o presupuesto). La descripción de `agent.yaml` dice "ARGOS v0.7" (desactualizada respecto a la versión enviada). Hash del ZIP no re-verificado hoy (procede de la auditoría del 29 nov; el ZIP no se conserva localmente). |

## Experimento 2 — v0.9 (reproducción antes de editar)

| Campo | Contenido |
|---|---|
| **Fecha de envío** | 18 nov 2026, 14:39 (GMT-0600) |
| **Hipótesis** | Exigir la reproducción del fallo antes de editar (flujo OBSERVE → REPRODUCE → EDIT → VERIFY → SUBMIT) mejora la tasa de resolución frente a editar tras una inspección breve. |
| **Cambio realizado** | **Reescritura completa de la instrucción.** v0.9 introduce: máximo 4 inspecciones antes de ejecutar comportamiento; REPRODUCE obligatorio (test existente o experimento con assertion, scripts en `/tmp`, probar un caso adyacente); EDIT solo tras reproducción o ruta fallida inspeccionada, con máximo 2 inspecciones adicionales; VERIFY con el MISMO check más una regresión; reserva de llamadas (al menos 12 de 20 para reproducción, edición y verificación). Modelo, herramientas, generación y evaluación **sin cambios** (12B). |
| **Resultado observado** | Público 0.06 → **0.08** (+0.02, unas 1–2 tareas públicas). Privado 0.03 → **0.03** (sin cambio observado). Estado: Succeeded. |
| **Limitaciones** | El incremento (+0.02) está dentro del rango de variabilidad de referencia (±2 tareas) derivado de mediciones de otros participantes (evidencia externa; el ruido propio de ARGOS no fue medido). No se puede concluir que la estrategia de reproducir antes de editar sea mejor: la mejora es pequeña y no concluyente. Sin trayectorias reales: no se sabe si el agente reprodujo realmente antes de editar en las tareas resueltas. Hash del ZIP no re-verificado hoy (procede de la auditoría del 29 nov; el ZIP no se conserva localmente). |

## Experimento 3 — v1.0 (modelo 12B → 31B)

| Campo | Contenido |
|---|---|
| **Fecha de envío** | 21 nov 2026, 16:24 (GMT-0600) |
| **Hipótesis** | Un modelo base mayor (Gemma 4 31B QAT en lugar de 12B QAT), con la instrucción congelada, mejora la tasa de resolución. |
| **Cambio realizado** | **Solo el modelo:** `model: gemma-4-12b-it-qat-w4a16-ct` → `gemma-4-31b-it-qat-w4a16-ct`. La instrucción es byte por byte idéntica a v0.9 (mismo `instruction_sha256`). Herramientas, generación y evaluación **sin cambios**. La descripción de `agent.yaml` quedó desactualizada (sigue diciendo "ARGOS v0.9"). |
| **Resultado observado** | Público 0.08 → **0.17** (+0.09, unas 5 tareas públicas). Privado 0.03 → **0.13** (+0.10). Es el **mayor incremento observado** de toda la participación y el único cambio que supera el umbral de referencia de ±2 tareas derivado de la variabilidad documentada por otros participantes (evidencia externa). Estado: Succeeded. Seleccionada como Final Submission (2 dic). |
| **Limitaciones** | **Asociación, no causalidad demostrada.** El cambio de modelo es la única variable que cambió y el incremento supera el umbral de referencia de ±2 tareas derivado de la variabilidad documentada por otros participantes (evidencia externa), pero con una sola evaluación por configuración no se puede descartar que parte del salto sea varianza de ejecución: no existe un reenvío idéntico de v0.9 ni de v1.0 que mida el ruido propio de ARGOS. Además, el modelo mayor consume más tiempo por llamada dentro del mismo presupuesto de 5 min/tarea; no hay telemetría de tiempo de ejecución por tarea para comprobar si alguna tarea se quedó sin tiempo. Hash del ZIP no re-verificado hoy (procede de la auditoría del 29 nov; solo el prefijo `42d91c4d5c3e…` constaba en el informe de participación; el hash completo procede de la auditoría). |

## Experimento 4 — v1.1 (RED-GREEN estricto)

| Campo | Contenido |
|---|---|
| **Fecha de envío** | 27 nov 2026, 14:08:28 (GMT-0600) |
| **Hipótesis** | Endurecer el ciclo de reproducción-verificación (RED-GREEN estricto) mejora la tasa de resolución frente a la reproducción laxa de v1.0: el agente no debe declarar una edición válida sin evidencia, ni debilitar el check para que pase. |
| **Cambio realizado** | **Solo se añadió el párrafo RED-GREEN HANDOFF** al final de la instrucción: tratar `run_command` como evidencia estructurada; un `CommandError` con `exit_code=1` y una assertion fallida real puede ser el RED esperado; tras RED, la siguiente llamada debe editar esa ruta; exigir `status="ok"` y diff no vacío antes de declarar una edición válida; tras editar, re-ejecutar el MISMO check y llamarlo GREEN solo si ejecuta y pasa; nunca debilitar el check ni ocultar fallos con un pipeline. Modelo (31B), herramientas, generación y evaluación **sin cambios**. |
| **Resultado observado** | Público 0.17 → **0.13** (−0.04, unas 2–3 tareas públicas). Privado 0.13 → **0.10** (−0.03). Estado: Succeeded. Seleccionada como Final Submission (2 dic) por empate con v1.2 y prioridad temporal. Tardó ~32 horas en puntuarse (27 nov 14:08 → 28 nov 22:15 CST); es cola + ejecución, no evidencia de cercanía al límite de 12 h. |
| **Limitaciones** | La diferencia (−0.04) está dentro del rango de variabilidad de referencia (±2 tareas) derivado de mediciones de otros participantes (evidencia externa; el ruido propio de ARGOS no fue medido); no se puede concluir que la estrategia RED-GREEN sea peor que v1.0, ni tampoco que sea mejor. El preflight de v1.1 es el único que ejecuta herramientas reales, y solo sobre un fixture sintético (4 llamadas a herramientas, 0 llamadas al modelo, PASS: casos RED → edición → GREEN, edición fallida no contada como válida, error de setup distinguido de una reproducción RED). No hay trayectorias reales que muestren si el agente aplicó RED-GREEN en las tareas de la competición ni si debilitó algún check. Hash del ZIP **verificado hoy** contra `files/submission.zip`. |

## Experimento 5 — v1.2 (más presupuesto de razonamiento)

| Campo | Contenido |
|---|---|
| **Fecha de envío** | 1 dic 2026, 09:52:54 (GMT-0600), a ciegas |
| **Hipótesis** | Subir el presupuesto de razonamiento y de salida (`thinking_budget` 1024 → 2048, `max_output_tokens` 2048 → 4096) mejora la tasa de resolución: los tokens de razonamiento cuentan dentro de `max_output_tokens`, y con 2048 de salida y 1024 de thinking el razonamiento consumía la mitad de la salida, por lo que el modelo podía responder antes de terminar de planificar una reparación multi-paso. |
| **Cambio realizado** | **Exactamente dos líneas** de `agent.yaml` (verificado por `diff` contra v1.1): `max_output_tokens: 2048` → `4096`; `thinking_budget: 1024` → `2048`. Instrucción, modelo (31B), herramientas y evaluación **sin cambios**. v1.2 **no tiene notebook**: se construyó a partir del ZIP de v1.1. |
| **Resultado observado** | Público 0.13 → **0.13** (sin cambio). Privado 0.10 → **0.10** (sin cambio). Estado: Succeeded. **No se observó mejora medible.** No seleccionada. El puntaje público se confirmó en la revisión del 2 de diciembre a las 13:29 CST. |
| **Limitaciones** | Una sola evaluación; "sin mejora observada" **no demuestra ausencia de efecto**: con ~58 tareas públicas y un rango de variabilidad de referencia de ±2 tareas (evidencia externa; el ruido propio de ARGOS no fue medido), un efecto real pequeño (1–2 tareas) sería indistinguible de cero. El envío se hizo a ciegas (sin resultado visible antes del cierre) y no hubo margen para una repetición. Tampoco hay telemetría de cuánto thinking consumió realmente el modelo por tarea, ni de si alguna tarea se acercó al límite de 5 min por el thinking mayor. Hash del ZIP **verificado hoy** contra `files/ARGOS_v12_submission.zip` (y contra su copia en `files/v12-upload/submission.zip`, mismo hash). |

---

## Resumen de resultados

| Versión | Fecha | Variable | Pública | Privada | Δ pública | Lectura |
|---|---|---|---|---|---|---|
| v0.8 | 15 nov | Base (12B, IMPLEMENT-AND-VERIFY) | 0.06 | 0.03 | — | Referencia inicial |
| v0.9 | 18 nov | Instrucción (reproducción antes de editar) | 0.08 | 0.03 | +0.02 | Dentro del rango de referencia (ev. externa) |
| v1.0 | 21 nov | Modelo (12B → 31B) | 0.17 | 0.13 | +0.09 | Único cambio que supera el umbral de referencia (±2 tareas, ev. externa) |
| v1.1 | 27 nov | Instrucción (RED-GREEN estricto) | 0.13 | 0.10 | −0.04 | Dentro del rango de referencia (ev. externa) |
| v1.2 | 1 dic | Presupuesto de generación (thinking 1024 → 2048) | 0.13 | 0.10 | 0.00 | Sin mejora observada |

**Resultado final:** privado 0.13 (mejor privada de las finales: v1.0), puesto 4,005 de 7,142. Público: puesto 3,402, mejor 0.17. Sin premio (top 3 privados: 0.22, 0.21, 0.21).

---

## Limitaciones generales del registro (aplican a los 5 experimentos)

1. **Una sola evaluación por configuración.** Ninguna configuración se repitió. La variabilidad entre ejecuciones de ARGOS no está medida; el ruido de referencia procede de otros participantes, no de ARGOS.
2. **Puntuaciones públicas redondeadas** a dos decimales por Kaggle. Las equivalencias en tareas (~0.017 por tarea pública) son aritmética sobre ~58 tareas, no cifras oficiales.
3. **Sin trayectorias reales del agente.** Los preflights (v0.8–v1.1) son solo CPU, sin llamadas al modelo sobre tareas de la competición (salvo el fixture sintético de v1.1). No hay llamadas a herramientas, archivos editados, pruebas ejecutadas ni errores de ejecución real que auditar. No se puede reconstruir en qué paso pierde cada tarea.
4. **Sin telemetría por tarea.** No hay datos de tiempo de ejecución por tarea, llamadas consumidas por tarea, ni tokens de thinking usados. No se puede comprobar si alguna tarea se quedó sin tiempo o sin llamadas.
5. **Sin evidencia con Gemma 4 31B QAT para las estrategias de referencia.** Los números del estado del arte (SWE-bench y otros) son de modelos frontera (GPT-4/4o, Claude). Toda transferencia a ARGOS es hipótesis pendiente de validación.
6. **El límite de 1 envío por día y puntuaciones que tardan 12–46 horas** impidieron repeticiones y dejaron solo una iteración con resultado visible antes del cierre (30 nov) y una última ciega (1–2 dic).
7. **Hashes de ZIP de v0.8, v0.9 y v1.0 no re-verificados hoy:** proceden de la auditoría del 29 nov 2026; sus ZIP no se conservan localmente. Ver `docs/evidence/EVIDENCE.md`.

---

## Fuentes

- `files/INFORME-INVESTIGACION-ARGOS-v1.2.md` (auditoría de v0.8–v1.1, hipótesis H1–H6, 29 nov 2026).
- `files/INFORME-INVESTIGACION-COMPARATIVA-v12.md` (ruido, thinking, localización, multi-agente).
- `files/INFORME-estado-del-arte-agentes-v1.2.md` (estrategias de referencia en SWE-bench).
- `files/investigacion-gemma-4-31b.md` (IFEval, BFCLv4, LiveCodeBench, localización).
- `files/INFORME-reglas-evaluacion-v1.2.md` (reglas oficiales, presupuestos, trampas).
- Archivos de auditoría locales (privados) — `agent.yaml` y `eval_config.yaml` de v0.8–v1.1.
- Verificación en vivo en Kaggle, sesión jafs696, 4 dic 2026, 17:55 CST.
