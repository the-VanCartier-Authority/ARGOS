# Correcciones aplicadas al informe ARGOS — borrador → FINAL-REPORT.md

Fecha de corrección: 4 de diciembre de 2026.
Borrador original (sin modificar): `FINAL-REPORT-DRAFT-ORIGINAL.md` (403 líneas).
Informe corregido: `FINAL-REPORT.md`.
Origen de las correcciones: evaluación del 4 de diciembre de 2026 (6 correcciones obligatorias + 1 hallazgo adicional), más verificaciones locales realizadas durante la corrección (hashes SHA-256 recalculados, diff directo v1.1 → v1.2, relectura de `agent.yaml` / `eval_config.yaml` de v0.8–v1.1).

---

## 1. v1.2: no afirmar "hipótesis probada como sin efecto medido"

- **Sección:** §7.2, punto 5 (también §5 y §7.2 punto 5, menciones del resultado de v1.2).
- **Frase original (§7.2.5):** "La hipótesis quedó probada como sin efecto medido en este harness con un solo envío."
- **Frase corregida (§7.2.5):** "La variante v1.2 no mostró una mejora en la puntuación pública respecto de v1.1. Al tratarse de una sola evaluación por configuración y de puntuaciones públicas redondeadas, el resultado no demuestra ausencia de efecto; únicamente indica que no se observó una mejora en esta prueba."
- **Motivo:** una sola evaluación por configuración no puede probar ausencia de efecto. La misma formulación se aplica en §5 ("v1.2 quedó fuera") y se añade el dato privado: v1.2 privada 0.10 = v1.1 privada 0.10.

## 2. Localización: no afirmar "cuello de botella medido dentro de la competición"

- **Sección:** §7.3, limitaciones.
- **Frase original:** "La localización es el cuello de botella medido dentro de la competición. Un estudio de un participante (114 tareas, 31B QAT) midió fusión de señales Hit@5 de 32.5%; los issues sin ancla léxica apenas 10.7%. ARGOS localiza solo con `grep`/`sed`."
- **Frase corregida:** "La localización constituye un cuello de botella potencial respaldado por evidencia externa de participantes. No fue posible medir directamente su contribución al resultado de ARGOS. Un estudio de un participante (114 tareas, 31B QAT) midió fusión de señales Hit@5 de 32.5%; los issues sin ancla léxica apenas 10.7%. ARGOS localiza solo con `grep`/`sed`. Sin trayectorias reales ni telemetría por tarea, no es posible medir cuánto de la puntuación de ARGOS se debe a la localización."
- **Motivo:** el informe mismo reconoce que no hay trayectorias reales ni telemetría por tarea; la evidencia Hit@5 procede de un estudio de otro participante, no de una medición sobre ARGOS.

## 3. Separar evidencia propia de investigación externa

- **Sección:** §7.2, punto 3.
- **Frase original:** "La investigación previa descartó con evidencia: multi-agente (sin ganancia medible), herramientas de grafos de código como primer paso (File Hit@5 de grafo 29.5% frente a BM25 65.1% en un estudio citado), ajuste de temperatura/top-p (dentro del ruido) y LoRA de uso de herramientas (sin tasa de resolución medida)."
- **Frase corregida:** "La decisión de no usar multi-agente, herramientas de grafos de código como primer paso, ajuste de temperatura/top-p ni LoRA de uso de herramientas se apoyó en **investigación externa**, no en comparaciones experimentales propias: ARGOS no hizo ninguna comparación experimental entre arquitecturas. La evidencia externa citada: multi-agente sin ganancia medible (+1 tarea de 129, dentro del ruido); herramientas de grafos como primer paso con File Hit@5 de 29.5% frente a BM25 65.1% en un estudio de otro participante (129 tareas); ajuste de temperatura/top-p dentro del ruido; LoRA de uso de herramientas sin tasa de resolución medida."
- **Motivo:** multi-agente, grafos vs BM25, temperatura/top-p y LoRA son decisiones de diseño respaldadas por investigación externa, no resultados experimentales de ARGOS. ARGOS no comparó experimentalmente arquitecturas.

## 4. 12B → 31B: asociación, no causalidad

