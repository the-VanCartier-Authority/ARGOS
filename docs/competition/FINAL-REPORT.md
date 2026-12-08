# ARGOS — Agente autónomo de ingeniería de software con Gemma 4

## Informe de participación en la Kaggle Gemma 4 Developer Agent Competition

![The Van Cartier Authority — banner institucional](assets/banner-institucional.png)

| | |
|---|---|
| **Agente** | ARGOS |
| **Competición** | Google — The Gemma 4 Developer Agent Competition (Kaggle) |
| **Autor** | José Antonio Flores Solano — usuario Kaggle **jafs696**, equipo en solitario |
| **Organización** | The Van Cartier Authority |
| **Fecha del informe** | 4 de diciembre de 2026 |
| **Estado del documento** | **CORREGIDO** — versión corregida del borrador del 4 de diciembre de 2026, pendiente de revisión y aprobación expresa del autor. No publicar en GitHub sin su aprobación. Correcciones aplicadas según la evaluación del 4 de diciembre de 2026 (6 correcciones + 1 hallazgo); el detalle de cada cambio está en `CORRECTIONS.md`. |
| **Naturaleza** | Documentación técnica de la participación. No es material promocional. |

---

## 1. Resumen ejecutivo

ARGOS es un agente autónomo de ingeniería de software basado en Gemma 4, desarrollado por José Antonio Flores Solano (jafs696) para la competición Kaggle *Google — The Gemma 4 Developer Agent Competition*. Su tarea: resolver errores reales de Python en repositorios de código abierto, de forma local y sin conexión, bajo las reglas del harness oficial de la competición.

El autor llevó todo el proceso de desarrollo con ChatGPT. Muse (Meta) participó únicamente en verificación de acceso a Kaggle, revisión de envíos e investigación de soporte; no desarrolló el agente.

**Resultado final (leaderboard privado, definitivo):**

- **Puesto privado 4,005 de 7,142 equipos, puntuación final privada 0.13.**
- Mejor puntuación privada entre las seleccionadas: **0.13 (v1.0)**; v1.1, 0.10.
- Leaderboard público (comparación y diagnóstico, no resultado definitivo): puesto 3,402, mejor puntaje público 0.17 (v1.0).
- **Sin premio.** Los premios en efectivo son para los 3 primeros puestos del leaderboard privado.

**Participación:**

- 5 envíos entre el 15 de noviembre y el 1 de diciembre de 2026.
- Selección final (2 de diciembre, 14:47–14:48 CST, verificada 2/2): **v1.0 (pública 0.17 / privada 0.13) y v1.1 (pública 0.13 / privada 0.10)**.
- Competición cerrada: miércoles 2 de diciembre de 2026, 17:59 CST (23:59 UTC).
- Resultado final verificado en Kaggle el 4 de diciembre de 2026, 17:55 CST, sesión jafs696. La página del leaderboard indica: *"This competition has completed. This leaderboard reflects the final standings."*
- Objetivo declarado por el autor desde el primer día: **aprender, no buscar un lugar**.

---

## 2. La competición

### 2.1 Identificación

| Campo | Dato |
|---|---|
| Nombre | Google — The Gemma 4 Developer Agent Competition |
| Plataforma | Kaggle Inc. |
| Patrocinador | Google LLC |
| Anfitrión | Google DeepMind |
| Identificador | `gemma-4-developer-agent` |
| Objetivo declarado | Acelerar la investigación en agentes autónomos de programación |
| Total de premios | **$110,000 USD** |

### 2.2 Premios

| Concepto | Monto |
|---|---|
| Pista principal (Main Track), 1.er lugar | $37,000 |
| Pista principal, 2.º lugar | $18,000 |
| Pista principal, 3.er lugar | $10,000 |
| Bono al mejor envío con Gemma E2B o E4B (debe ser una de las 2 finales seleccionadas) | $10,000 |
| Paper Track (cerrado el 12 de noviembre de 2026) | $35,000 |
| **Total** | **$110,000** |

Los ganadores se deciden **únicamente** por el ranking del leaderboard privado (Foundational Rules §7a). En caso de empate, gana el envío que entró primero a la competición (§7b). Los ganadores licencian el envío ganador y su código fuente bajo Apache 2.0 y deben entregar código de entrenamiento, código de inferencia, descripción del entorno de cómputo y documentación reproducible (§9b).

### 2.3 Fechas

| Hito | Fecha |
|---|---|
| Cierre de entrada (aceptar reglas) y de fusión de equipos | Miércoles 25 de noviembre de 2026, 23:59 UTC |
| Cierre de la competición (entrega final) | **Miércoles 2 de diciembre de 2026, 23:59 UTC = 17:59 CST** |
| Anuncio de ganadores (correo de Kaggle, "Competition winners announced") | Viernes 4 de diciembre de 2026, 14:31 CST |
| Verificación del resultado final en Kaggle | Viernes 4 de diciembre de 2026, 17:55 CST |

