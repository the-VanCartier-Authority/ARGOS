# Evidencia de ARGOS

**Competición:** Kaggle Google Gemma 4 Developer Agent Competition (`gemma-4-developer-agent`)
**Autor:** José Antonio Flores Solano — usuario Kaggle **jafs696**
**Fecha de este documento:** 4 de diciembre de 2026
**Método:** solo lectura. Hashes SHA-256 recalculados localmente el 4 de diciembre de 2026 con `sha256sum` sobre los archivos conservados. Nada ejecutado, ningún repositorio modificado, sin envíos nuevos.

> **Convenciones de este documento:**
> - **Verificado hoy (4 dic 2026):** hash recalculado localmente en esta sesión contra el archivo conservado.
> - **Procedente de la auditoría del 29 nov 2026:** hash tomado de `INFORME-INVESTIGACION-ARGOS-v1.2.md`; el ZIP original no se conserva localmente y el hash **no fue re-verificado hoy**.
> - Las rutas de archivos locales son **relativas a la raíz del proyecto** `argos-gemma-4-competition-submission/` (no rutas absolutas del sistema), para que el documento sea portable.
> - No se reproduce aquí ningún secreto, credencial, correo personal, NSS, CURP ni token. No apareció ninguno en las fuentes revisadas.

---

## 1. Hashes SHA-256 de los ZIP de envío

| Versión | Archivo local | Tamaño (bytes) | SHA-256 | Estado de verificación |
|---|---|---|---|---|
| v0.8 | — (ZIP no conservado localmente) | No verificado | `a060a2460f56a39b1f2473c255c82c003d87f334e0d6627c913d6f932833ad51` | Procedente de la auditoría del 29 nov 2026; **no re-verificado hoy** |
| v0.9 | — (ZIP no conservado localmente) | No verificado | `4a5f116d9778f9c9e17530959dee1d898c79239a437320e143a175d83c0803ae` | Procedente de la auditoría del 29 nov 2026; **no re-verificado hoy** |
| v1.0 | — (ZIP no conservado localmente) | No verificado | `42d91c4d5c3efddb8bc30b89e8a1f01baab9357fdca3866303789c2ddba9d3bd` | Procedente de la auditoría del 29 nov 2026; **no re-verificado hoy**. Nota: la primera transcripción de este hash en la auditoría fue errónea (`42d91c4df13c…`) y se corrigió por relectura del manifiesto; el valor correcto es el de esta tabla. |
| v1.1 | `files/submission.zip` | 2,271 | `15036efca9b3d741a44ca3c286b089fd1a1f75302f4c4286e3fd9bc15a580fbb` | **Verificado hoy** (4 dic 2026, `sha256sum`) |
| v1.2 | `files/ARGOS_v12_submission.zip` | 2,272 | `24bdfb987b30ad089df3b0fe2b69ef77fbdaf33ea7f8d9b7252389f85c642288` | **Verificado hoy** (4 dic 2026, `sha256sum`) |
| v1.2 (copia de subida) | `files/v12-upload/submission.zip` | 2,272 | `24bdfb987b30ad089df3b0fe2b69ef77fbdaf33ea7f8d9b7252389f85c642288` | **Verificado hoy** (4 dic 2026, `sha256sum`); idéntico al ZIP de v1.2 — es la misma copia |

Contenido de cada ZIP: exactamente `agent.yaml` + `eval_config.yaml`. Sin código Python del agente en el envío.

## 2. Hashes SHA-256 de los archivos de configuración auditados

Extraídos de los ZIP de envío y conservados en archivos de auditoría locales (privados). Recalculados hoy (4 dic 2026) con `sha256sum`; todos coinciden con los valores de referencia.