- **Sección:** §4.2 (tabla de transiciones) y §7.2, punto 1.
- **Frase original (§4.2):** "Es el único cambio que supera el ruido documentado (+0.09)."
- **Frase corregida (§4.2):** "El cambio de modelo estuvo **asociado** con el mayor incremento de puntuación observado durante la participación (+0.09). Con una sola evaluación por variante y variabilidad documentada entre ejecuciones, no se puede afirmar causalidad: es asociación, no causa demostrada."
- **Frase original (§7.2.1):** "El cambio de modelo fue la única mejora grande medida. Pasar de Gemma 4 12B a 31B con la instrucción congelada subió el puntaje público de 0.08 a 0.17 (+0.09). Ningún otro cambio de ARGOS superó el ruido."
- **Frase corregida (§7.2.1):** "[Observación] El cambio de modelo estuvo asociado con el mayor incremento de puntuación observado. Pasar de Gemma 4 12B a 31B con la instrucción congelada coincidió con una subida del puntaje público de 0.08 a 0.17 (+0.09). Es asociación, no causalidad demostrada: hubo una sola evaluación por variante y existe variabilidad entre ejecuciones. Ningún otro cambio de ARGOS superó el ruido documentado."
- **Motivo:** una sola evaluación por variante no permite afirmar causalidad. Se conserva el hecho verificado (instrucción byte-idéntica entre v0.9 y v1.0, comprobado por comparación directa de los `agent.yaml` auditados).

## 5. El resultado privado tiene prioridad en el resumen ejecutivo

- **Sección:** §1 Resumen ejecutivo.
- **Frase original:** el resumen empezaba por la participación ("5 envíos… Mejor puntaje público: 0.17…") y dejaba el resultado privado dentro de un sub-bloque posterior.
- **Frase corregida:** el resumen ahora abre con "Resultado final (leaderboard privado, definitivo)": puesto privado 4,005 de 7,142, puntuación final privada 0.13; mejor privada 0.13 (v1.0); público (comparación y diagnóstico, no resultado definitivo): puesto 3,402, mejor pública 0.17. La participación pasa después.
- **Motivo:** el leaderboard privado es el resultado definitivo; el público es comparación/diagnóstico.

## 6. Presupuesto de tiempo: límite impuesto, no causa demostrada

- **Sección:** §2.4, §7.2 punto 4.
- **Frase original (§7.2.4):** "El presupuesto de tiempo fue el constraint dominante. 12 horas totales para ~120 tareas (~6 min/tarea). Cualquier mejora que alargara las sesiones podía hacer que el envío no puntuara nada. ARGOS se mantuvo en configuración ajustada al presupuesto (20 llamadas, 5 min por tarea)."
- **Frase corregida (§7.2.4):** "[Dato de configuración / riesgo identificado] El presupuesto de tiempo es un límite impuesto, no una causa de fallo demostrada. 12 horas totales para ~120 tareas (~6 min/tarea). Cualquier mejora que alargara las sesiones podía hacer que el envío no puntuara nada, por lo que ARGOS se mantuvo en una configuración ajustada al presupuesto (20 llamadas, 5 min por tarea). Sin telemetría por tarea no se puede afirmar que el tiempo fuera el cuello de botella dominante de ARGOS: el límite es real, su papel como causa de los fallos observados no está medido."
- **Frase añadida (§2.4):** "Es un dato de configuración impuesto por la competición: un límite, no una causa de fallo demostrada. Sin telemetría por tarea no se puede afirmar que el tiempo fuera el cuello de botella dominante de ARGOS (véase §7.2, punto 4)."
- **Motivo:** distinguir límite impuesto, riesgo identificado y causa de fallo demostrada. Las 12 h y los límites por tarea son datos de configuración; sin telemetría no se puede afirmar que el tiempo fuera el cuello de botella dominante.

## 7. HALLAZGO ADICIONAL: los puntajes privados de los envíos no seleccionados SÍ están disponibles

- **Sección:** §4.1 (tabla de envíos y notas), §8.4, §9, §10.
- **Frase original (§4.1):** "Los puntajes privados solo son visibles en Kaggle para los envíos seleccionados como finales; por eso los de v0.8, v0.9 y v1.2 no están disponibles." La tabla ponía "No disponible (no seleccionada)" en las privadas de v0.8, v0.9 y v1.2.
- **Frase corregida (§4.1):** "Los puntajes privados de los cinco envíos **sí son visibles** en la página de envíos de Kaggle (verificados el 4 de diciembre de 2026). El borrador afirmaba erróneamente que solo eran visibles para los envíos seleccionados como finales; esa afirmación era falsa y queda corregida aquí." Tabla actualizada con los 5 privados: **v0.8 0.03, v0.9 0.03, v1.0 0.13, v1.1 0.10, v1.2 0.10**.
- **Motivo:** los puntajes privados de los envíos no seleccionados sí son visibles en la página de submissions de Kaggle. El punto 2 de "Datos no verificados" (§10) que los listaba como no disponibles queda eliminado.

---

## Correcciones adicionales (verificación local durante la corrección)

### 8. Hashes SHA-256 completos de v0.8, v0.9 y v1.0