### 2.4 Qué se evalúa y cómo se puntúa

- La puntuación es la **tasa de resolución**: tareas resueltas / total de tareas, en [0.0, 1.0]. Una tarea cuenta como resuelta solo si **todos** sus tests de validación pasan; no hay crédito parcial y un diff vacío puntúa cero.
- El conjunto oculto tiene **~120 tareas**, divididas por igual entre la mitad pública y la mitad privada. El *public score* corresponde solo a la mitad pública (~58 tareas, ~0.017 por tarea — valor aritmético, no cifra oficial). **La mitad privada es la única que decide los premios.**
- El parche del agente se aplica al repositorio en `base_commit`, luego se aplica el `test_patch` oficial y se ejecuta `pytest` hermético.
- **Presupuesto total de ejecución: 12 horas** para todas las tareas (públicas y privadas juntas), incluyendo setup del sandbox y arranque del servidor vLLM. Con ~120 tareas, equivale a ~6 minutos por tarea en secuencia. Es un dato de configuración impuesto por la competición: un límite, no una causa de fallo demostrada. Sin telemetría por tarea no se puede afirmar que el tiempo fuera el cuello de botella dominante de ARGOS (véase §7.2, punto 4).
- Entorno de puntuación: 4× NVIDIA L4 con vLLM (`tensor_parallel_size=4`, `max_model_len=32768`); la ventana efectiva de contexto es 32K, no los 256K nominales del modelo.
- El sandbox del agente está aislado de red (`network_mode=none`); eludirlo puede sancionarse hasta con baneo de equipo o cuenta.
- El set de desarrollo público tiene 129 tareas de 4 repositorios: fastapi, rich, requests, httpx.

### 2.5 Reglas relevantes para los envíos

| Regla | Detalle |
|---|---|
| Envíos por día | Máximo **1 envío por día** |
| Envíos finales | Hasta **2**; si se seleccionan menos de 2, Kaggle selecciona automáticamente entre los de mejor puntuación |
| Formato del envío | Archivo `submission.zip` con `agent.yaml` en la raíz |
| Configuración | YAML declarativo únicamente (Google ADK Agent Config); sin `agent.py`, sin imports dinámicos, sin código Python del envío ejecutándose en el host |
| Modelo | Un solo modelo base por envío, entre 4 variantes QAT; todos los agentes y sub-agentes deben usar la misma variante |
| Herramientas | Solo las **9 herramientas del harness** |
| Tamaño | ZIP descomprimido < 3 GiB |
| Equipos | Hasta 5 personas; una sola cuenta de Kaggle por participante |

### 2.6 Participación

| Métrica | Valor |
|---|---|
| Participantes inscritos | 18,847 |
| Equipos en el leaderboard | 7,142 |
| Envíos totales | 71,720 |

Fuente: página Overview de la competición, consultada el 4 de diciembre de 2026.

---

## 3. El agente ARGOS

### 3.1 Descripción

ARGOS es un agente autónomo de ingeniería de software basado en Gemma 4. Convierte el modelo en un agente que corrige errores reales de Python, ejecutándose de forma local y sin conexión dentro del sandbox de la competición.

Arquitectura declarada en `agent.yaml`:

| Campo | Valor |
|---|---|
| Clase de agente | `LlmAgent` (Google ADK) |
| Nombre | `argos_core` |
| Clave de salida | `repair_summary` |
| Sub-agentes | Ninguno |
| Modelo (v1.0, v1.1, v1.2) | `gemma-4-31b-it-qat-w4a16-ct` (Gemma 4 31B, QAT, pesos 4 bits, activaciones 16 bits) |
| Modelo (v0.8, v0.9) | `gemma-4-12b-it-qat-w4a16-ct` (Gemma 4 12B, QAT) |

### 3.2 Herramientas

ARGOS usa 5 de las 9 herramientas del harness, idénticas en las 5 versiones:

1. `run_command`
2. `edit_file`
3. `write_file`
4. `get_status`
5. `submit_patch`

No usa `read_file`, `get_code_neighbors`, `search_similar_code` ni `get_code_subgraph`. La localización del código a editar se hace exclusivamente con `grep`/`sed` a través de `run_command`.

### 3.3 Configuración de generación

Idéntica en v0.8, v0.9, v1.0 y v1.1 (verificada en los `agent.yaml` auditados):

| Parámetro | Valor |
|---|---|
| `temperature` | 0.2 |
| `top_p` | 0.95 |
| `max_output_tokens` | 2048 (4096 en v1.2) |
| `thinking_budget` | 1024 (2048 en v1.2) |
| `include_thoughts` | true |

### 3.4 Configuración de evaluación

`eval_config.yaml` idéntico en las 4 versiones auditadas (v0.8–v1.1):

| Parámetro | Valor |
|---|---|
| `max_tool_calls` | 20 por tarea |
| `max_time_minutes` | 5 por tarea |
| `max_turns` | 50 por tarea |