| Archivo | SHA-256 | Estado |
|---|---|---|
| `v08-agent.yaml` | `065578c1242767938ddee3df1d50e5eab1363d323ef62b9b3651befb00d39c8f` | Verificado hoy |
| `v09-agent.yaml` | `ea2eab19008bdf7914aef4d45bd8af6f3640aabe060918da5f17d47cd27f7abb` | Verificado hoy |
| `v10-agent.yaml` | `b40bcaf4dfa2482d8c047fc5e17fc83e950efca994744ad0390047aa89255c23` | Verificado hoy |
| `v11-agent.yaml` | `51d7634a9bde30df7e909424e111123b5035e74533f0f1e60616890eb8fca731` | Verificado hoy |
| `v08-eval_config.yaml` | `0465aea7eded549e607c06206f47d71da38cf8a0cc6ea767761b29c4e5606ad0` | Verificado hoy |
| `v09-eval_config.yaml` | `0465aea7eded549e607c06206f47d71da38cf8a0cc6ea767761b29c4e5606ad0` | Verificado hoy |
| `v10-eval_config.yaml` | `0465aea7eded549e607c06206f47d71da38cf8a0cc6ea767761b29c4e5606ad0` | Verificado hoy |
| `v11-eval_config.yaml` | `0465aea7eded549e607c06206f47d71da38cf8a0cc6ea767761b29c4e5606ad0` | Verificado hoy |

**Conclusión:** `eval_config.yaml` es **byte-idéntico en las 4 versiones auditadas** (`max_tool_calls: 20`, `max_time_minutes: 5`, `max_turns: 50`). El `eval_config.yaml` extraído del ZIP de v1.2 tiene el mismo SHA-256 (`0465aea7…`), por lo que es byte-idéntico en las **5 versiones**.

### agent.yaml de v1.2 (extraído del ZIP, verificado hoy)

| Archivo | SHA-256 | Estado |
|---|---|---|
| `agent.yaml` extraído de `files/ARGOS_v12_submission.zip` | `a011260c15d7df7ed8163917a759bcdfec41503f28f0ec2c82c66987e1382ace` | Verificado hoy (4 dic 2026). Hash nuevo: no constaba en ninguna fuente anterior. |

**Diferencia verificada por `diff` entre el `agent.yaml` de v1.1 y el de v1.2:** exactamente dos líneas — `max_output_tokens: 2048` → `4096` y `thinking_budget: 1024` → `2048`. Todo lo demás es idéntico.

### Diferencias verificadas por `diff` entre versiones consecutivas (v0.8–v1.1)

- **v0.8 → v0.9:** reescritura completa de la instrucción (y de la descripción: "ARGOS v0.7…" → "ARGOS v0.9…"). Modelo, herramientas, generación y evaluación sin cambios.
- **v0.9 → v1.0:** un solo cambio en todo `agent.yaml`: `model: gemma-4-12b-it-qat-w4a16-ct` → `gemma-4-31b-it-qat-w4a16-ct`. Instrucción byte-idéntica.
- **v1.0 → v1.1:** un solo cambio: se añadió el párrafo RED-GREEN HANDOFF al final de la instrucción. Todo lo demás idéntico.

---

## 3. Puntajes verificados en Kaggle (fuente primaria)

Verificados en vivo en la página de envíos de Kaggle el **4 de diciembre de 2026, 17:55 CST**, con la sesión del usuario (jafs696). Los puntajes privados de **todos** los envíos son visibles en la página de submissions de Kaggle.

| Versión | Fecha de envío (GMT-0600) | Público | Privado | Selección final |
|---|---|---|---|---|
| v0.8 | 15 nov 2026, 19:55 | 0.06 | 0.03 | No |
| v0.9 | 18 nov 2026, 14:39 | 0.08 | 0.03 | No |
| v1.0 | 21 nov 2026, 16:24 | 0.17 | 0.13 | **Sí** |
| v1.1 | 27 nov 2026, 14:08:28 | 0.13 | 0.10 | **Sí** |
| v1.2 | 1 dic 2026, 09:52:54 | 0.13 | 0.10 | No |

**Resultado final (leaderboard privado definitivo):** puesto **4,005 de 7,142** equipos, **0.13** (mejor privada entre las dos finales: v1.0). Leaderboard público: puesto **3,402**, mejor pública 0.17. Top 3 privados: 0.22, 0.21, 0.21. **Sin premio.** La página del leaderboard indica: *"This competition has completed. This leaderboard reflects the final standings."*

