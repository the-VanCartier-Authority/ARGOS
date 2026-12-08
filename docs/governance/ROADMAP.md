# Hoja de ruta y trabajo futuro de ARGOS

**Competición:** Kaggle Google Gemma 4 Developer Agent Competition (`gemma-4-developer-agent`) — **cerrada** el miércoles 2 de diciembre de 2026, 17:59 CST. Ganadores anunciados el 4 de diciembre de 2026.
**Autor:** José Antonio Flores Solano — usuario Kaggle **jafs696**
**Fecha de este documento:** 4 de diciembre de 2026
**Método:** solo lectura. Síntesis de las limitaciones documentadas en la auditoría (29 nov 2026), en el informe de participación (4 dic 2026) y en esta fase documental. Nada ejecutado, ningún repositorio modificado.

> **Naturaleza de este documento:** trabajo **pendiente**, no afirmaciones. Cada punto es algo que **falta** para una futura versión o para poder afirmar algo con confianza. Nada de lo aquí listado se ha hecho ni se ha medido. La competición está cerrada; este trabajo futuro es para una futura versión de ARGOS fuera de la competición (p. ej. sobre el set de desarrollo público de 129 tareas: fastapi, rich, requests, httpx) o para una eventual nueva edición, y requiere decisión expresa del autor antes de empezar.
>
> **Resultado final que cierra esta participación:** privado 0.13 (puesto 4,005 de 7,142), público mejor 0.17 (puesto 3,402). Sin premio. Objetivo declarado del autor desde el primer día: **aprender, no buscar un lugar**.

---

## 1. Limitaciones que deja esta participación

| # | Limitación | Consecuencia |
|---|---|---|
| L1 | **Sin trayectorias reales del agente.** Los preflights son solo CPU, sin llamadas al modelo sobre tareas reales. | No se puede reconstruir en qué paso pierde cada tarea (localización, edición, verificación o presupuesto). Es la mayor laguna de evidencia. |
| L2 | **Una sola evaluación por configuración.** Ninguna configuración se repitió. | La variabilidad entre ejecuciones de ARGOS no está medida; ninguna diferencia de puntaje es una demostración causal. |
| L3 | **Sin telemetría por tarea.** Sin tiempo de ejecución, llamadas consumidas ni tokens de thinking por tarea. | No se puede comprobar si alguna tarea se quedó sin tiempo o sin llamadas, ni cuánto thinking usó realmente el modelo. |
| L4 | **Localización no medida en ARGOS.** Solo `grep`/`sed`; Hit@5 32,5% medido por otros participantes, no en ARGOS. | No se sabe si la localización fue el cuello de botella de ARGOS ni en qué proporción. |
| L5 | **Sin verificación independiente del parche.** La auto-refinación con el mismo modelo no detecta errores de su propia interpretación. | No se sabe cuántos parches fallaron por una interpretación errónea que una revisión independiente habría detectado. |
| L6 | **Test de reproducción no congelado.** Nada impide que el agente debilite el check para que pase. | No se sabe si algún GREEN fue un check debilitado en lugar de un arreglo real. |
| L7 | **Hashes de ZIP de v0.8, v0.9 y v1.0 no re-verificables.** Los ZIP no se conservan localmente. | La cadena de evidencia de esas tres versiones depende de la auditoría del 29 nov 2026. |
| L8 | **README de GitHub no corresponde al agente enviado.** Describe grafos, recuperación semántica y depuración automatizada que ARGOS no tiene. | Riesgo de presentar públicamente capacidades que el agente enviado no tiene. Requiere corrección antes de cualquier publicación. |
| L9 | **Descripción de `agent.yaml` desactualizada** en v1.0, v1.1 y v1.2 (sigue diciendo "ARGOS v0.9"). | No afecta la puntuación, pero indica cambios sin revisión del manifiesto completo. |
| L10 | **Sin evidencia con Gemma 4 31B QAT para las estrategias de referencia.** Los números del estado del arte son de modelos frontera. | Toda transferencia a ARGOS es hipótesis pendiente de validación. |

---

## 2. Trabajo futuro (pendiente, no iniciado)

### 2.1 Medir el ruido con repeticiones

- **Qué falta:** repetir una misma configuración varias veces (mínimo 2–3 repeticiones) sobre el mismo conjunto de tareas y medir la dispersión de puntajes.
- **Por qué:** es la única forma de medir la variabilidad entre ejecuciones de ARGOS. Sin esto, ninguna diferencia de 0.02–0.05 puede atribuirse a un cambio de diseño.
- **Cómo (fuera de la competición):** ejecutar el harness localmente sobre el set de desarrollo público (129 tareas) con la configuración de v1.0, repetida 3 veces, y registrar la dispersión.
- **Dependencias:** un entorno local que replique el harness (réplica local documentada por participantes, p. ej. area256) y GPU para servir el 31B QAT (4× L4 en la competición; equivalente local por definir).
- **Estado:** pendiente. No iniciado.

### 2.2 Trayectorias y telemetría