Con 20 llamadas y 5 minutos por tarea, el peor caso secuencial (~120 tareas × 5 min = 10 h) cabe dentro del límite total de 12 h.

### 3.5 Flujo de trabajo del agente

A partir de v0.9, la instrucción define el flujo explícito **OBSERVE → REPRODUCE → EDIT → VERIFY → SUBMIT**:

- **OBSERVE:** máximo 4 inspecciones antes de ejecutar comportamiento.
- **REPRODUCE (obligatorio):** test existente o experimento con assertion; scripts de reproducción en `/tmp` (nunca en `/workspace`, donde contaminarían el diff); probar un caso adyacente.
- **EDIT:** solo tras reproducción, o tras una ruta fallida inspeccionada; máximo 2 inspecciones adicionales.
- **VERIFY:** con el mismo check que reprodujo el fallo, más una regresión.
- **SUBMIT:** reserva de llamadas (al menos 12 de 20 para reproducción, edición y verificación).

v1.1 añade el párrafo **RED-GREEN HANDOFF**: tratar `run_command` como evidencia estructurada; un `CommandError` con `exit_code=1` y una assertion fallida real puede ser el RED esperado, no un fallo de infraestructura; tras RED, la siguiente llamada debe editar esa ruta; exigir `status="ok"` y diff no vacío antes de declarar una edición válida; tras editar, re-ejecutar el mismo check y llamarlo GREEN solo si ejecuta y pasa; nunca debilitar el check ni ocultar fallos con un pipeline.

### 3.6 Contenido del envío

Cada ZIP de envío contiene exactamente dos archivos: `agent.yaml` y `eval_config.yaml`. No hay código Python del agente en el envío.

### 3.7 Preflight (verificación previa, solo CPU)

Los 4 notebooks de envío son preflights solo CPU (`gpu: false`, `inference: false`), sin red y sin llamadas al modelo. El preflight de v1.1 (notebook `argos-v11-red-green-cpu-preflight-20261124`, versión 1) se ejecutó en 1 minuto 11 segundos con resultado **PASS** y produjo:

- `ARGOS_v11_candidate.zip` (2.27 kB) — SHA-256 verificado contra el manifiesto del experimento.
- `ARGOS_v11_CPU_preflight.json` (4.71 kB) — recibo de la verificación.

El preflight de v1.1 ejecuta además herramientas reales del harness sobre un fixture sintético (no sobre tareas de la competición): 4 llamadas a herramientas y 0 llamadas al modelo, con los casos RED → edición → GREEN, edición fallida no contada como edición válida, y error de setup distinguido de una reproducción RED. Los preflights no contienen trayectorias reales del agente en la competición; no es posible reconstruir desde ellos en qué paso pierde cada tarea.

### 3.8 Dependencias del harness

Paquetes idénticos en las 4 versiones auditadas: `adk-submission` 0.2.13, `google-adk` 1.36.1, `google-genai` 2.11.0, `swegemma` 0.2.11, `adk-eval-core` 0.1.0, Python 3.12.13.

---

## 4. Historial de versiones y envíos

### 4.1 Tabla de envíos

| Versión | Fecha de envío | Puntaje público | Puntaje privado | SHA-256 del ZIP | Estado |
|---|---|---|---|---|---|
| v0.8 | 15 nov 2026, 19:55 CST | 0.06 | 0.03 | `a060a2460f56a39b1f2473c255c82c003d87f334e0d6627c913d6f932833ad51` ¹ | Succeeded |
| v0.9 | 18 nov 2026, 14:39 CST | 0.08 | 0.03 | `4a5f116d9778f9c9e17530959dee1d898c79239a437320e143a175d83c0803ae` ¹ | Succeeded |
| v1.0 | 21 nov 2026, 16:24 CST | **0.17** | **0.13** | `42d91c4d5c3efddb8bc30b89e8a1f01baab9357fdca3866303789c2ddba9d3bd` ¹ | Succeeded — **Final Submission** |
| v1.1 | 27 nov 2026, 14:08:28 CST (4.º envío) | 0.13 | **0.10** | `15036efca9b3d741a44ca3c286b089fd1a1f75302f4c4286e3fd9bc15a580fbb` (verificado) | Succeeded — **Final Submission** |
| v1.2 | 1 dic 2026, 09:52:54 CST (5.º envío, a ciegas) | 0.13 | 0.10 | `24bdfb987b30ad089df3b0fe2b69ef77fbdaf33ea7f8d9b7252389f85c642288` (verificado) | Succeeded — no seleccionada |

¹ Hashes de v0.8, v0.9 y v1.0 según la auditoría del 29 de noviembre de 2026. Los ZIP de esas tres versiones no se conservan localmente, por lo que estos hashes **no** se re-verificaron hoy; los de v1.1 y v1.2 sí se recalcularon localmente el 4 de diciembre de 2026 y coinciden.

Notas:

- Los puntajes privados de los cinco envíos **sí son visibles** en la página de envíos de Kaggle (verificados el 4 de diciembre de 2026). El borrador afirmaba erróneamente que solo eran visibles para los envíos seleccionados como finales; esa afirmación era falsa y queda corregida aquí.
- v1.1 tardó ~32 horas en puntuarse (27 nov 14:08 → 28 nov 22:15 CST). v1.2 se envió a ciegas y su puntaje público (0.13) se confirmó en la revisión del 2 de diciembre a las 13:29 CST.
- El archivo local `submission.zip` (2,271 bytes) corresponde al candidato de v1.1; su SHA-256 coincide con el del manifiesto del preflight. El archivo local `ARGOS_v12_submission.zip` (2,272 bytes) corresponde a v1.2; su SHA-256 coincide con el registrado al enviar.

### 4.2 Qué cambió entre versiones (auditoría)

Auditoría directa de los archivos `agent.yaml` y `eval_config.yaml` de v0.8–v1.1, releídos de los archivos auditados conservados localmente (archivos de auditoría locales, privados); v1.2 se verificó por diff directo de su ZIP contra el ZIP de v1.1. Cada cambio se verificó en los archivos `agent.yaml` y `eval_config.yaml`:

| Transición | Puntaje | Cambio exacto |
|---|---|---|
| v0.8 → v0.9 | 0.06 → 0.08 | Reescritura completa de la instrucción. v0.8 se presentaba como fase IMPLEMENT-AND-VERIFY; v0.9 introduce el flujo OBSERVE → REPRODUCE → EDIT → VERIFY → SUBMIT. Modelo, herramientas, generación y evaluación sin cambios. |
| v0.9 → v1.0 | 0.08 → **0.17** | **Solo el modelo: 12B → 31B.** La instrucción es byte por byte idéntica (mismo `instruction_sha256`). El cambio de modelo estuvo **asociado** con el mayor incremento de puntuación observado durante la participación (+0.09). Con una sola evaluación por variante y variabilidad documentada entre ejecuciones, no se puede afirmar causalidad: es asociación, no causa demostrada. |
| v1.0 → v1.1 | 0.17 → 0.13 | **Solo se añadió el párrafo RED-GREEN HANDOFF** a la instrucción. Nada más cambia. La diferencia (−0.04, unas 2–3 tareas públicas) es del mismo orden que la variabilidad documentada por otros participantes (evidencia externa; el ruido propio de ARGOS no fue medido). Con una sola evaluación por configuración no se puede afirmar que v1.1 sea peor que v1.0 ni que la diferencia esté dentro de un ruido medido de ARGOS. |
| v1.1 → v1.2 | 0.13 → 0.13 | **Solo configuración:** `thinking_budget` 1024 → 2048 y `max_output_tokens` 2048 → 4096. Instrucción, modelo, herramientas y evaluación idénticas. El ZIP de v1.1 quedó intacto. |

Herramientas (5), temperatura 0.2, `thinking_budget`, llamadas y tiempo son idénticos en v0.8–v1.1, salvo los dos parámetros de v1.2.

### 4.3 Sobre el ruido de medición

La diferencia v1.0 (0.17) vs v1.1 (0.13), 0.04, equivale a 2–3 tareas de las ~58 del puntaje público (~0.017 cada una) y es del mismo orden que la variabilidad documentada por otros participantes (evidencia externa, no medición propia de ARGOS): un mismo archivo sin cambios puntuó 0.12 y luego 0.17 en mediciones de participantes, y diferencias de 0.03–0.05 entre dos envíos no distinguen un diseño de otro. El ruido propio de ARGOS no fue medido: ninguna configuración se repitió. **No se puede afirmar que v1.1 sea peor que v1.0.**

---

## 5. La selección final

El 2 de diciembre de 2026, con los 5 envíos ya puntuados (v1.0 0.17, v1.1 0.13, v1.2 0.13, v0.9 0.08, v0.8 0.06), el autor instruyó a las 14:47 CST seleccionar manualmente **v1.0 y v1.1** como las 2 Final Submissions, verificar que aparecieran como tales, conservar captura de confirmación y no hacer ningún otro envío.

**Criterio aplicado por el autor:**

- v1.0: mejor resultado (0.17).
- v1.1: segunda por empate con v1.2 (ambas 0.13) y **prioridad temporal** (enviada el 27 de noviembre, antes que v1.2 el 1 de diciembre; las reglas de desempate de la competición también favorecen al envío que entró primero).
- v1.2 quedó fuera: no mostró una mejora en la puntuación pública respecto de v1.1 (0.13, igual que v1.1; en privada, 0.10, también igual que v1.1). Al tratarse de una sola evaluación por configuración y de puntuaciones públicas redondeadas, ese resultado no demuestra ausencia de efecto; únicamente indica que no se observó una mejora en esta prueba.