- **Sección:** §4.1 y §9.
- **Original:** v0.8 y v0.9 "No disponible en fuentes locales"; v1.0 solo prefijo `42d91c4d5c3e…`.
- **Corregido:** hashes completos según la auditoría del 29 de noviembre de 2026: v0.8 `a060a2460f56a39b1f2473c255c82c003d87f334e0d6627c913d6f932833ad51`, v0.9 `4a5f116d9778f9c9e17530959dee1d898c79239a437320e143a175d83c0803ae`, v1.0 `42d91c4d5c3efddb8bc30b89e8a1f01baab9357fdca3866303789c2ddba9d3bd`. Con nota de procedencia: los ZIP de esas tres versiones no se conservan localmente, por lo que estos hashes **no** se re-verificaron hoy (v1.1 y v1.2 sí se recalcularon localmente el 4 de diciembre de 2026 y coinciden).
- **Verificación local:** v1.1 `15036efc…` y v1.2 `24bdfb98…` recalculados con `sha256sum` sobre `files/submission.zip` y `files/ARGOS_v12_submission.zip`; coinciden con los registrados al enviar.

### 9. `eval_config.yaml`: hash completo verificado

- **Sección:** §9.
- **Original:** "prefijo SHA-256 `0465aea7…`, completo no disponible en fuentes locales".
- **Corregido:** SHA-256 completo `0465aea7eded549e607c06206f47d71da38cf8a0cc6ea767761b29c4e5606ad0`, verificado localmente el 4 de diciembre de 2026 (idéntico en v0.8–v1.1 y en el ZIP de v1.2).

### 10. Hora de la verificación final en Kaggle: 17:14 → 17:55 CST

- **Sección:** §1, §2.3, §6, §8.4.
- **Original:** "17:14 CST".
- **Corregido:** "17:55 CST".
- **Motivo:** la verificación en vivo del resultado final en Kaggle (sesión jafs696) quedó registrada a las 17:55 CST del 4 de diciembre de 2026.

### 11. Horas exactas de envío de v0.8, v0.9 y v1.0

- **Sección:** §4.1.
- **Original:** solo la fecha; la nota decía "La hora exacta de envío de v0.8, v0.9 y v1.0 no consta en las fuentes locales; solo la fecha."
- **Corregido:** v0.8 15 nov 2026, 19:55 CST; v0.9 18 nov 2026, 14:39 CST; v1.0 21 nov 2026, 16:24 CST. La nota queda sustituida: esas horas proceden de los datos verificados de la participación y no constan en las fuentes locales consultadas para este informe (§10, punto 2).

### 12. "Techo práctico observado (~0.22–0.24)"

- **Sección:** §6.2.
- **Original:** "El techo práctico observado en la competición (~0.22–0.24) quedó lejos del puntaje de ARGOS."
- **Corregido:** "El mejor puntaje privado de la competición (0.22, primer puesto) quedó lejos del puntaje de ARGOS (0.13). [Hecho]"
- **Motivo:** el único techo verificado es el primer puesto privado (0.22); la cifra 0.24 no está verificada (la discrepancia 0.24 frente a 0.29 del techo público sigue sin resolver en §10, punto 5).

### 13. La explicación del techo, de hecho a hipótesis

- **Sección:** §6.2.
- **Original:** "La investigación previa (29 de noviembre de 2026) ya anticipaba que, con la evidencia disponible, ARGOS estaba en su configuración ajustada al presupuesto y que el techo se explicaba por limitaciones del harness y el ruido de medición, no por un defecto concreto de la instrucción."
- **Corregido:** se etiqueta como **hipótesis** y se añade: "Esa explicación sigue siendo una hipótesis, no un hecho medido: sin trayectorias reales ni telemetría por tarea no es posible atribuir el techo a una causa concreta."

### 14. Etiquetado hechos / hipótesis / inferencias / limitaciones

- **Sección:** §7.2 (intro + puntos 1–6) y §6.2.
- **Cambio:** se añadió una leyenda de etiquetas ([Hecho], [Observación], [Decisión de diseño], [Hipótesis], [Dato de configuración], [Método]) y cada punto de §7.2 lleva su etiqueta. El punto 5 pierde "con evidencia directa" ("la palanca más barata con evidencia directa" → "la palanca más barata en coste de cambio", porque el argumento es aritmético: los tokens de razonamiento cuentan dentro de `max_output_tokens`).
- **Motivo:** el borrador confundía hechos, hipótesis e inferencias en varios puntos.

### 15. Introducción de la auditoría de versiones (§4.2)

- **Sección:** §4.2.
- **Original:** "Auditoría directa de los 4 ZIP de envío (SHA-256 verificados contra los manifiestos; 3 de 4 coinciden exactamente)."
- **Corregido:** "Auditoría directa de los archivos `agent.yaml` y `eval_config.yaml` de v0.8–v1.1, releídos de los archivos auditados conservados localmente (archivos de auditoría locales, privados); v1.2 se verificó por diff directo de su ZIP contra el ZIP de v1.1."
- **Motivo:** la afirmación "3 de 4 coinciden exactamente" no era verificable con las fuentes locales. Verificación local realizada: instrucción v0.9 = v1.0 byte a byte (mismo `instruction_sha256`); v1.1 = v1.0 + párrafo RED-GREEN HANDOFF; v1.2 difiere de v1.1 solo en `thinking_budget` 1024→2048 y `max_output_tokens` 2048→4096 (diff directo de los ZIP); `eval_config.yaml` idéntico en las 5 versiones.

