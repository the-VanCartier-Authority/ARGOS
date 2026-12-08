# Historial de versiones de ARGOS

**Competición:** Kaggle Google Gemma 4 Developer Agent Competition (`gemma-4-developer-agent`)
**Autor:** José Antonio Flores Solano — usuario Kaggle **jafs696**, equipo en solitario
**Organización:** The Van Cartier Authority
**Fecha de este documento:** 4 de diciembre de 2026
**Método:** solo lectura. Auditoría directa de los `agent.yaml` y `eval_config.yaml` extraídos de los ZIP de envío (v0.8–v1.1) y del ZIP de v1.2; hashes SHA-256 recalculados localmente el 4 de diciembre de 2026. Nada ejecutado, ningún repositorio modificado, sin envíos nuevos.
**Estado:** documento de trabajo — historial y evidencia de la participación. No es material promocional.

> **Regla de lectura:** cada afirmación de este documento procede de una fuente citada en `docs/evidence/EVIDENCE.md`. Lo no verificado se marca como **ausente / no verificado**. Una sola evaluación por configuración no establece causalidad: las diferencias de puntaje se describen como **observadas** o **asociadas**, nunca como efectos demostrados.

---

## 1. Tabla de evolución

| Versión | Fecha de envío (GMT-0600) | Variable modificada | Puntaje público | Puntaje privado | Hash SHA-256 del ZIP | Estado / selección |
|---|---|---|---|---|---|---|
| v0.8 | 15 nov 2026, 19:55 | Base: instrucción IMPLEMENT-AND-VERIFY, modelo 12B | 0.06 | 0.03 | `a060a2460f56a39b1f2473c255c82c003d87f334e0d6627c913d6f932833ad51` † | Succeeded — no seleccionada |
| v0.9 | 18 nov 2026, 14:39 | Reescritura completa de la instrucción | 0.08 | 0.03 | `4a5f116d9778f9c9e17530959dee1d898c79239a437320e143a175d83c0803ae` † | Succeeded — no seleccionada |
| v1.0 | 21 nov 2026, 16:24 | Solo el modelo: 12B → 31B | **0.17** | **0.13** | `42d91c4d5c3efddb8bc30b89e8a1f01baab9357fdca3866303789c2ddba9d3bd` † | Succeeded — **Final Submission** (seleccionada 2 dic 14:47 CST) |
| v1.1 | 27 nov 2026, 14:08:28 | Solo se añadió el párrafo RED-GREEN HANDOFF a la instrucción | 0.13 | 0.10 | `15036efca9b3d741a44ca3c286b089fd1a1f75302f4c4286e3fd9bc15a580fbb` ✓ | Succeeded — **Final Submission** (seleccionada 2 dic 14:47 CST) |
| v1.2 | 1 dic 2026, 09:52:54 | Solo presupuesto de generación: `thinking_budget` 1024 → 2048, `max_output_tokens` 2048 → 4096 | 0.13 | 0.10 | `24bdfb987b30ad089df3b0fe2b69ef77fbdaf33ea7f8d9b7252389f85c642288` ✓ | Succeeded — no seleccionada |

† **Procedencia:** hashes de v0.8, v0.9 y v1.0 proceden de la auditoría del 29 de noviembre de 2026 (`INFORME-INVESTIGACION-ARGOS-v1.2.md`); sus ZIP no se conservan localmente y **no fueron re-verificados hoy**. Ver `docs/evidence/EVIDENCE.md`.

✓ **Verificado hoy (4 dic 2026):** hash recalculado localmente contra el ZIP conservado en `files/`.

**Puntajes privados:** verificados en vivo en la página de envíos de Kaggle el 4 de diciembre de 2026, 17:55 CST, sesión jafs696. Los puntajes privados de **todos** los envíos son visibles en Kaggle; el informe de participación de 21 páginas (4 dic) los daba como no disponibles para v0.8, v0.9 y v1.2 porque en ese momento no se habían consultado — esa afirmación quedó **superada** por la verificación en vivo. Ver `docs/evidence/EVIDENCE.md`, sección de discrepancias.

**Resultado final de la competición:** leaderboard privado definitivo — **puesto 4,005 de 7,142 equipos, 0.13** (mejor privada entre las dos finales: v1.0, 0.13). Leaderboard público: puesto 3,402, mejor pública 0.17. Top 3 privados: 0.22, 0.21, 0.21. **Sin premio.** Ganadores anunciados el 4 de diciembre de 2026, 14:31 CST. Competición cerrada el miércoles 2 de diciembre de 2026, 17:59 CST.

