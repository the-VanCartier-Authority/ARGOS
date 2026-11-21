# ARGOS v1.0 | Experimento exclusivo con Gemma 4 31B

Corte: 2026-11-21T16:25:49.921859-06:00 · UTC 2026-11-21T22:25:49.921859+00:00.

**Tercer envío oficial: 58689380. Estado observado: PENDING. Puntuación pública: No disponible. Objetivo >0.08 pendiente de evaluación; recepción confirmada no equivale a evaluación completada.**

## Resultado de v0.9 y selección de base

| Versión | Submission ID | Modelo | Estado consultado | Score público | Score privado | Error |
| --- | --- | --- | --- | ---: | --- | --- |
| v0.8 | 58410267 | 12B QAT W4A16 | COMPLETE | 0.06 | No disponible | Ninguno |
| v0.9 | 58524819 | 12B QAT W4A16 | COMPLETE | 0.08 | No disponible | Ninguno |

Ambos registros se consultaron por ID con autenticación de la cuenta jafs696 y se contrastaron con el historial oficial del concurso. La consulta de v0.9 fue a 2026-11-21T22:19:17.534319+00:00. Kaggle no expuso una fecha de última modificación/finalización; la fecha anterior es la de la consulta. El resultado COMPLETE, score 0.08 y ausencia de error acreditan una evaluación oficial completada. No identifican qué tareas individuales resolvió el agente.

Se seleccionó **v0.9**, el mayor score público oficialmente evaluado: mejora de 0.02 puntos absolutos respecto a v0.8. La descarga nueva del envío 58524819 coincide byte a byte con el paquete original de 1866 bytes. Las dos versiones anteriores se conservan sin modificaciones. El campo `total_bytes` del API después de evaluar no coincide con el tamaño del ZIP descargado; se conserva su valor bruto y los tamaños/hashes del paquete se miden directamente, sin reinterpretar ese metadato.

## Única intervención experimental

```diff
-model: gemma-4-12b-it-qat-w4a16-ct
+model: gemma-4-31b-it-qat-w4a16-ct
```

La comparación semántica detecta solo `model`; la sustitución inversa recupera exactamente todos los bytes originales de agent.yaml. eval_config.yaml sigue idéntico. Se conservan también nombre, descripción, instrucciones completas, output_key y herramientas. La denominación v1.0 consta en el paquete, expediente y recibo; la descripción heredada se mantiene para evitar un segundo cambio.

| Configuración conservada | Valor |
| --- | --- |
| Herramientas | run_command, edit_file, write_file, get_status, submit_patch |
| temperature / top_p | 0.2 / 0.95 |
| max_output_tokens | 2048 |
| thinking_budget / include_thoughts | 1024 / true |
| max_tool_calls | 20 |
| max_time_minutes | 5 |
| max_turns | 50 |

No se ejecutó una prueba privada de FastAPI ni otra evaluación GPU privada en este ciclo. No se ajustaron el harness, los parsers, las instrucciones, los límites ni el runtime. No se entrenó ni adjuntó un adaptador.

## Compatibilidad y validación oficial CPU

El HARNESS_README descargado del concurso confirma `gemma-4-31b-it-qat-w4a16-ct` como modelo permitido y predeterminado del starter kit. Se utiliza un único modelo base, sin mezclas. La documentación mantiene servicio vLLM con cuatro L4, TP=4, max_model_len=32768 y parsers gemma4 para herramientas y razonamiento. Los parámetros conservados están dentro de los límites publicados.

