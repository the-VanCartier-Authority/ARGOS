# Hallazgos de ARGOS

**Competición:** Kaggle Google Gemma 4 Developer Agent Competition (`gemma-4-developer-agent`)
**Autor:** José Antonio Flores Solano — usuario Kaggle **jafs696**
**Fecha de este documento:** 4 de diciembre de 2026
**Método:** solo lectura. Síntesis de la auditoría de v0.8–v1.1 (29 nov 2026), del resultado de v1.2 y de los puntajes finales verificados en Kaggle (4 dic 2026, 17:55 CST). Nada ejecutado, ningún repositorio modificado.

> **Regla de lectura:** este documento distingue entre **lo que se observó** (medición de ARGOS), **lo que se asocia** (un cambio y un cambio de puntaje ocurrieron juntos) y **lo que se respalda con investigación externa** (evidencia de otros equipos o de la literatura, no medida en ARGOS). **Ningún hallazgo de ARGOS es una demostración causal**: cada versión se evaluó una sola vez y la variabilidad entre ejecuciones no está medida.

---

## 1. Qué se aprendió

### 1.1 El cambio 12B → 31B estuvo asociado con el mayor incremento observado

- **Observación:** con la instrucción byte-idéntica, pasar de Gemma 4 12B a 31B QAT se asoció con un incremento público de 0.08 → 0.17 (+0.09, unas 5 tareas) y privado de 0.03 → 0.13 (+0.10). Es el **único cambio de ARGOS que supera el umbral de referencia de ±2 tareas públicas** derivado de la variabilidad documentada por otros participantes (evidencia externa; el ruido propio de ARGOS no fue medido).
- **Qué NO se puede afirmar:** que el modelo *causara* todo el incremento. Con una sola evaluación por configuración, parte del salto podría ser varianza de ejecución; no existe un reenvío idéntico de v0.9 ni de v1.0 que mida el ruido propio de ARGOS. La afirmación correcta es: **el cambio de modelo es la variable asociada al mayor incremento observado**, no una demostración causal.
- **Contexto externo (no medido en ARGOS):** el 31B sigue instrucciones por encima del 90% (IFEval 90,7% sin thinking, 94,6% con thinking, evaluación independiente) y programa bien en un turno (LiveCodeBench v6 71,4–80%), pero pierde ~19 puntos al encadenar llamadas a herramientas (BFCLv4: 85,0% un turno → 66,3% multi-turn). El modelo, en bruto, no parece ser el limitador principal; el limitador más probable es el bucle agentic (orquestación, localización, presupuesto).

### 1.2 Reproducir antes de editar no mostró mejora medida

- **Observación:** la reescritura completa de la instrucción (v0.9, +0.02 público, 0.00 privado) y el párrafo RED-GREEN estricto (v1.1, −0.04 público, −0.03 privado) se mueven dentro del rango de variabilidad de referencia (±2 tareas) derivado de mediciones de otros participantes (evidencia externa; el ruido propio de ARGOS no fue medido). No se puede concluir que esas estrategias sean mejores ni peores que editar tras una inspección breve.
- **Matiz externo:** la literatura es mixta. Agentless encontró que añadir tests de reproducción para selección de parches subió de 81 a 96/300 en Lite, pero la ventaja es de solo 4 problemas frente a un error estándar de ~8 (no estadísticamente sólida); el propio Agentless encontró que reproducir primero "puede no mejorar el rendimiento". Google BRT Agent reportó 30% más de bugs con arreglos plausibles al dar tests de reproducción. Ninguno de estos números es de Gemma 4 31B QAT ni de este harness.
- **Laguna:** sin trayectorias reales no se sabe si el agente reprodujo realmente antes de editar en las tareas resueltas, ni si debilitó algún check para que pasara. v1.1 exige RED→GREEN, pero nada en la configuración impide que el agente debilite el check.

### 1.3 v1.2 no mostró mejora observada — y eso no demuestra ausencia de efecto

- **Observación:** subir `thinking_budget` 1024 → 2048 y `max_output_tokens` 2048 → 4096 dejó los puntajes idénticos (público 0.13, privado 0.10). **No se observó mejora medible.**
- **Qué NO se puede afirmar:** que el thinking mayor *no tenga efecto*. Con ~58 tareas públicas y un rango de variabilidad de referencia de ±2 tareas (evidencia externa; el ruido propio de ARGOS no fue medido), un efecto real pequeño (1–2 tareas) sería indistinguible de cero con una sola evaluación. La conclusión honesta es **"sin mejora observada en este harness con un solo envío"**, no "sin efecto".
- **Contexto externo:** el thinking mejora IFEval ~+3,9 puntos y LiveCodeBench ~+2,9 puntos en benchmarks del propio modelo, y desactivarlo reduce a la mitad las tareas resueltas en una ablación controlada de un participante. Pero la ablación 2048 vs 4096 de otro participante dio 50 vs 48 tareas (dentro del rango de variabilidad de referencia; evidencia externa). ARGOS ya tenía thinking activado (1024, `include_thoughts: true`) desde v0.8, así que el efecto grande del thinking ya estaba capturado; v1.2 solo probó *más* thinking, no *tener* thinking.