---

## 2. Diferencias exactas entre versiones consecutivas

Cada transición se verificó por comparación directa (`diff`) de los `agent.yaml` y `eval_config.yaml` auditados. En cada paso cambió **una sola cosa** (o, en v0.8 → v0.9, una sola pieza: la instrucción completa).

### v0.8 → v0.9 — Reescritura completa de la instrucción

- **Cambio:** la instrucción se reescribió por completo. v0.8 se presentaba como fase IMPLEMENT-AND-VERIFY (interpretar el comportamiento, un grep estrecho, un excerpt, editar en las llamadas 4–6, ejecutar un test, diff y submit). v0.9 introduce el flujo explícito **OBSERVE → REPRODUCE → EDIT → VERIFY → SUBMIT**: máximo 4 inspecciones antes de ejecutar comportamiento; REPRODUCE obligatorio (test existente o experimento con assertion, scripts en `/tmp`, probar un caso adyacente); EDIT solo tras reproducción o ruta fallida inspeccionada, con máximo 2 inspecciones adicionales; VERIFY con el MISMO check más una regresión; reserva de llamadas (al menos 12 de 20 para reproducción, edición y verificación).
- **Sin cambios:** modelo (12B en ambas), herramientas (5), generación (temperature 0.2, top_p 0.95, max_output_tokens 2048, thinking_budget 1024, include_thoughts true), evaluación (20 llamadas, 5 min, 50 turnos).
- **Descripción de `agent.yaml`:** v0.8 dice *"ARGOS v0.7 single-root coding agent: compatible with harness event compaction model inference"*; v0.9 dice *"ARGOS v0.9: behavioral reproduction before further source exploration"*.
- **Resultado observado:** público 0.06 → 0.08 (+0.02, unas 1–2 tareas públicas); privado 0.03 → 0.03 (sin cambio observado).

### v0.9 → v1.0 — Solo el modelo: 12B → 31B

- **Cambio:** el único cambio en todo `agent.yaml` es la línea `model: gemma-4-12b-it-qat-w4a16-ct` → `gemma-4-31b-it-qat-w4a16-ct` (checkpoint `google/gemma-4-31B-it-qat-w4a16-ct`, 30,7B parámetros, pesos 4 bits, activaciones 16 bits).
- **Verificado:** la instrucción es byte por byte idéntica entre v0.9 y v1.0 (mismo `instruction_sha256`, según la auditoría del 29 nov). Herramientas, generación y evaluación idénticas.
- **Descripción de `agent.yaml`:** quedó **desactualizada** — v1.0 sigue diciendo *"ARGOS v0.9: behavioral reproduction before further source exploration"*. No afecta la puntuación; indica que el cambio se hizo sin revisar el manifiesto completo. La descripción quedó desactualizada en v1.0, v1.1 y v1.2.
- **Resultado observado:** público 0.08 → **0.17** (+0.09, unas 5 tareas públicas); privado 0.03 → **0.13** (+0.10). Es el único cambio que supera el umbral de referencia de ±2 tareas públicas derivado de la variabilidad documentada por otros participantes (evidencia externa; el ruido propio de ARGOS no fue medido, ver §6).

### v1.0 → v1.1 — Solo se añadió el párrafo RED-GREEN HANDOFF

- **Cambio:** se añadió al final de la instrucción el párrafo **RED-GREEN HANDOFF** (pasos 2–4): tratar `run_command` como evidencia estructurada; un `CommandError` con `exit_code=1` y una assertion fallida real puede ser el RED esperado, no un fallo de infraestructura; tras RED, la siguiente llamada debe editar esa ruta con `edit_file` (o `write_file` para un archivo nuevo), no hacer otra lectura; exigir `status="ok"` y diff no vacío antes de declarar una edición válida; tras editar, re-ejecutar el MISMO check con sus assertions intactas y llamarlo GREEN solo si ejecuta y pasa; nunca debilitar el check ni ocultar fallos con un pipeline de shell.
- **Sin cambios:** modelo (31B), herramientas, generación, evaluación. Descripción de `agent.yaml` sigue diciendo *"ARGOS v0.9…"* (desactualizada; la descripción quedó desactualizada en v1.0, v1.1 y v1.2).
- **Resultado observado:** público 0.17 → 0.13 (−0.04, unas 2–3 tareas públicas); privado 0.13 → 0.10 (−0.03). Diferencia del mismo orden que la variabilidad documentada por otros participantes (evidencia externa; el ruido propio de ARGOS no fue medido); no se puede concluir que v1.1 sea peor que v1.0.
- **Tiempo de puntuación:** v1.1 tardó ~32 horas en puntuarse (27 nov 14:08 → 28 nov 22:15 CST). Es cola + ejecución; no es evidencia de que estuviera cerca del límite de 12 horas, porque el tiempo en cola no cuenta como tiempo de ejecución.

