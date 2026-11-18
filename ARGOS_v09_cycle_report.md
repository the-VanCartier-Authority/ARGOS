# ARGOS | Ciclo v0.8 a v0.9

Corte: 2026-11-18T14:42:41.718726-06:00 · 2026-11-18T20:42:41.718726+00:00 UTC.

**Segundo envío oficial recibido: 58524819. Estado observado: PENDING. Puntuación pública: No disponible todavía. Objetivo >0.06 pendiente de evaluación oficial; no se atribuye mejora de puntuación.**

## Resultado de la única prueba privada v0.8

Notebook privado [versión 1](https://www.kaggle.com/code/jafs696/argos-v08-private-fastapi15589-20261118/1), COMPLETE. Una invocación de `Evaluator.evaluate_task`, protegida por marcador de ejecución exclusiva; ninguna repetición GPU. Se ejecutó `fastapi_15589`, base `22b02e26f9e8c7e32bd8266e2b0ebe8bb3a0db2b`, Gemma 4 12B, cuatro NVIDIA L4 y TP=4. El ZIP coincide con el recibido en el primer envío 58410267; sus miembros permanecieron intactos antes y después.

| Medida | v0.7 histórica | v0.8 privada actual |
| --- | ---: | ---: |
| Duración del evaluador | 233.768 s | 182.989 s |
| Llamadas LLM contabilizadas | 16 | 22 |
| Herramientas ejecutadas de 20 | 11 | 20 |
| Solicitudes de herramientas en ATIF | 11 | 21 |
| Generaciones con 2048 tokens | 5 | 1 |
| Avisos de continuación | 4 | 0 |
| Ediciones | 0 | 0 |
| Invocaciones submit_patch | 0 | 0 |
| Parche | 0 bytes | 0 bytes |
| Pruebas ejecutadas | 0 | 0 |
| test_exit_code | -1 | -1 |
| resolved | false | false |
| Cierre observado | Avisos consecutivos tras saturación | Presupuesto de herramientas agotado |

Las 20 llamadas ejecutadas de v0.8 fueron lecturas mediante grep/sed. El evento 21, paso ATIF 23, recibió `BudgetExceeded`: no representa una ejecución adicional. El paso 24 es la única generación saturada y sucede después del agotamiento del presupuesto. La traza termina en 25 pasos, pero el último evento de salida no añade una llamada LLM contabilizada. Tokens de prompt/completado: v0.7 111950/15315; v0.8 172439/9919. El ajuste redujo las saturaciones observadas y permitió más exploración, sin producir una edición.

## Cuello de botella y evidencia

La causa operativa dominante es explorar sin contrastar una hipótesis de comportamiento. Tras localizar código relevante, el agente continúa revisando constructores y utilidades y especula sobre datos de ejecución sin ejecutar ninguna comprobación. Los pasos 19 y 22 repiten exactamente un grep; el paso 23 lo vuelve a solicitar y es rechazado. El paso 21 reabre líneas ya incluidas en el paso 14. Ninguna llamada localiza o ejecuta pruebas. El aviso de diez herramientas restantes aparece en el paso 12 y tampoco provoca el cambio de fase.

Esto fundamenta intervenir en la política de trabajo. Una comparación de una corrida por versión, con temperatura 0.2 y sin semilla fijada, no establece causalidad estadística ni rendimiento general en tareas ocultas.

No aparece `No LlmAgent model available for event compaction summarizer`, pero tampoco hay eventos de compactación observados: la ruta del resumidor sigue sin validación dinámica. Existe un aviso de `ensurepip` no disponible con continuación en un entorno sin pip; no explica por sí solo el fracaso de transición porque no se intentó ninguna prueba.

## Única intervención conductual en v0.9

Se reemplaza la instrucción por un procedimiento de observación, reproducción, edición, verificación y envío. Tras como máximo cuatro inspecciones de fuente, la siguiente llamada debe ejecutar una prueba focalizada o una aserción con datos reales. Solo se permiten dos inspecciones adicionales para contestar preguntas surgidas del experimento. Se reservan llamadas para editar, repetir la comprobación y revisar el diff. Los scripts temporales van en /tmp. Se conserva la prohibición de modificar pruebas, configuración protegida o harness y se evita forzar parches especulativos.

Es una política declarativa en el prompt, **no un límite impuesto por el harness**. CPU acredita su aceptación y compilación, no que Gemma vaya a obedecerla. No se ha ejecutado una prueba GPU privada de v0.9. La prueba competitiva autorizada será la evidencia funcional agregada.

El único campo de comportamiento cambiado es `instruction`; `description` actualiza la etiqueta de versión. No se incorporan identificadores de tarea, rutas de solución ni un parche conocido. Se conserva el mismo modelo permitido, cinco herramientas, temperature=0.2, top_p=0.95, thinking_budget=1024, include_thoughts=true, max_output_tokens=2048 y límites 20 llamadas/5 minutos/50 turnos. `eval_config.yaml` es idéntico byte a byte.

## Preflight oficial CPU y reglas

[Notebook privado CPU v1](https://www.kaggle.com/code/jafs696/argos-v09-cpu-preflight-20261118/1): COMPLETE. `validate_directory=PASS`, `compile_submission=PASS`. Python 3.12.13, google-adk 1.36.1, google-genai 2.11.0, adk-submission 0.2.13, swegemma 0.2.11, adk-eval-core 0.1.0. Se verificaron hashes de los cinco wheels. El registro de compilación usa herramientas inertes con nombres correctos y un registro de modelo sin inferencia; no se alteran las bibliotecas oficiales.

ZIP de 1866 bytes, CRC válido, exactamente `agent.yaml` y `eval_config.yaml` en la raíz, sin entradas de directorio ni enlaces. SHA-256:

- v0.8 conservada: `a060a2460f56a39b1f2473c255c82c003d87f334e0d0627c913d6f932833ad51`.
- v0.9 validada y recibida: `4a5f116d9778f9c9e17530959dee1d898c79239a437320e143a175d83c0803ae`.
- ATIF v0.8: `e1a185e5392af1fecc93a1de040977be209e90628aadf884260360a81ca73f74`.
- ATIF v0.7: `d2dbd48db05054a38e9521b70970469edde8cf5490276e691f470dfbfb27555d`.

[Anuncio oficial de modelos permitidos](https://www.kaggle.com/competitions/gemma-4-developer-agent/discussion/748287) y HARNESS_README vigente confirman 12B QAT. La página de reglas permite un envío diario. Se mantiene un solo modelo base, ejecución offline y código del harness intacto. Los hashes y rutas de código inspeccionado están en `source_fingerprints.json`.

## Segundo envío oficial

| Dato | Evidencia |
| --- | --- |
| Cuenta | jafs696 |
| Submission ID | 58524819 |
| Notebook de origen | argos-v09-cpu-preflight-20261118, versión 1 |
| Recibido UTC | 2026-11-18T20:39:15.643000+00:00 |
| Recibido Ciudad de México | 2026-11-18T14:39:15.643000-06:00 |
| Última consulta UTC | 2026-11-18T20:42:10.771116+00:00 |
| Estado oficial | PENDING |
| Score público | No disponible todavía |
| Score privado | No disponible |
| Error del evaluador | Ninguno reportado |
| Paquete descargado del submission | 1866 bytes, idéntico al candidato y a la salida CPU |
| Cupo tras envío | 1 usados hoy, 0 disponibles, 2 históricos |

El API no expone una fecha de última modificación de estado en esta respuesta; `verified_at_utc` es la consulta, no una fecha de finalización inventada. Mientras permanezca PENDING no acredita evaluación completada ni tarea resuelta. Un notebook COMPLETE solo acredita su propia ejecución.

Un marcador exclusivo y el historial autenticado se comprobaron antes del único comando de envío. No se repitió el envío. El registro se encuentra en `submission-v09-acknowledged.json`, la evolución en `submission-v09-status-timeline.jsonl` y la coincidencia del ZIP recibido en `received-package-verification.json`.

## Criterios de aceptación y decisión posterior

La aceptación estructural y la recepción oficial ya están demostradas. La aceptación funcional requiere observar un experimento temprano, una edición válida con diff pertinente, repetición de la prueba y submit_patch, sin agotar el presupuesto en lecturas. La aceptación competitiva exige score público estrictamente mayor que 0.06. Objetivo >0.06 pendiente de evaluación oficial; no se atribuye mejora de puntuación.

v0.8 sigue como referencia competitiva COMPLETE con 0.06, ID 58410267; no se cambió su paquete ni su selección final. No se alteró main (`e968d4afb1d9df269614bb18e252c14cf9c1b211`). Los archivos del ciclo se registran en la rama `experiment/argos-v09-reproduction-20261118`. No se preparó una v1.0 ni otro envío.