[Notebook privado CPU, versión 1](https://www.kaggle.com/code/jafs696/argos-v10-31b-cpu-preflight-20261121/1): **COMPLETE**. `validate_directory=PASS`, `compile_submission=PASS`. Python 3.12.13; paquetes oficiales: adk-submission 0.2.13, google-adk 1.36.1, google-genai 2.11.0, swegemma 0.2.11, adk-eval-core 0.1.0. Los cinco wheels se verificaron por SHA-256 antes de instalarse desde el wheelhouse offline.

El registro de compilación confirma `openai/gemma-4-31b-it-qat-w4a16-ct`, instrucción completa idéntica a la base y configuración de generación idéntica. La compilación usa funciones inertes con los nombres de las herramientas y no realiza inferencia. El ZIP tiene CRC válido y exactamente agent.yaml y eval_config.yaml en la raíz, sin entradas de directorio ni enlaces. La validación CPU demuestra compatibilidad estructural y enlace del modelo; no mide la carga GPU, velocidad o capacidad de reparación del 31B. Esas propiedades quedan bajo evaluación oficial.

## Recepción del tercer envío

| Dato | Valor |
| --- | --- |
| Cuenta | jafs696 |
| Submission ID | 58689380 |
| Fuente | argos-v10-31b-cpu-preflight-20261121 / versión 1 |
| Recibido UTC | 2026-11-21T22:24:40.693000+00:00 |
| Recibido Ciudad de México | 2026-11-21T16:24:40.693000-06:00 |
| Estado | PENDING |
| Puntuación pública | No disponible |
| Puntuación privada | No disponible |
| Error reportado | Ninguno |
| Verificado UTC | 2026-11-21T22:25:04.629409+00:00 |
| Paquete recibido y descargado | 1867 bytes, idéntico al candidato y salida CPU |
| Cupo tras el envío | 1 usado hoy UTC, 0 disponible, 3 históricos |

Antes del único comando de envío se comprobó de nuevo que solo existían los dos envíos anteriores, ambos COMPLETE, y que había 1 cupo libre hoy UTC. Un marcador exclusivo impide relanzar la operación. La aceptación devolvió un ID real; se descargó el paquete por ese ID y se cotejó exactamente. No se realizó un cuarto envío ni se cambió la selección de finalistas.

## Identidad y conservación

| Artefacto | SHA-256 |
| --- | --- |
| v0.8 original, ID 58410267 | a060a2460f56a39b1f2473c255c82c003d87f334e0d0627c913d6f932833ad51 |
| v0.9 original/base, ID 58524819 | 4a5f116d9778f9c9e17530959dee1d898c79239a437320e143a175d83c0803ae |
| v1.0 validado y recibido | 42d91c4d5c3efddb8bc30b89e8a1f01baab9357fdca3866303789c2ddba9d3bd |
| Instrucción conservada | f265d2a09ac68477f5963dd46305a0aa837c1ab1d49d03e12bee77db1596acf8 |
| eval_config.yaml conservado | 0465aea7eded549e607c06206f47d71da38cf8a0cc6ea767761b29c4e5606ad0 |
| HARNESS_README oficial inspeccionado | 445000219b803942c469391ec8b69791a31e9cec2f934738c767e34b5ca0aa1f |

main permanece en `e968d4afb1d9df269614bb18e252c14cf9c1b211`. Los cambios se registran en `experiment/argos-v10-31b-20261121`, derivada de la rama del ciclo anterior. El expediente conserva los candidatos v0.8/v0.9/v1.0, selección de base, diff de una línea, registros autenticados, hashes, notebook fuente, metadatos, logs CPU y recibos. No hay una nueva traza ATIF privada porque este ciclo no ejecutó inferencia privada.

## Decisión competitiva

v0.9, con 0.08, es la mejor versión oficialmente evaluada de partida. El criterio de éxito de v1.0 es un score público estrictamente mayor que 0.08. Objetivo >0.08 pendiente de evaluación; recepción confirmada no equivale a evaluación completada. Los resultados agregados no se presentan como resolución de fastapi_15589. No se altera el experimento ni se duplica un envío pendiente.

Fuentes oficiales: [modelos admitidos](https://www.kaggle.com/competitions/gemma-4-developer-agent/discussion/748287), [reglas y límite diario](https://www.kaggle.com/competitions/gemma-4-developer-agent/rules), HARNESS_README incluido con hash y [historial de envíos](https://www.kaggle.com/competitions/gemma-4-developer-agent/submissions).