### 16. Estado del documento

- **Sección:** portada y §10.
- **Original:** "BORRADOR — pendiente de revisión y aprobación expresa del autor."
- **Corregido:** "CORREGIDO — versión corregida del borrador del 4 de diciembre de 2026, pendiente de revisión y aprobación expresa del autor. No publicar en GitHub sin su aprobación. Correcciones aplicadas según la evaluación del 4 de diciembre de 2026 (6 correcciones + 1 hallazgo); el detalle de cada cambio está en `CORRECTIONS.md`."

---

## Afirmaciones que quedan sin verificar (sin cambios)

Se mantienen en §10 del informe corregido:

1. Hashes completos de v0.8–v1.0: registrados según la auditoría del 29 de noviembre de 2026, sin re-verificación local posible (ZIP no conservados).
2. Horas exactas de envío de v0.8–v1.0: proceden de los datos verificados de la participación, no de fuentes locales.
3. Número exacto de tareas de la mitad pública (~58; aritmética, no cifra oficial).
4. Consecuencia exacta de exceder las 12 horas de ejecución.
5. Techo público de la competición: discrepancia 0.24 frente a 0.29 sin resolver.

## Discrepancias entre fuentes (sin cambios)

Se mantienen las 4 de §10 del borrador (README de GitHub que describe grafos/recuperación semántica que los envíos no usan; `description` de `agent.yaml` desactualizada en v1.0/v1.1; envío v1.2 sin etiqueta en Kaggle; coincidencia del criterio de selección con la regla de desempate §7b).

---

*Documento preparado el 4 de diciembre de 2026 por Muse (Meta). Trabajo documental únicamente: sin modificaciones en GitHub, sin publicaciones, sin alteración de los originales. El borrador original se conserva intacto en `FINAL-REPORT-DRAFT-ORIGINAL.md`.*


---

## Apéndice — Fase B (8 dic 2026)

Este apéndice registra la redacción vigente tras las correcciones de la Fase B (8 de diciembre de 2026) para dos citas de «frase corregida» del cuerpo histórico de este documento (4 dic 2026), que quedaron desactualizadas por la Fase B. El cuerpo histórico anterior no se reescribe: las citas del 4 dic se conservan como registro.

### §3 — §7.2, punto 3 (redacción vigente tras Fase B)

- **Frase vigente (§7.2.3):** "3. **[Decisión de diseño] Un solo agente, con herramientas mínimas, fue la configuración elegida.** ARGOS usa 5 herramientas y localiza con `grep`/`sed`. La decisión de no usar multi-agente, herramientas de grafos de código como primer paso, ajuste de temperatura/top-p ni LoRA de uso de herramientas se apoyó en **investigación externa**, no en comparaciones experimentales propias: ARGOS no hizo ninguna comparación experimental entre arquitecturas. La evidencia externa citada: multi-agente sin ganancia medible (+1 tarea de 129, dentro del rango de variabilidad documentado por otros participantes — evidencia externa); herramientas de grafos como primer paso con File Hit@5 de 29.5% frente a BM25 65.1% en un estudio de otro participante (129 tareas); ajuste de temperatura/top-p dentro del rango de variabilidad documentado por otros participantes (evidencia externa); LoRA de uso de herramientas sin tasa de resolución medida."

### §4 — §7.2, punto 1 (redacción vigente tras Fase B)

- **Frase vigente (§7.2.1):** "1. **[Observación] El cambio de modelo estuvo asociado con el mayor incremento de puntuación observado.** Pasar de Gemma 4 12B a 31B con la instrucción congelada coincidió con una subida del puntaje público de 0.08 a 0.17 (+0.09). Es asociación, no causalidad demostrada: hubo una sola evaluación por variante y existe variabilidad entre ejecuciones. Ningún otro cambio de ARGOS superó el umbral de referencia de ±2 tareas públicas derivado de la variabilidad documentada por otros participantes (evidencia externa; el ruido propio de ARGOS no fue medido)."

**Verificación:** ambas redacciones coinciden con `docs/competition/FINAL-REPORT.md` §7.2 (puntos 3 y 1) tras la Fase B. La Fase B también actualizó §4.2 (tabla), §4.3 y §6.2 del informe; el detalle está en el registro de correcciones de la Fase B conservado en los archivos de auditoría locales (privados).