### v1.1 → v1.2 — Solo presupuesto de generación

- **Cambio:** exactamente **dos líneas** de `agent.yaml` (verificado por `diff` entre el `agent.yaml` auditado de v1.1 y el extraído del ZIP de v1.2):
  - `max_output_tokens: 2048` → `4096`
  - `thinking_budget: 1024` → `2048`
- **Sin cambios:** instrucción (byte-idéntica, incluido el párrafo RED-GREEN), modelo (31B), herramientas, evaluación (`eval_config.yaml` byte-idéntico, mismo SHA-256). Descripción de `agent.yaml` sigue diciendo *"ARGOS v0.9…"* (desactualizada).
- **Construcción:** v1.2 **no tiene notebook**: se construyó a partir del ZIP de v1.1 cambiando solo esas dos líneas. Su hash de `agent.yaml` (calculado hoy): `a011260c15d7df7ed8163917a759bcdfec41503f28f0ec2c82c66987e1382ace`.
- **Resultado observado:** público 0.13 → 0.13 (sin cambio); privado 0.10 → 0.10 (sin cambio). **No se observó mejora medible.** El envío se hizo a ciegas (1 dic 09:52) y su puntaje público se confirmó en la revisión del 2 de diciembre a las 13:29 CST.

---

## 3. Matriz de evolución

| Transición | Eje que cambió | Lo que NO cambió | Δ pública | Δ privada | Lectura |
|---|---|---|---|---|---|
| v0.8 → v0.9 | **Instrucción** (reescritura completa: IMPLEMENT-AND-VERIFY → OBSERVE → REPRODUCE → EDIT → VERIFY → SUBMIT) | Modelo 12B, herramientas, generación, evaluación | +0.02 | 0.00 | Dentro del rango de variabilidad de referencia (evidencia externa); mejora pequeña, no concluyente |
| v0.9 → v1.0 | **Modelo** (12B → 31B QAT) | Instrucción byte-idéntica, herramientas, generación, evaluación | **+0.09** | **+0.10** | Único cambio que supera el umbral de referencia de ±2 tareas (evidencia externa) |
| v1.0 → v1.1 | **Instrucción** (párrafo RED-GREEN HANDOFF añadido) | Modelo 31B, herramientas, generación, evaluación | −0.04 | −0.03 | Dentro del rango de variabilidad de referencia (evidencia externa); sin mejora ni empeoramiento demostrables |
| v1.1 → v1.2 | **Presupuesto de generación** (`thinking_budget` 1024 → 2048, `max_output_tokens` 2048 → 4096) | Instrucción, modelo, herramientas, evaluación | 0.00 | 0.00 | Sin mejora observada |

---

## 4. Configuración constante en las 5 versiones

Verificada en los `agent.yaml` y `eval_config.yaml` auditados (v0.8–v1.1) y en el ZIP de v1.2:

| Parámetro | Valor (v0.8–v1.1) | v1.2 |
|---|---|---|
| Clase de agente | `LlmAgent` (Google ADK), nombre `argos_core`, `output_key: repair_summary` | Igual |
| Sub-agentes | Ninguno | Igual |
| Herramientas (5 de 9 del harness) | `run_command`, `edit_file`, `write_file`, `get_status`, `submit_patch` | Igual |
| Herramientas NO usadas | `read_file`, `get_code_neighbors`, `search_similar_code`, `get_code_subgraph` | Igual |
| Localización | Exclusivamente `grep`/`sed` vía `run_command` | Igual |
| `temperature` | 0.2 | Igual |
| `top_p` | 0.95 | Igual |
| `max_output_tokens` | 2048 | **4096** |
| `thinking_budget` | 1024 | **2048** |
| `include_thoughts` | true | Igual |
| `eval_config.yaml` | `max_tool_calls: 20`, `max_time_minutes: 5`, `max_turns: 50` (SHA-256 `0465aea7…`, byte-idéntico en las 5 versiones) | Igual |
| Dependencias del harness | `adk-submission` 0.2.13, `google-adk` 1.36.1, `google-genai` 2.11.0, `swegemma` 0.2.11, `adk-eval-core` 0.1.0, Python 3.12.13 | Igual |
| Contenido del ZIP | Exactamente `agent.yaml` + `eval_config.yaml` (sin código Python del agente) | Igual |