**Verificación:** selección confirmada en Kaggle el 2 de diciembre a las 14:48 CST — **2 de 2**, exactamente v1.0 y v1.1. Revisión final el mismo día a las 16:57 CST: los 5 puntajes confirmados y la selección 2/2 intacta, sin necesidad de tocar nada. Comprobante guardado en `confirmacion-seleccion-final.pdf` (captura de la página de envíos de Kaggle: "2/2", "Select up to 2 submissions that will count towards your final leaderboard score").

El envío de v1.2 en la página de Kaggle no lleva etiqueta "v1.2" y su descripción está vacía; se identifica por fecha y hora exactas (1 de diciembre, 09:52:54 CST).

---

## 6. Resultado final

Verificado en Kaggle el 4 de diciembre de 2026 a las 17:55 CST, con la sesión del usuario (jafs696). La página del leaderboard indica: *"This competition has completed. This leaderboard reflects the final standings."*

| Leaderboard | Puesto | Puntuación | Equipos |
|---|---|---|---|
| **Privado (definitivo)** | **4,005** | **0.13** | 7,142 |
| Público | 3,402 | 0.17 (mejor) | 7,142 |

La puntuación final privada (0.13) es la mejor puntuación privada entre las 2 seleccionadas: v1.0 con privada 0.13 (pública 0.17) y v1.1 con privada 0.10 (pública 0.13). La página de envíos de Kaggle indica que se usa la mejor *Private Score* de los envíos evaluados como puntuación final.

### 6.1 Premios

**Sin premio.** Los premios en efectivo corresponden a los 3 primeros puestos del leaderboard privado:

| Puesto (privado) | Puntuación privada | Premio |
|---|---|---|
| 1.º | 0.22 | $37,000 |
| 2.º | 0.21 | $18,000 |
| 3.º | 0.21 | $10,000 |

El puesto 4,005 está fuera de los puestos premiados. El bono de $10,000 al mejor envío con Gemma E2B o E4B no aplica a ARGOS (modelo 31B).

### 6.2 Lectura del resultado

- El puntaje privado (0.13) quedó por debajo del público (0.17): el agente resolvió menos tareas en la mitad privada que en la pública. Con ~58 tareas por mitad, 0.13 equivale a unas 7–8 tareas resueltas en la mitad privada.
- El mejor puntaje privado de la competición (0.22, primer puesto) quedó lejos del puntaje de ARGOS (0.13). [Hecho]
- La investigación previa (29 de noviembre de 2026) ya anticipaba, como **hipótesis** y con la evidencia disponible entonces, que ARGOS estaba en una configuración ajustada al presupuesto y que el techo podía explicarse por limitaciones del harness y la variabilidad entre ejecuciones, no por un defecto concreto de la instrucción. Esa explicación sigue siendo una hipótesis, no un hecho medido: sin trayectorias reales ni telemetría por tarea no es posible atribuir el techo a una causa concreta.
- La participación se completó íntegramente: 5 envíos, 5 puntuados, selección final verificada 2/2 antes del cierre, sin envíos fuera de plazo ni descalificaciones.

---

## 7. Lecciones y alcance

### 7.1 Objetivo

El objetivo declarado por el autor desde el primer día fue **aprender**, no buscar un lugar en el tablero. Este informe documenta la participación en esos términos: qué se hizo, qué se midió y qué se puede afirmar con la evidencia disponible.

### 7.2 Lo que las fuentes sostienen

En esta sección cada punto lleva una etiqueta: **[Hecho]** (verificado en las fuentes), **[Observación]** (medido en un solo envío por configuración, sin repetición), **[Decisión de diseño]** (respaldada por investigación externa, no por experimento propio de ARGOS), **[Hipótesis]** (no verificada) o **[Dato de configuración]** (límite impuesto, no causa demostrada).