- **Qué falta:** registrar, para cada tarea, la secuencia completa de llamadas a herramientas (con argumentos y salidas), los archivos editados, las pruebas ejecutadas, el tiempo por llamada y por tarea, las llamadas consumidas y los tokens de thinking usados.
- **Por qué:** sin trayectorias no se puede reconstruir en qué paso pierde cada tarea. Es la mayor laguna de evidencia (L1) y el prerrequisito de casi todo lo demás: medir la localización, detectar checks debilitados, comprobar si alguna tarea se quedó sin tiempo.
- **Cómo:** instrumentar el harness local (o un wrapper de registro) para guardar cada trayectoria en un formato auditable, sin modificar el agente.
- **Estado:** pendiente. No iniciado.

### 2.3 Localización

- **Qué falta:** medir la localización de ARGOS (Hit@k por tarea: ¿el archivo editado es el correcto?) y probar mejoras con un solo cambio cada vez:
  1. Tope de exploración con hipótesis de causa raíz explícita (archivo + función + mecanismo) antes de la primera edición; primera edición obligatoria antes de la llamada ~8.
  2. Usar el 31B como re-ranker de candidatos de localización (evidencia externa: el estudio citado sube los issues sin ancla de 8,9% a 46,4%).
  3. Localización determinista con grep/BM25 como primera llamada (matiz: un estudio externo midió buena localización con este mecanismo pero sin aumento de soluciones, 19 vs 22–23; evidencia externa débil).
- **Por qué:** la localización constituye un cuello de botella potencial respaldado por evidencia externa de otros participantes (Hit@5 32,5%; issues sin ancla léxica 10,7%); no fue medida directamente en ARGOS. ARGOS localiza solo con `grep`/`sed`.
- **Advertencia:** los grafos de código como primer paso están descartados con evidencia externa (File Hit@5 grafo 29,5% vs BM25 65,1% en un estudio de otro participante); no reabrir sin evidencia nueva.
- **Estado:** pendiente. No iniciado. Requiere antes 2.2 (trayectorias) para medir la línea base.

### 2.4 Verificación independiente del parche

- **Qué falta:** un segundo pase que compare el parche contra la hipótesis de causa raíz antes de `submit_patch`, independiente del pase que generó el parche (hipótesis H6, no aceptada para v1.2 por viabilidad: el sub-agente consume del mismo presupuesto de 20 llamadas / 5 min).
- **Por qué:** la verificación independiente (RETRACE, +7,0 pp en SWE-bench — evidencia externa, no medida en ARGOS) superó en ese estudio a la auto-refinación con el mismo modelo, que no detecta errores de su propia interpretación. SpecRover reporta +50% relativo con análisis de causa raíz (evidencia externa, SWE-bench).
- **Cómo (fuera de la competición):** sin el límite de 20 llamadas, un segundo agente con la misma variante 31B (regla: un solo modelo base por envío) revisa el diff contra la hipótesis; solo se envía si la revisión pasa.
- **Estado:** pendiente. No iniciado. Requiere antes 2.2 para medir cuántos parches fallan por interpretación errónea.

### 2.5 Congelar el test de reproducción

- **Qué falta:** que el script de reproducción viva en `/tmp`, no pueda editarse, y que `submit_patch` exija el MISMO check en verde más una regresión (hipótesis H2, aceptada como candidata secundaria para v1.2, no enviada).
- **Por qué:** v1.1 exige RED→GREEN, pero nada impide que el agente debilite el check para que pase. El test congelado funciona como especificación ejecutable y como guarda contra el autoengaño.
- **Coste:** solo instrucción; riesgo: más llamadas por tarea (el check se ejecuta 2 veces como mínimo) dentro del presupuesto de 20.
- **Estado:** pendiente. No iniciado. Requiere antes 2.2 para medir si algún GREEN fue un check debilitado.

### 2.6 Poda de hunks por reversión + re-test

- **Qué falta:** tras una edición, revertir cada hunk y re-ejecutar reproducción + regresión; descartar lo que no hace falta (hipótesis H4, aceptada con reserva de presupuesto para v1.2, no enviada).
- **Por qué:** los parches de agentes tienen +121% cambios totales frente a desarrolladores (RECAP — evidencia externa); DRA (Microsoft, 7.660 trayectorias — evidencia externa) muestra que podar con solo tests visibles deja 89% de los parches podados resolviendo.
- **Coste:** bajo en inferencia (solo git + `run_command`), pero cada reversión + re-test cuesta 2 llamadas del presupuesto de 20.
- **Estado:** pendiente. No iniciado.

### 2.7 Edición temprana obligatoria y límite de iteraciones improductivas

- **Qué falta:** primera edición obligatoria antes de la llamada ~8; límite de iteraciones improductivas; reservar ejecución para verificación tardía (las ejecuciones tardías rinden más que las tempranas en SWE-bench (evidencia externa): ablación ACI de SWE-agent +10,7 pp; RETRACE +7,0 pp).
- **Por qué:** más de una cuarta parte de los intentos producen un parche vacío antes de que el modelo haya tenido ocasión de equivocarse; las ediciones tardías resuelven menos.
- **Matiz:** v0.9/v1.0 ya tienen fases fijas, tope de 4 inspecciones y edición temprana como objetivo (llamadas 4–6); el valor marginal de endurecerlo es bajo y en gran parte ya existe.
- **Estado:** pendiente. No iniciado.