**Contexto de ejecución (harness):** 4× NVIDIA L4 con vLLM (`tensor_parallel_size=4`, `max_model_len=32768`): ventana efectiva **32K**, no los 256K nominales del modelo. Sandbox sin red (`network_mode=none`), 4 GiB RAM, 2 vCPUs. Presupuesto total **12 horas** para ~120 tareas (~58 públicas, ~58 privadas), ~6 min/tarea en secuencia. Con 20 llamadas y 5 min por tarea, el peor caso secuencial (120 × 5 min = 10 h) cabe dentro del límite con margen.

---

## 5. La selección final

El 2 de diciembre de 2026, con los 5 envíos ya puntuados (v1.0 0.17, v1.1 0.13, v1.2 0.13, v0.9 0.08, v0.8 0.06), el autor instruyó a las 14:47 CST seleccionar manualmente **v1.0 y v1.1** como las 2 Final Submissions.

**Criterio aplicado por el autor:**

- v1.0: mejor resultado (0.17).
- v1.1: segunda por empate con v1.2 (ambas 0.13) y **prioridad temporal** (enviada el 27 de noviembre, antes que v1.2 el 1 de diciembre; la regla oficial de desempate §7b también favorece al envío que entró primero).
- v1.2 quedó fuera: dio información experimental útil, pero no mejoró el resultado.

**Verificación:** selección confirmada en Kaggle el 2 de diciembre a las 14:48 CST — **2 de 2**, exactamente v1.0 y v1.1. Revisión final el mismo día a las 16:57 CST: los 5 puntajes confirmados y la selección 2/2 intacta. Comprobante guardado en `files/confirmacion-seleccion-final.pdf` (captura de la página de envíos de Kaggle).

**Nota sobre el envío de v1.2 en Kaggle:** la página de envíos no lleva etiqueta "v1.2" y su descripción está vacía; se identifica por fecha y hora exactas (1 de diciembre, 09:52:54 CST).

---

## 6. Sobre el ruido de medición

- La mitad pública tiene ~58 tareas; cada tarea pública vale ~0.017 de public score (valor aritmético, no cifra oficial; la Data tab solo dice "about 120 tasks, evenly divided").
- La diferencia v1.0 (0.17) vs v1.1 (0.13), 0.04, equivale a 2–3 tareas públicas y es del mismo orden que la variabilidad documentada por otros participantes (evidencia externa, no medición propia de ARGOS): un mismo archivo sin cambios puntuó 0.12 y luego 0.17 en mediciones de participantes (ResearchForge, reenvío byte por byte), y diferencias de 0.03–0.05 entre dos envíos no distinguen un diseño de otro (fuentes en `INFORME-INVESTIGACION-COMPARATIVA-v12.md`). El ruido propio de ARGOS no fue medido: ninguna configuración se repitió.
- **Consecuencia:** no se puede afirmar que v1.1 sea peor que v1.0. Tampoco se puede afirmar que el salto v0.9 → v1.0 fuera enteramente mérito del cambio de modelo: es el cambio asociado al mayor incremento observado, y es el único que supera el umbral de referencia de ±2 tareas derivado de esa variabilidad externa, pero con **una sola evaluación por configuración** no hay demostración causal.

---

## Fuentes

- `files/INFORME-INVESTIGACION-ARGOS-v1.2.md` — auditoría de v0.8–v1.1 y recomendación de v1.2 (29 nov 2026).
- `files/INFORME-reglas-evaluacion-v1.2.md` — reglas oficiales y evaluación (29 nov 2026).
- `files/INFORME-INVESTIGACION-COMPARATIVA-v12.md` — experiencias de otros participantes (ruido, thinking, localización).
- `files/investigacion-gemma-4-31b.md` — capacidades y limitaciones de Gemma 4 31B.
- Archivos de auditoría locales (privados) — `agent.yaml` y `eval_config.yaml` exactos de v0.8, v0.9, v1.0 y v1.1.
- `files/submission.zip` (v1.1) y `files/ARGOS_v12_submission.zip` (v1.2) — ZIP conservados localmente.
- `files/confirmacion-seleccion-final.pdf` — captura de la selección final 2/2 (2 dic 2026).
- Verificación en vivo en Kaggle, sesión jafs696, 4 dic 2026, 17:55 CST — puntajes privados de todos los envíos y resultado final.
- Detalle completo de hashes, enlaces y procedencia en `docs/evidence/EVIDENCE.md`.