1. **[Observación] El cambio de modelo estuvo asociado con el mayor incremento de puntuación observado.** Pasar de Gemma 4 12B a 31B con la instrucción congelada coincidió con una subida del puntaje público de 0.08 a 0.17 (+0.09). Es asociación, no causalidad demostrada: hubo una sola evaluación por variante y existe variabilidad entre ejecuciones. Ningún otro cambio de ARGOS superó el umbral de referencia de ±2 tareas públicas derivado de la variabilidad documentada por otros participantes (evidencia externa; el ruido propio de ARGOS no fue medido).
2. **[Observación] Reproducir antes de editar no mostró mejora medida.** La reescritura completa de la instrucción (v0.9, +0.02) y el párrafo RED-GREEN estricto (v1.1, −0.04) se mueven dentro del rango de variabilidad de referencia (±2 tareas) derivado de mediciones de otros participantes (evidencia externa; el ruido propio de ARGOS no fue medido). Con una sola evaluación por configuración no se puede concluir que esas estrategias sean mejores ni peores.
3. **[Decisión de diseño] Un solo agente, con herramientas mínimas, fue la configuración elegida.** ARGOS usa 5 herramientas y localiza con `grep`/`sed`. La decisión de no usar multi-agente, herramientas de grafos de código como primer paso, ajuste de temperatura/top-p ni LoRA de uso de herramientas se apoyó en **investigación externa**, no en comparaciones experimentales propias: ARGOS no hizo ninguna comparación experimental entre arquitecturas. La evidencia externa citada: multi-agente sin ganancia medible (+1 tarea de 129, dentro del rango de variabilidad documentado por otros participantes — evidencia externa); herramientas de grafos como primer paso con File Hit@5 de 29.5% frente a BM25 65.1% en un estudio de otro participante (129 tareas); ajuste de temperatura/top-p dentro del rango de variabilidad documentado por otros participantes (evidencia externa); LoRA de uso de herramientas sin tasa de resolución medida.
4. **[Dato de configuración / riesgo identificado] El presupuesto de tiempo es un límite impuesto, no una causa de fallo demostrada.** 12 horas totales para ~120 tareas (~6 min/tarea). Cualquier mejora que alargara las sesiones podía hacer que el envío no puntuara nada, por lo que ARGOS se mantuvo en una configuración ajustada al presupuesto (20 llamadas, 5 min por tarea). Sin telemetría por tarea no se puede afirmar que el tiempo fuera el cuello de botella dominante de ARGOS: el límite es real, su papel como causa de los fallos observados no está medido.
5. **[Observación] El presupuesto de thinking era la palanca más barata en coste de cambio.** Los tokens de razonamiento cuentan dentro de `max_output_tokens`; con 2048 de salida y 1024 de thinking, el razonamiento consumía la mitad de la salida. Subirlo a 2048/4096 (v1.2) no mostró una mejora en la puntuación pública respecto de v1.1 (0.13, igual que v1.1; en privada, 0.10, también igual que v1.1). Al tratarse de una sola evaluación por configuración y de puntuaciones públicas redondeadas, el resultado no demuestra ausencia de efecto; únicamente indica que no se observó una mejora en esta prueba.
6. **[Método] Medir antes de modificar.** Cada envío llevó un solo cambio con un mecanismo declarado, y la auditoría verificó qué cambió realmente entre versiones. La diferencia entre lo que se cree que cambió y lo que cambió de hecho se documentó en cada paso (por ejemplo, la descripción de `agent.yaml` quedó desactualizada en v1.0, v1.1 y v1.2: sigue diciendo "v0.9").

### 7.3 Limitaciones conocidas

- **Sin trayectorias reales del agente.** Los preflights no ejecutan el agente en tareas de la competición; no hay llamadas a herramientas, archivos editados ni errores de ejecución real que auditar. No se puede reconstruir desde los notebooks en qué paso pierde cada tarea (localización, edición, verificación o presupuesto). Es la mayor laguna de evidencia.
- **Sin evidencia con Gemma 4 31B QAT para las estrategias de referencia.** Los números del estado del arte (SWE-bench y otros) son de modelos frontera (GPT-4/4o, Claude). Toda transferencia a ARGOS es hipótesis pendiente de validación.
- **Un solo envío por hipótesis no prueba nada con certeza.** Con 1 envío por día y puntuaciones que tardan 12–46 horas, solo ordena prioridades. Repetir una configuración es la única forma de medir el ruido, y no hubo envíos de sobra para eso.
- **La localización constituye un cuello de botella potencial respaldado por evidencia externa de participantes. No fue posible medir directamente su contribución al resultado de ARGOS.** Un estudio de un participante (114 tareas, 31B QAT) midió fusión de señales Hit@5 de 32.5%; los issues sin ancla léxica apenas 10.7%. ARGOS localiza solo con `grep`/`sed`. Sin trayectorias reales ni telemetría por tarea, no es posible medir cuánto de la puntuación de ARGOS se debe a la localización.
- **El contexto efectivo es 32K, no 256K.** El riesgo no es que no quepa el repositorio, sino que el agente llene el contexto con exploración irrelevante y desplace la información útil.

### 7.4 Alcance de este informe

- Este informe documenta la participación tal como ocurrió. No contiene el código del agente ni los datos de la competición (prohibido redistribuir los *Competition Data* a quien no haya aceptado las reglas).
- Los notebooks de envío (v0.8–v1.1) son privados en la cuenta jafs696. v1.2 no tiene notebook: se construyó a partir del ZIP de v1.1 con solo dos líneas cambiadas en `agent.yaml`.
- Nada de lo aquí documentado se ha publicado en GitHub. La publicación requiere aprobación expresa del autor.

---

## 8. Fuentes y evidencia

### 8.1 Kaggle (fuentes primarias)