### 1.4 Un solo agente con herramientas mínimas fue suficiente para el mejor resultado de ARGOS

- **Observación:** las 5 versiones usaron la misma arquitectura — un `LlmAgent` sin sub-agentes, 5 herramientas, localización con `grep`/`sed` — y el mejor resultado (v1.0, 0.17 público / 0.13 privado) se obtuvo con esa configuración mínima. Ninguna versión probó multi-agente ni herramientas de grafos.
- **Qué NO se puede afirmar:** que la arquitectura mínima sea óptima. No se probó ninguna alternativa en ARGOS; la decisión de no probarlas se respaldó en investigación externa (ver §2.3), no en resultados experimentales propios.

### 1.5 El presupuesto de tiempo fue un límite de configuración que condicionó el diseño, no una causa de fallo demostrada

- **Observación:** 12 horas totales para ~120 tareas (~6 min/tarea). ARGOS se mantuvo en configuración ajustada al presupuesto (20 llamadas, 5 min por tarea; peor caso secuencial 120 × 5 min = 10 h, dentro del límite con margen). Los 5 envíos puntuaron (ninguno falló por tiempo). No se demostró que el tiempo fuera el constraint dominante de los fallos observados: sin telemetría por tarea no se puede afirmar que alguna tarea se quedara sin tiempo.
- **Contexto externo:** otros participantes perdieron envíos enteros por exceder las 12 h (ResearchForge: 5 de 7 envíos sin puntuar por tiempo). La consecuencia exacta de exceder las 12 h no está establecida en el overview oficial (los participantes reportan que todo el envío falla; Kaggle Staff dijo que se estaba reconsiderando puntuar las tareas sin terminar como 0). Es un dato de configuración y de riesgo, no una causa de fallo demostrada en ARGOS.

### 1.6 Medir antes de modificar funcionó como método

- **Observación:** cada envío llevó un solo cambio con un mecanismo declarado, y la auditoría verificó qué cambió realmente entre versiones. Esa disciplina evitó atribuir a la instrucción cambios que eran del modelo (v0.9 → v1.0) y dejó documentadas las discrepancias (descripción de `agent.yaml` desactualizada en v1.0/v1.1; README de GitHub que describe capacidades que el agente enviado no tiene).
- **Lección de proceso:** la diferencia entre lo que se cree que cambió y lo que cambió de hecho se documentó en cada paso. Es la práctica que permitió afirmar con confianza qué variable se asoció a cada resultado.

---

## 2. Qué NO se pudo demostrar

### 2.1 Localización como cuello de botella: potencial, respaldado por evidencia externa, NO medido directamente en ARGOS

- **Evidencia externa:** un estudio de un participante (114 tareas, 31B QAT) midió fusión de señales Hit@5 de **32,5%**; los issues sin ancla léxica apenas **10,7%**. Usar el 31B como re-ranker sube los issues sin ancla de 8,9% a 46,4%. SHERLOC midió que los agentes gastan 18,5 turnos (48%) localizando antes del primer parche. Un estudio factorial encontró que el archivo es el factor dominante (15–17×) y que ~6–10 archivos es el óptimo.
- **En ARGOS:** no hay trayectorias reales, por lo que **no se midió** en qué paso pierde cada tarea. No se puede afirmar que la localización fuera el cuello de botella de ARGOS; solo que es el cuello de botella **medido dentro de la competición por otros participantes** y que ARGOS localiza exclusivamente con `grep`/`sed`, sin herramientas de grafos ni recuperación semántica. Es una hipótesis plausible y prioritaria para trabajo futuro, no un resultado experimental de ARGOS.

### 2.2 Multi-agente y grafos de código: decisiones respaldadas por investigación externa, no resultados experimentales de ARGOS

- **Multi-agente:** no se probó en ARGOS. La decisión de no hacerlo se respaldó en: una ablación controlada de otro participante (evidencia externa: analizador + programador ganó +1 tarea de 129, dentro del rango de variabilidad de referencia) y en que los diseños multi-agente en el leaderboard puntuaron 0.05–0.13 frente a 0.12–0.20 para agentes únicos. Es evidencia externa, no un resultado de ARGOS.
- **Grafos de código:** no se probaron en ARGOS (las herramientas `get_code_neighbors`, `search_similar_code`, `get_code_subgraph` están ausentes en las 5 versiones). La decisión se respaldó en: File Hit@5 en 129 tareas — grafo 29,5%, embeddings 24,8%, BM25 sobre el texto de la tarea 65,1%, búsqueda shell por palabras del título 67,4%. Además, `search_similar_code` es búsqueda offline por símbolos, no por lenguaje natural. Evidencia externa, no resultado de ARGOS.
- **Ajuste de temperatura/top-p:** no se probó en ARGOS. La evidencia externa indica que se mueve dentro del rango de variabilidad de referencia (temp 0,0 → 47; 0,4 → 51; 1,0 → 51 vs referencia 48 en un banco local).
- **LoRA de uso de herramientas:** no se probó en ARGOS. Un equipo lo entrenó sin medir su tasa de resolución. Sin evidencia de efecto.