**Participación (página Overview, consultada el 4 dic 2026):** 18,847 participantes inscritos; 7,142 equipos en el leaderboard; 71,720 envíos totales.

**Selección final:** verificada el 2 de diciembre de 2026, 14:48 CST — **2 de 2** (v1.0 + v1.1). Revisión final el mismo día a las 16:57 CST: selección intacta. Comprobante: `files/confirmacion-seleccion-final.pdf`.

**Ganadores anunciados:** 4 de diciembre de 2026, 14:31 CST (correo de Kaggle "Competition winners announced").

**Nota sobre la cita de esta fuente:** la cita original incluía el identificador de correo y la dirección de correo del participante; ambos datos fueron retirados del paquete público en la segunda revisión. La cita original con los valores se conserva únicamente en el archivo privado (el informe original, conservado fuera del paquete entregable). El paquete público usa la referencia genérica a la comunicación oficial de Kaggle al participante.

---

## 4. Enlaces a Kaggle

| Recurso | Enlace |
|---|---|
| Leaderboard (privado por defecto) | https://www.kaggle.com/competitions/gemma-4-developer-agent/leaderboard |
| Leaderboard público | https://www.kaggle.com/competitions/gemma-4-developer-agent/leaderboard?tab=public |
| Envíos (cuenta jafs696) | https://www.kaggle.com/competitions/gemma-4-developer-agent/submissions |
| Overview / premios | https://www.kaggle.com/competitions/gemma-4-developer-agent |
| Reglas fundacionales | https://www.kaggle.com/competitions/gemma-4-developer-agent/rules |
| Data tab (tareas, pipeline de verificación) | https://www.kaggle.com/competitions/gemma-4-developer-agent/data |
| Notebook v0.8 | https://www.kaggle.com/code/jafs696/argos-gemma4-official-submission-20261115 |
| Notebook v0.9 | https://www.kaggle.com/code/jafs696/argos-v09-cpu-preflight-20261118 |
| Notebook v1.0 | https://www.kaggle.com/code/jafs696/argos-v10-31b-cpu-preflight-20261121 |
| Notebook v1.1 | https://www.kaggle.com/code/jafs696/argos-v11-red-green-cpu-preflight-20261124 |

**Nota:** los notebooks de envío (v0.8–v1.1) son **privados** en la cuenta jafs696. v1.2 no tiene notebook: se construyó a partir del ZIP de v1.1 cambiando solo dos líneas de `agent.yaml`.

---

## 5. Archivos locales de evidencia (rutas relativas al proyecto)

| Archivo | Contenido |
|---|---|
| `files/INFORME-INVESTIGACION-ARGOS-v1.2.md` | Informe de investigación y auditoría de v0.8–v1.1 (29 nov 2026) |
| `files/INFORME-INVESTIGACION-COMPARATIVA-v12.md` | Experiencias de otros participantes: ruido, thinking, localización, multi-agente, grafos |
| `files/INFORME-estado-del-arte-agentes-v1.2.md` | Estado del arte de agentes de programación (SWE-bench, SWE-agent, OpenHands, Agentless) |
| `files/INFORME-reglas-evaluacion-v1.2.md` | Reglas oficiales y evaluación de la competición |
| `files/investigacion-gemma-4-31b.md` | Capacidades y limitaciones de Gemma 4 31B QAT |
| `files/INVESTIGACION-ARGOS-v1.2-brief.md` | Brief de investigación entregado por el autor (29 nov 2026) |
| `files/submission.zip` | ZIP de v1.1 (2,271 bytes), hash verificado hoy |
| `files/ARGOS_v12_submission.zip` | ZIP de v1.2 (2,272 bytes), hash verificado hoy |
| `files/v12-upload/submission.zip` | Copia de subida de v1.2 (2,272 bytes), mismo hash que el ZIP de v1.2 |
| `files/confirmacion-seleccion-final.pdf` | Captura de la página de envíos de Kaggle: selección 2/2, puntajes públicos 0.17 y 0.13 (2 dic 2026) |
| `files/argos-v11-in2.py` | Transcripción de la celda In[2] del notebook v1.1 |
| Archivos de auditoría locales (privados) | `agent.yaml` y `eval_config.yaml` exactos de v0.8, v0.9, v1.0 y v1.1 |
| `docs/competition/FINAL-REPORT-DRAFT-ORIGINAL.md` | Borrador original del informe final de participación (en `preparation/`) |

