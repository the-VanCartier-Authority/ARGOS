# ARGOS | Resumen ejecutivo acumulativo

Corte: 2026-11-21T16:25:49.921859-06:00 · UTC 2026-11-21T22:25:49.921859+00:00.

**v0.9 ya evaluado: COMPLETE, público 0.08. v1.0 enviado oficialmente con ID 58689380, estado PENDING, score público No disponible.**

| Versión | Submission ID | Modelo | Estado consultado | Score público | Score privado | Error |
| --- | --- | --- | --- | ---: | --- | --- |
| v0.8 | 58410267 | 12B QAT W4A16 | COMPLETE | 0.06 | No disponible | Ninguno |
| v0.9 | 58524819 | 12B QAT W4A16 | COMPLETE | 0.08 | No disponible | Ninguno |
| v1.0 | 58689380 | 31B QAT W4A16 | PENDING | No disponible | No disponible | Ninguno reportado |

La base de v1.0 es v0.9, la mejor oficialmente evaluada al seleccionar el candidato. La única intervención es sustituir 12B por `gemma-4-31b-it-qat-w4a16-ct`; todos los demás bytes del agente y de eval_config.yaml se conservan. Herramientas, instrucciones, parámetros 2048/1024 y presupuestos 20 llamadas/5 min/50 turnos son idénticos. No hubo una nueva prueba privada de FastAPI ni otra inferencia privada.

Validación oficial CPU: validate_directory PASS, compile_submission PASS y notebook v1 COMPLETE. El compilador enlazó 31B y preservó la instrucción y configuración completa. Candidato de 1867 bytes; SHA-256 `42d91c4d5c3efddb8bc30b89e8a1f01baab9357fdca3866303789c2ddba9d3bd`. El paquete recibido de Kaggle coincide byte a byte.

Tercer envío recibido: 2026-11-21T16:24:40.693000-06:00. Última consulta: 2026-11-21T22:25:04.629409+00:00. Cupo tras envío: 1 usado, 0 disponible hoy UTC; 3 envíos históricos. main intacta en e968d4afb1d9df269614bb18e252c14cf9c1b211. Candidatos anteriores conservados.

Objetivo >0.08 pendiente de evaluación; recepción confirmada no equivale a evaluación completada. La recepción, la evaluación completada y la resolución individual de tareas siguen registradas como hitos distintos. El API no expone la hora de cambio de estado. Las puntuaciones públicas no identifican qué tareas específicas se resolvieron.