### 2.3 El límite de 12 horas es un dato de configuración, no una causa de fallo demostrada

- ARGOS nunca excedió el límite y ningún envío falló por tiempo. El límite condicionó el diseño (20 llamadas, 5 min/tarea) y descartó mejoras que alargaran las sesiones, pero **no se demostró** que el límite causara ninguna pérdida de tareas en ARGOS. No hay telemetría de tiempo de ejecución por tarea que permita afirmar que alguna tarea se quedó sin tiempo.

### 2.4 El techo práctico observado no está explicado por ARGOS

- El único techo verificado es el primer puesto privado (0.22); el techo público citado en la investigación (0.24 frente a 0.29 según la fuente) es una discrepancia sin resolver (véase FINAL-REPORT §10, punto 5). El puntaje de ARGOS (0.17 público) quedó lejos de ambos valores. La investigación previa (29 nov) anticipó que, con la evidencia disponible, ARGOS estaba en su configuración ajustada al presupuesto y que el techo podía explicarse por limitaciones del harness y la variabilidad entre ejecuciones, no por un defecto concreto de la instrucción. Esa es una **inferencia**, no una medición: sin trayectorias ni telemetría no se puede atribuir la distancia al techo a ninguna causa concreta.

### 2.5 Nada de lo anterior es comparable con SWE-bench

- Los puntajes de ARGOS (0.06–0.17) no son comparables con los porcentajes de SWE-bench con modelos frontera (GPT-4/4o, Claude). No existe ningún estudio que evalúe estas estrategias con Gemma 4 31B QAT ni con la evaluación de la competición. Las cifras del estado del arte solo ordenan prioridades; toda transferencia a ARGOS es hipótesis pendiente de validación.

---

## 3. Resumen en una tabla

| Hallazgo | Tipo de evidencia | Grado de certeza |
|---|---|---|
| 12B → 31B asociado al mayor incremento observado (+0.09 público) | Medición de ARGOS (una evaluación por configuración) | Asociación; **no causalidad demostrada** |
| Reproducción antes de editar: sin mejora medida | Medición de ARGOS | Dentro del rango de referencia (ev. externa); no concluyente |
| RED-GREEN estricto: sin mejora medida | Medición de ARGOS | Dentro del rango de referencia (ev. externa); no concluyente |
| Más thinking (v1.2): sin mejora observada | Medición de ARGOS | Sin mejora observada; **no demuestra ausencia de efecto** |
| Localización como cuello de botella | Evidencia externa (Hit@5 32,5% en la competición) | Potencial en ARGOS; **no medido directamente** |
| Multi-agente sin ganancia medible | Evidencia externa (ablación +1/129) | No probado en ARGOS |
| Grafos de código peores que BM25/grep para localizar | Evidencia externa (File Hit@5 29,5% vs 65,1%) | No probado en ARGOS |
| Límite de 12 h (dato de configuración; papel como causa no medido) | Dato de configuración + experiencia de otros participantes (evidencia externa) | Dato, no causa demostrada en ARGOS |
| Un solo agente + herramientas mínimas bastaron para el mejor resultado | Medición de ARGOS | Observación; no prueba de optimalidad |

---

## Fuentes

- `files/INFORME-INVESTIGACION-ARGOS-v1.2.md` — auditoría, capacidades del modelo, estado del arte, hipótesis H1–H6 (29 nov 2026).
- `files/INFORME-INVESTIGACION-COMPARATIVA-v12.md` — ruido, thinking, localización, multi-agente, grafos.
- `files/INFORME-estado-del-arte-agentes-v1.2.md` — Agentless, SpecRover, SHERLOC, CuraLoc, DRA, RETRACE, RECAP.
- `files/investigacion-gemma-4-31b.md` — IFEval 90,7%/94,6%, BFCLv4, LiveCodeBench, Hit@5 32,5%.
- `files/INFORME-reglas-evaluacion-v1.2.md` — reglas, presupuestos, consecuencia de las 12 h (no establecida oficialmente).
- Verificación en vivo en Kaggle, sesión jafs696, 4 dic 2026, 17:55 CST — resultado final y puntajes privados.