**GitHub (solo lectura, sin modificaciones):** repositorio del agente https://github.com/the-VanCartier-Authority/ARGOS — contiene solo README, LICENSE (Apache 2.0 completo), `.gitignore` y `.github`; **no contiene el código del agente**.

---

## 6. Datos AUSENTES o no verificados

Lo siguiente **no existe** en las fuentes consultadas o **no pudo verificarse**. Se lista como ausente; no se reconstruyó ni se inventó ningún dato para cubrirlo.

1. **Trayectorias reales del agente en la competición.** Los preflights (v0.8–v1.1) son solo CPU (`gpu: false`, `inference: false`), sin llamadas al modelo sobre tareas reales (salvo el fixture sintético de v1.1: 4 llamadas a herramientas, 0 llamadas al modelo). No hay llamadas a herramientas, archivos editados, pruebas ejecutadas ni errores de ejecución real que auditar. **No se puede reconstruir en qué paso pierde cada tarea** (localización, edición, verificación o presupuesto). Es la mayor laguna de evidencia.
2. **Telemetría por tarea.** No hay datos de tiempo de ejecución por tarea, llamadas a herramientas consumidas por tarea, ni tokens de thinking usados. No se puede comprobar si alguna tarea se quedó sin tiempo o sin llamadas.
3. **Hashes SHA-256 de los ZIP de v0.8, v0.9 y v1.0 re-verificables.** Los ZIP no se conservan localmente. Los hashes de la §1 proceden de la auditoría del 29 nov 2026 y no fueron re-verificados hoy.
4. **Notebooks originales de envío (v0.8–v1.1).** Son privados en la cuenta Kaggle jafs696; no hay copia local de los notebooks, solo de los ZIP de salida y de la transcripción de la celda In[2] de v1.1 (`files/argos-v11-in2.py`).
5. **Hora exacta de envío de v0.8, v0.9 y v1.0 en las fuentes locales.** Las horas de la §3 (19:55, 14:39, 16:24) proceden de los datos verificados para esta fase; el informe de participación solo registraba la fecha para esas tres versiones.
6. **Número exacto de tareas de la mitad pública del test set.** ~58 según el informe de investigación del 31-oct-2026; la Data tab oficial solo dice "about 120 tasks, evenly divided". El valor ~0.017 por tarea es aritmética, no cifra oficial.
7. **Consecuencia exacta de exceder las 12 horas de ejecución.** Los participantes reportan que todo el envío falla; el overview oficial no la establece. No diseñar ninguna conclusión asumiendo ni lo uno ni lo otro.
8. **Techo público de la competición.** Discrepancia sin resolver en las fuentes (0.24 frente a 0.29 según la fuente citada en la investigación).
9. **Evidencia con Gemma 4 31B QAT para las estrategias de referencia.** No existe ningún estudio que evalúe las estrategias de SWE-bench con Gemma 4 31B QAT ni con la evaluación de la competición. Los números del estado del arte son de modelos frontera (GPT-4/4o, Claude).
10. **Lista exacta de extensiones de archivo permitidas dentro de `submission.zip`** y detalles de las páginas oficiales "Model Selection, Budget, and Harness Rules", "Evaluation" y "Upgraded Accelerators" (JS-heavy; recogidas vía resúmenes secundarios que coinciden entre sí y con `HARNESS_README.md`). Ver §9 de `files/INFORME-reglas-evaluacion-v1.2.md`.

---

## 7. Discrepancias encontradas entre fuentes