### 2.8 Selección determinista entre 2–3 candidatos

- **Qué falta:** generar 2–3 parches candidatos y elegir por regla determinista (menos regresiones → pasa reproducción → voto mayoritario). Hipótesis H5, no aceptada para v1.2 por viabilidad (2–3× llamadas al modelo por tarea; no cabe en 20 llamadas / 5 min).
- **Por qué:** en SWE-bench Lite (evidencia externa), el techo de Agentless con todos los muestreos fue 123/300 (41%) frente a 82 seleccionados: la selección es una palanca tan grande como la generación.
- **Estado:** pendiente. No iniciado. Solo viable fuera del presupuesto de la competición o con un rediseño del flujo.

### 2.9 Correcciones documentales antes de cualquier publicación

- **Qué falta (sin código, solo documentación):**
  1. Corregir el README del repositorio ARGOS en GitHub: describe "code graphs, semantic retrieval, automated debugging, and patch validation" que el agente enviado **no tiene**. Debe describir lo que ARGOS realmente hace (un `LlmAgent`, 5 herramientas, localización con `grep`/`sed`, reproducción antes de editar).
  2. Actualizar el campo `description` de `agent.yaml` (dice "ARGOS v0.9" en v1.0–v1.2).
  3. Conservar localmente los ZIP de envío de futuras versiones (v0.8–v1.0 no se conservan; sus hashes dependen de la auditoría del 29 nov).
  4. Aprobar el informe de participación (21 páginas, borrador) antes de publicar nada en GitHub: la publicación requiere aprobación expresa del autor.
- **Estado:** pendiente. No iniciado. Requiere decisión expresa del autor; **nada se publica sin su aprobación**.

---

## 3. Lo que NO se hará (decisiones cerradas con evidencia)

| Opción | Motivo |
|---|---|
| Multi-agente (analizador + programador) | Evidencia externa: sin ganancia medible (+1/129, dentro del rango de variabilidad de referencia); leaderboard 0.05–0.13 vs 0.12–0.20 single-agent. |
| Herramientas de grafos como primer paso | Evidencia externa: File Hit@5 grafo 29,5% vs BM25 65,1% (estudio de otro participante). |
| Ajustar temperatura / top-p | Evidencia externa: dentro del rango de variabilidad de referencia. |
| LoRA de uso de herramientas | Evidencia externa: sin tasa de resolución medida. |
| Cambiar o mezclar modelos | Prohibido por las reglas. |
| Combinar varios cambios en un solo envío | Evidencia externa: fusionar reglas validadas por separado perdió 7 tareas netas en un estudio citado. |
| Fine-tuning con trayectorias de Claude/GPT | Zona gris sin pronunciamiento oficial; riesgo de descalificación por "práctica desleal". |

---

## 4. Orden sugerido (si el autor decide continuar)

1. **Correcciones documentales (2.9):** sin coste, sin riesgo, prerrequisito de cualquier publicación.
2. **Trayectorias y telemetría (2.2):** prerrequisito de casi todo lo demás; sin esto no se puede medir nada.
3. **Medir el ruido con repeticiones (2.1):** con trayectorias y repeticiones, cada cambio futuro se podrá atribuir (o no) con confianza.
4. **Localización (2.3):** la candidata con mayor respaldo externo como cuello de botella; medir la línea base primero.
5. **Congelar el test de reproducción (2.5) y poda de hunks (2.6):** coste bajo, un cambio cada vez.
6. **Verificación independiente (2.4) y selección entre candidatos (2.8):** coste medio-alto; solo tras medir la línea base.
7. **Edición temprana / límite de iteraciones (2.7):** valor marginal bajo; último.

**Regla de trabajo para cualquier versión futura:** un solo cambio por versión, con mecanismo declarado, medición antes y después, y auditoría de qué cambió realmente (como se hizo en v0.8–v1.2). Evidencia antes de modificar.

---

## Fuentes

- `files/INFORME-INVESTIGACION-ARGOS-v1.2.md` — hipótesis H1–H6, oportunidades de mejora, análisis de riesgos (29 nov 2026).
- `files/INFORME-INVESTIGACION-COMPARATIVA-v12.md` — ruido, thinking, localización, multi-agente, grafos.
- `files/INFORME-estado-del-arte-agentes-v1.2.md` — Agentless, SpecRover, SHERLOC, CuraLoc, DRA, RETRACE, RECAP.
- `files/investigacion-gemma-4-31b.md` — capacidades y limitaciones de Gemma 4 31B.
- `files/INFORME-reglas-evaluacion-v1.2.md` — reglas oficiales y riesgos.
- Verificación en vivo en Kaggle, sesión jafs696, 4 dic 2026, 17:55 CST — resultado final.
- Documentos de esta fase: `docs/experiments/VERSION-HISTORY.md`, `docs/experiments/EXPERIMENT-LOG.md`, `docs/experiments/FINDINGS.md`, `docs/evidence/EVIDENCE.md`, `docs/governance/DECISIONS.md`.