- Leaderboard (privado por defecto): https://www.kaggle.com/competitions/gemma-4-developer-agent/leaderboard
- Leaderboard público: https://www.kaggle.com/competitions/gemma-4-developer-agent/leaderboard?tab=public
- Envíos (cuenta jafs696): https://www.kaggle.com/competitions/gemma-4-developer-agent/submissions
- Overview / premios: https://www.kaggle.com/competitions/gemma-4-developer-agent
- Reglas fundacionales: https://www.kaggle.com/competitions/gemma-4-developer-agent/rules
- Data tab: https://www.kaggle.com/competitions/gemma-4-developer-agent/data
- Notebook v0.8: https://www.kaggle.com/code/jafs696/argos-gemma4-official-submission-20261115
- Notebook v0.9: https://www.kaggle.com/code/jafs696/argos-v09-cpu-preflight-20261118
- Notebook v1.0: https://www.kaggle.com/code/jafs696/argos-v10-31b-cpu-preflight-20261121
- Notebook v1.1: https://www.kaggle.com/code/jafs696/argos-v11-red-green-cpu-preflight-20261124
- Correo de Kaggle "Competition winners announced", 4 de diciembre de 2026, 14:31 CST (comunicación oficial de Kaggle al participante).

### 8.2 Archivos locales (evidencia de trabajo)

Los archivos siguientes son evidencia de trabajo local (privada, conservada fuera del paquete entregable); se citan por nombre de archivo, sin rutas locales.

- `confirmacion-seleccion-final.pdf` — captura de la página de envíos de Kaggle, 2 de diciembre de 2026 (selección 2/2, puntajes públicos 0.17 y 0.13).
- `INFORME-INVESTIGACION-ARGOS-v1.2.md` — investigación estratégica y auditoría de v0.8–v1.1, 29 de noviembre de 2026.
- `INFORME-reglas-evaluacion-v1.2.md` — reglas oficiales y evaluación, 29 de noviembre de 2026.
- `INFORME-estado-del-arte-agentes-v1.2.md` — estado del arte de agentes de programación.
- `INFORME-INVESTIGACION-COMPARATIVA-v12.md` — experiencias de otros participantes.
- `investigacion-gemma-4-31b.md` — capacidades y limitaciones de Gemma 4 31B.
- `ARGOS_v12_submission.zip` — ZIP de v1.2 (2,272 bytes).
- `submission.zip` — ZIP de v1.1 (2,271 bytes).
- `argos-v11-in2.py` — transcripción completa de la celda In[2] del notebook v1.1.
- Archivos de auditoría locales (privados) — `agent.yaml` y `eval_config.yaml` exactos de v0.8, v0.9, v1.0 y v1.1.
- Nota personal con la cronología completa de la participación (archivo privado, conservado fuera del paquete entregable).

### 8.3 GitHub (lectura, sin modificaciones)

- Repositorio del agente: https://github.com/the-VanCartier-Authority/ARGOS (privado; contiene solo README, LICENSE, `.gitignore` y `.github` — no contiene el código del agente).
- Logotipo institucional: https://github.com/the-VanCartier-Authority/the-VanCartier-Authority/tree/main/assets — `banner-institucional.webp` (1440×420), usado en la portada de este informe (convertido a PNG en `assets/banner-institucional.png`).

### 8.4 Verificaciones realizadas para este informe (4 de diciembre de 2026)

- SHA-256 de `ARGOS_v12_submission.zip` y de `submission.zip` (v1.1) recalculados localmente: coinciden con los registrados al enviar.
- `agent.yaml` y `eval_config.yaml` de v0.8–v1.1 releídos de los archivos auditados: modelo, herramientas, temperatura, `top_p`, `max_output_tokens`, `thinking_budget`, `include_thoughts` y límites por tarea confirmados.
- Texto extraído de `confirmacion-seleccion-final.pdf`: confirma selección 2/2 y puntajes públicos 0.17 y 0.13.
- Resultado final verificado en Kaggle con la sesión jafs696 (navegador, 4 de diciembre de 2026, 17:55 CST): privado puesto 4,005/7,142, 0.13; público puesto 3,402, 0.17; top 3 privados 0.22, 0.21, 0.21; 18,847 inscritos, 71,720 envíos. Puntajes privados de los cinco envíos confirmados en la página de envíos: v0.8 0.03, v0.9 0.03, v1.0 0.13, v1.1 0.10, v1.2 0.10.

---

## 9. Anexo: hashes SHA-256 y datos de los ZIP

| Versión | Archivo local | Tamaño (bytes) | SHA-256 |
|---|---|---|---|
| v0.8 | — | — | `a060a2460f56a39b1f2473c255c82c003d87f334e0d6627c913d6f932833ad51` ¹ |
| v0.9 | — | — | `4a5f116d9778f9c9e17530959dee1d898c79239a437320e143a175d83c0803ae` ¹ |
| v1.0 | — | — | `42d91c4d5c3efddb8bc30b89e8a1f01baab9357fdca3866303789c2ddba9d3bd` ¹ |
| v1.1 | `files/submission.zip` | 2,271 | `15036efca9b3d741a44ca3c286b089fd1a1f75302f4c4286e3fd9bc15a580fbb` |
| v1.2 | `files/ARGOS_v12_submission.zip` | 2,272 | `24bdfb987b30ad089df3b0fe2b69ef77fbdaf33ea7f8d9b7252389f85c642288` |
| v1.2 (copia de subida) | `files/v12-upload/submission.zip` | 2,272 | `24bdfb987b30ad089df3b0fe2b69ef77fbdaf33ea7f8d9b7252389f85c642288` |