1. **Puntajes privados de v0.8, v0.9 y v1.2.** El informe de participación de 21 páginas (4 dic 2026, §4.1 y §10) los daba como "no disponibles" porque Kaggle solo mostraría el puntaje privado de los envíos seleccionados como finales. La verificación en vivo del 4 dic 2026, 17:55 CST, muestra que **los puntajes privados de todos los envíos SÍ son visibles** en la página de submissions: v0.8 0.03, v0.9 0.03, v1.2 0.10. La afirmación del informe quedó **superada**; los valores de este documento son los verificados en vivo.
2. **Hashes completos de los ZIP de v0.8, v0.9 y v1.0.** El informe de participación (§9–§10) decía que solo el prefijo `42d91c4d5c3e…` estaba disponible para v1.0 y nada para v0.8/v0.9. La auditoría del 29 nov 2026 sí registra los hashes completos de los tres; se usan aquí con su procedencia y su estado (no re-verificados hoy).
3. **README del repositorio ARGOS en GitHub.** Describe al agente como combinando "code graphs, semantic retrieval, automated debugging, and patch validation". Los envíos auditados **no usan ninguna herramienta de grafos** (`get_code_neighbors`, `search_similar_code`, `get_code_subgraph` ausentes) ni recuperación semántica, y localizan exclusivamente con `grep`/`sed` por `run_command`. La descripción del README **no corresponde al agente enviado**. No se modificó el README en esta fase (trabajo documental únicamente).
4. **Campo `description` de `agent.yaml` desactualizado.** v0.8 dice "ARGOS v0.7…"; v0.9, v1.0, v1.1 y v1.2 dicen "ARGOS v0.9: behavioral reproduction before further source exploration" (desactualizado en v1.0, v1.1 y v1.2). No afecta la puntuación.
5. **Envío de v1.2 sin etiqueta en Kaggle.** La página de envíos no muestra "v1.2" ni descripción; se identifica por fecha y hora exactas (1 de diciembre, 09:52:54 CST).
6. **Hora de la verificación final en Kaggle.** El informe de participación registra una verificación a las 17:14 CST; la verificación de los puntajes privados de todos los envíos se hizo a las **17:55 CST** del mismo día. Ambas son del 4 dic 2026, sesión jafs696; no hay contradicción de contenido.
7. **Primera transcripción errónea del hash de v1.0.** La auditoría del 29 nov registró primero `42d91c4df13c…` y lo corrigió por relectura del manifiesto a `42d91c4d5c3e…` (completo en la §1). Documentado aquí para que no se reutilice el valor erróneo.

---

## 8. Verificaciones realizadas para esta fase (4 de diciembre de 2026)

- `sha256sum` de `files/submission.zip` (v1.1) y `files/ARGOS_v12_submission.zip` (v1.2): coinciden con los registrados al enviar.
- `sha256sum` de `files/v12-upload/submission.zip`: idéntico al ZIP de v1.2.
- `sha256sum` de los 8 archivos de configuración auditados (archivos de auditoría locales, privados): coinciden con los valores de referencia; `eval_config.yaml` byte-idéntico en las 4 versiones.
- Extracción del ZIP de v1.2 y `sha256sum` de su `agent.yaml` (`a011260c…`) y su `eval_config.yaml` (`0465aea7…`, byte-idéntico al de v0.8–v1.1).
- `diff` entre `agent.yaml` de v1.1 y de v1.2: exactamente 2 líneas (`max_output_tokens`, `thinking_budget`).
- `diff` entre `agent.yaml` de v0.8/v0.9, v0.9/v1.0 y v1.0/v1.1: confirma los cambios exactos documentados en `docs/experiments/VERSION-HISTORY.md`.
- Puntajes privados de todos los envíos y resultado final verificados en vivo en Kaggle, sesión jafs696, 4 dic 2026, 17:55 CST.
- Revisión de las fuentes en busca de secretos, credenciales, correos personales, NSS, CURP o tokens: **ninguno encontrado ni reproducido**.