- [Informe del ciclo v1.0](https://github.com/the-VanCartier-Authority/ARGOS/blob/experiment/argos-v10-31b-20261121/ARGOS_v10_cycle_report.md)
- [Notebook CPU v1.0](https://www.kaggle.com/code/jafs696/argos-v10-31b-cpu-preflight-20261121/1)
- [Historial oficial](https://www.kaggle.com/competitions/gemma-4-developer-agent/submissions)

---

## Historial conservado: corte anterior a la consulta del 21 de noviembre

# ARGOS | Resumen ejecutivo acumulativo

Corte: 2026-11-18T14:44:07.025059-06:00 · UTC 2026-11-18T20:44:07.025059+00:00.

**ARGOS v0.9 enviado oficialmente con ID 58524819. Estado PENDING; score público No disponible todavía. Objetivo >0.06 pendiente de evaluación oficial; no se atribuye mejora de puntuación.**

| Hito | Resultado verificable |
| --- | --- |
| Línea base v0.8 | ID 58410267, COMPLETE, público 0.06, paquete original intacto |
| Única prueba privada v0.8 | fastapi_15589, Gemma4 12B, 4 L4, 182.989 s, resolved=false |
| Diagnóstico comparado | Saturaciones 5→1; herramientas ejecutadas 11→20; ediciones 0→0; parche vacío; pruebas 0 |
| Cuello de botella | Exploración sin ejecutar una hipótesis, seguida de agotamiento de herramientas |
| Cambio v0.9 | Únicamente política de instrucción: reproducción ejecutable antes de seguir leyendo; reserva para editar/verificar |
| Validación v0.9 | validate_directory PASS, compile_submission PASS; notebook CPU v1 COMPLETE |
| Envío recibido | ID 58524819; 2026-11-18T14:39:15.643000-06:00; ZIP descargado idéntico, 1866 bytes |
| Evaluación completada v0.9 | No confirmada; PENDING |
| Tarea privada resuelta | No. v0.8 fastapi_15589 terminó false; no hubo GPU privada v0.9 |
| Puntuación pública v0.9 | No disponible todavía |
| Puntuación privada v0.9 | Sin dato disponible |
| Error evaluador v0.9 | Ninguno reportado |
| Cupo UTC tras envío | 1 de 1 usados, 0 disponibles |
| main | Sin cambios, e968d4afb1d9df269614bb18e252c14cf9c1b211 |

Recibido, evaluado y resuelto son hitos distintos. El nuevo ID y la descarga exacta prueban recepción; PENDING es el estado observado a 2026-11-18T20:42:56.501226+00:00. No se atribuye resolución de una tarea individual a partir de un score agregado. El API no entrega una fecha de actualización de estado.

La política de v0.9 es una hipótesis de mejora generalizable; su compilación CPU no demuestra obediencia del modelo. No hay cambios de modelo, herramientas, generación, presupuestos o harness. El error histórico del resumidor no se observó y la compactación no quedó ejercitada.

- [Informe completo](https://github.com/the-VanCartier-Authority/ARGOS/blob/experiment/argos-v09-reproduction-20261118/ARGOS_v09_cycle_report.md)
- [Única corrida privada v0.8](https://www.kaggle.com/code/jafs696/argos-v08-private-fastapi15589-20261118/1)
- [CPU v0.9](https://www.kaggle.com/code/jafs696/argos-v09-cpu-preflight-20261118/1)
- [Historial oficial](https://www.kaggle.com/competitions/gemma-4-developer-agent/submissions)

---

## Historial conservado: corte anterior al ciclo v0.9

# ARGOS | Resumen ejecutivo

**Primer envío oficial evaluado · Submission ID 58410267 · Puntuación pública 0.06**

| Dato | Registro |
| --- | --- |
| Competición | Google Gemma 4 Developer Agent |
| Candidato | ARGOS v0.8 · Gemma 4 12B · thinking_budget=1024 |
| Fecha de recepción | 15/11/2026 19:55:44, hora de Ciudad de México · 16/11/2026 01:55:44 UTC |
| Notebook | Privado, versión 2, ejecución completa en CPU |
| Preflight oficial | validate_directory PASS y compile_submission PASS |
| Recepción del envío | Confirmada. Kaggle asignó el ID y el ZIP descargado coincidió byte a byte. |
| Estado de la evaluación oficial | COMPLETE, confirmado desde una consulta autenticada. |
| Tarea resuelta | La puntuación pública acredita resultados en el agregado del concurso. Kaggle no identificó tareas individuales. La única corrida privada de fastapi_15589 registrada en este resumen fue v0.7 y terminó con resolved=false. |
| Puntuación pública | 0.06 |
| Puntuación privada | Sin dato disponible en la respuesta autenticada. |
| Errores del evaluador | Ninguno reportado para el envío. |
| Cupo de Kaggle, 17/11/2026 UTC | 1 disponible, 0 usados en el día. 1 envío histórico. |
| Consulta autenticada | 16/11/2026 18:30:11, Ciudad de México · 17/11/2026 00:30:11 UTC. |
| Hora de cambio a COMPLETE | Kaggle no devolvió una marca de tiempo de cambio de estado. La última observación anterior fue PENDING el 16/11/2026 a las 01:58:50 UTC. |

Kaggle devolvió el identificador y permitió descargar el paquete recibido. Sus **2051 bytes** coinciden con la salida del notebook y con el ZIP v0.8 de origen. El paquete contiene agent.yaml en la raíz y eval_config.yaml. Su SHA-256 es a060a2460f56a39b1f2473c255c82c003d87f334e0d0627c913d6f932833ad51.

La primera versión del notebook falló al importar la lista de modelos. La versión 2 comprobó el modelo con la lista publicada en HARNESS_README.md y ejecutó ambos validadores con los archivos del candidato intactos.

- [Mis envíos en Kaggle](https://www.kaggle.com/competitions/gemma-4-developer-agent/submissions)
- [Notebook privado, versión 2](https://www.kaggle.com/code/jafs696/argos-gemma4-official-submission-20261115/2)
- [Recibo y ZIP del primer envío](https://chatgpt.com/library?file_id=libfile_9715a26ffddc81918c5ad5668234aca4&account_id=personal)
- [Registro de la consulta autenticada y el cupo](https://github.com/the-VanCartier-Authority/ARGOS/actions/runs/43988108115)

## Antecedente v0.7

**15 de noviembre de 2026 · Dictamen** Preflight oficial aprobado. La tarea GPU quedó sin resolver y la compactación sigue pendiente de validación dinámica.

| Hito | Evidencia |
| --- | --- |
| Acceso efectivo | GitHub permitió leer el repositorio privado y el commit de `main`. Kaggle permitió recuperar notebooks privados, acceder al wheelhouse y ejecutar dos notebooks privados. |
| CPU v0.7 | `validate_directory` y `compile_submission` dieron **PASS** en el notebook v2 con Python 3.12.13. Raíz `LlmAgent`, modelo Gemma 4 12B, cinco herramientas compiladas y hashes de entrada y salida iguales. |
| GPU v0.7 | Una evaluación de `fastapi_15589` con Gemma 4 12B y cuatro NVIDIA L4. **233.77 s**, 16 llamadas al modelo y 11 de 20 llamadas a herramientas. |
| Compactación | El error de v0.6 no se reprodujo. La traza registró cero eventos de compactación. |
| Entrega del agente | **0 ediciones, 0 invocaciones de `submit_patch`, parche de 0 bytes y 0 pruebas ejecutadas**. El evaluador devolvió `test_exit_code=-1` y `resolved=false`. |

## Qué detuvo la corrida

Las 11 llamadas fueron consultas de código con `run_command`. Cinco respuestas alcanzaron el máximo de 2,048 tokens de salida. El harness emitió cuatro avisos de continuación en total y terminó tras tres consecutivos, con nueve llamadas a herramientas aún disponibles. Este es el bloqueo observado en v0.7. En v0.6 la misma tarea terminó tras 14 consultas con el error de inicialización del resumidor.

## Control del experimento

El ZIP se cotejó con el SHA-256 de Manus `ae5739df3a0350151286db3244f65de6c0c4f94c0c4ce455bc62ed8b61d86aca`. La copia histórica CPU del 6 de noviembre ya tenía PASS para los mismos hashes. La encontré tras obtener acceso autenticado y reproduje el PASS con el ZIP adjunto.

La primera versión del notebook CPU falló en una comprobación auxiliar porque los cinco stubs de compilación compartían el mismo nombre Python. Corregí sus nombres en el notebook v2 con los mismos bytes del candidato. GitHub se usó en solo lectura y `main` se verificó en `e968d4afb1d9df269614bb18e252c14cf9c1b211`. En ese corte, el registro contenía cero envíos oficiales y una versión del notebook GPU.

## Auditoría posterior de razonamiento

La captura CPU confirmó que ADK y LiteLLM envían el presupuesto solicitado a vLLM. v0.8 ajusta únicamente thinking_budget a 1,024 dentro de una salida máxima de 2,048. La evaluación oficial de esa configuración terminó con 0.06 público. El resultado agregado deja abierta la causa del avance y el comportamiento específico en fastapi_15589.

## Referencias de ejecución

- [Preflight CPU histórico, 6 de noviembre](https://www.kaggle.com/code/jafs696/argos-v0-7-single-root-compaction-cpu-preflight)
- [Preflight CPU Work, versión 2](https://www.kaggle.com/code/jafs696/argos-v0-7-work-cpu-preflight/2)
- [Evaluación GPU Work, versión 1](https://www.kaggle.com/code/jafs696/argos-v0-7-work-gpu-fastapi-15589/1)
- El expediente adjunto reúne los notebooks fuente, el resultado y logs del CPU, la traza ATIF, el resultado GPU, la comparación histórica y el manifiesto SHA-256.

## Transición de exploración a edición

La traza de v0.7 contiene **10 consultas de lectura antes de la primera salida saturada**, en el paso 13. La última lectura ocurrió en el paso 15. En total hubo **11 lecturas, 0 ediciones y 5 de 16 generaciones en el techo**. Esto documenta dos problemas medibles. La transición a escribir ya faltaba antes del primer corte de salida. Los cortes posteriores agotaron los avisos consecutivos del harness. El ajuste de 1,024 en v0.8 actúa sobre el segundo problema. El 0.06 público establece una referencia competitiva y el agregado de Kaggle carece de una traza por tarea. [Registro de tokens de v0.7](https://chatgpt.com/library?file_id=libfile_b85a9f736e308191b3cf93405c2d8b4f&account_id=personal)

**Próxima comprobación privada propuesta.** Repetir fastapi_15589 con el ZIP v0.8 ya enviado, el mismo modelo y los mismos límites. Medir llamadas de lectura antes de la primera edición, estado de la respuesta de edit_file o write_file, diff pertinente, resultado de la prueba focalizada y resolved. La meta de transición es una edición válida dentro de las primeras seis llamadas contadas, cuando la evidencia identifique el archivo, el símbolo y el comportamiento esperado. Medir por separado como máximo una salida saturada y cero cierres por avisos consecutivos.

Si baja la saturación y las ediciones siguen en cero, la intervención siguiente debe actuar sobre la decisión de editar. Evaluar en una rama un único cambio de instrucción que, cuando ya disponga de evidencia suficiente, lleve al agente de la localización a un diff mínimo y una prueba focalizada. Si la evidencia sigue incompleta al llegar a la sexta llamada, registrar qué falta y permitir solo una lectura dirigida antes de concluir ese intento. Comparar los eventos de edición y validación frente a la corrida de v0.8. La disponibilidad de cupo queda registrada como dato operativo. Un nuevo envío requiere mejora identificable o justificación técnica documentada.

## Registro autenticado

Consulta de solo lectura en el entorno de GitHub Actions ya configurado para ARGOS. El envío se encontró en el historial autenticado y se consultó por ID. El rótulo COMPLETE y el score público acreditan que el evaluador procesó el envío. [GitHub Actions, ejecución 43988108115](https://github.com/the-VanCartier-Authority/ARGOS/actions/runs/43988108115)

```json
{
  "submission_id": 58410267,
  "authenticated_history_match": true,
  "file_name": "submission.zip",
  "status": "COMPLETE",
  "submitted_at_utc": "2026-11-16T01:55:44.197000+00:00",
  "observed_at_utc": "2026-11-17T00:30:11.436053+00:00",
  "observed_at_mexico_city": "2026-11-16T18:30:11.436053-06:00",
  "kaggle_update_fields": {},
  "public_score": "0.06",
  "private_score": null,
  "evaluator_error": null,
  "quota_utc_day": "2026-11-17",
  "submissions_today": 0,
  "lifetime_submissions": 1,
  "remaining_today": 1,
  "limited_by_total": false
}
```