¹ Hashes de v0.8, v0.9 y v1.0 según la auditoría del 29 de noviembre de 2026. Los ZIP de esas tres versiones no se conservan localmente, por lo que estos hashes **no** se re-verificaron hoy; los de v1.1 y v1.2 sí se recalcularon localmente el 4 de diciembre de 2026 y coinciden.

Contenido de cada ZIP: `agent.yaml` + `eval_config.yaml`, únicamente.

### Datos de verificación del preflight v1.1

- Notebook: `argos-v11-red-green-cpu-preflight-20261124`, versión 1, privado.
- Ejecución: 1 minuto 11 segundos, resultado PASS.
- Salidas: `ARGOS_v11_candidate.zip` (2.27 kB), `ARGOS_v11_CPU_preflight.json` (4.71 kB).
- `candidate_sha256` igual al SHA-256 de v1.1 en la tabla anterior.
- `eval_config.yaml` idéntico en las 4 versiones auditadas (SHA-256 completo `0465aea7eded549e607c06206f47d71da38cf8a0cc6ea767761b29c4e5606ad0`, verificado localmente el 4 de diciembre de 2026). El ZIP de v1.2 contiene el mismo `eval_config.yaml` (hash idéntico verificado por diff directo).

---

## 10. Notas de revisión

![VCA AUTHORITY](assets/vca-icon.png)

- **Estado:** versión corregida del borrador del 4 de diciembre de 2026, para revisión del autor (José Antonio Flores Solano). La publicación en GitHub requiere su aprobación expresa. Nada de este informe se ha subido a ningún repositorio. Detalle de las correcciones en `CORRECTIONS.md`.
- **Método:** solo lectura. No se escribió en GitHub, no se hicieron envíos, no se modificó ningún repositorio. Los hashes se recalcularon localmente; los datos de Kaggle se verificaron en la sesión del usuario.
- **Criterio de redacción:** solo se afirma lo que las fuentes citadas sostienen. Lo no verificado se marca como tal en el texto y se lista a continuación.

### Datos no verificados / no disponibles

1. SHA-256 completos de los ZIP de v0.8, v0.9 y v1.0: se registran los hashes completos según la auditoría del 29 de noviembre de 2026 (§4.1 y §9), pero los ZIP no se conservan localmente y esos hashes no se re-verificaron hoy.
2. Hora exacta de envío de v0.8, v0.9 y v1.0: las horas registradas en §4.1 (19:55, 14:39 y 16:24 CST) proceden de los datos verificados de la participación; no constan en las fuentes locales consultadas para este informe.
3. Número exacto de tareas de la mitad pública del test set (~58 según el informe de investigación del 31 de octubre de 2026; la Data tab oficial solo dice "about 120 tasks, evenly divided"). El valor ~0.017 por tarea es aritmética, no cifra oficial.
4. Consecuencia exacta de exceder las 12 horas de ejecución (los participantes reportan que todo el envío falla; el overview no la establece).
5. Techo público de la competición: discrepancia sin resolver en las fuentes (0.24 frente a 0.29 según la fuente citada en la investigación).

### Discrepancias entre fuentes

1. **README del repositorio ARGOS en GitHub** (https://github.com/the-VanCartier-Authority/ARGOS): describe al agente como combinando "code graphs, semantic retrieval, automated debugging, and patch validation". Los envíos auditados no usan ninguna herramienta de grafos (`get_code_neighbors`, `search_similar_code`, `get_code_subgraph` ausentes) y localizan exclusivamente con `grep`/`sed` por `run_command`. La descripción del README no corresponde al agente enviado.
2. **Campo `description` de `agent.yaml` desactualizado:** v1.0, v1.1 y v1.2 siguen diciendo "ARGOS v0.9: behavioral reproduction before further source exploration"; la descripción de v0.8 dice "ARGOS v0.7". No afecta la puntuación.
3. **Envío de v1.2 sin etiqueta en Kaggle:** la página de envíos no muestra "v1.2" ni descripción; se identifica por fecha y hora exactas (1 de diciembre, 09:52:54 CST).
4. **Reglas de desempate de la selección final:** el criterio aplicado por el autor (empate 0.13 entre v1.1 y v1.2, prioridad temporal a favor de v1.1) coincide con la regla oficial de desempate (§7b: en caso de empate, gana el envío que entró primero). No hay contradicción; se documenta la coincidencia.

---

*Documento preparado el 4 de diciembre de 2026 por Muse (Meta), a partir de las fuentes citadas en la sección 8. The Van Cartier Authority.*
