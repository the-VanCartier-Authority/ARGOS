# Cambios de la segunda revisión — Documentación VVC ARGOS

**Fecha:** 5 de diciembre de 2026
**Ámbito:** trabajo DOCUMENTAL ÚNICAMENTE. No se tocó GitHub (ni commits, ni
push, ni PRs, ni ediciones de archivos del repositorio), no se publicó nada,
no se modificaron código, notebooks ni paquetes de envío, y no se alteraron
los originales (el informe original y los archivos de trabajo locales, privados) ni los archivos de auditoría locales (privados).
**Directorio de trabajo:** carpeta local de preparación (privada).

Esta revisión (revisión 2) completa los puntos 1 y 2 que dejaron pendientes
las revisiones anteriores y añade la comprobación de coherencia cruzada
(punto 4). La subida a Dropbox (punto 3) se documenta en el MANIFEST.md.

## 1. Archivos modificados

### 1.1 Retirada de datos personales del informe corregido (punto 1)

- **`docs/competition/FINAL-REPORT.md`** — línea 331. La cita del correo de
  Kaggle "Competition winners announced" (4 de diciembre de 2026, 14:31 CST)
  ya no contiene el identificador de correo ni la dirección de correo del participante.
  Antes: la cita reproducía ambos valores. Después: la cita termina en
  "(comunicación oficial de Kaggle al participante)". Los valores retirados
  no se reproducen en ningún documento de esta revisión.
- **`docs/competition/FINAL-REPORT.html`** — regenerado a partir del
  `FINAL-REPORT.md` corregido.
- **`docs/competition/FINAL-REPORT.pdf`** — regenerado con WeasyPrint 70.0 a
  partir del HTML: 22 páginas A4, 568,204 bytes.
- **`MANIFEST.md`** — la nota de la línea 45 (sección "Secretos/datos
  privados") se reescribió sin los valores retirados; usa "[dato retirado]".
  En esta revisión el manifiesto se actualiza además con los checksums
  recalculados de todos los archivos (21 entradas).
- **`docs/evidence/EVIDENCE.md`** — constancia añadida (línea 82): la cita
  original incluía el identificador de correo y la dirección de correo del
  participante; ambos datos fueron retirados del paquete público en la
  segunda revisión y la cita original con los valores se conserva únicamente
  en el archivo privado (el informe original, conservado fuera del paquete entregable).

Verificación del punto 1: 0 ocurrencias del identificador de correo, de la dirección de
correo y del nombre del proveedor de correo en el texto extraído del PDF, en el MD y en el HTML; 0
ocurrencias en toda la preparación excluyendo
`FINAL-REPORT-DRAFT-ORIGINAL.md`. Las frases erróneas de la primera revisión
siguen en 0 ocurrencias.

### 1.2 Nota de procedencia de la licencia (punto 2, creado y corregido)

- **`docs/governance/LICENSE-NOTE.md`** — archivo nuevo (5,456 bytes
  antes de la corrección de esta revisión). Procedencia verificada en GitHub
  (solo lectura): el archivo `LICENSE` del repositorio contiene el texto
  completo de la Apache License 2.0, con el apéndice sin rellenar, e
  introducido en el commit inicial
  `86162bebe39d3a9533b1764e3485713252d7b2fd` del 19 de octubre de 2026 por
  Vladimir Van Cartier.
- **Corrección aplicada en esta revisión (línea 48):** la tabla de
  procedencia del commit inicial reproducía el correo de autor del commit
  en GitHub, una dirección de correo personal distinta de la retirada en el
  punto 1. Antes: la celda de autor mostraba el nombre y esa dirección.
  Después: la celda muestra el nombre del autor y "[dato retirado]". El
  nombre del autor se conserva porque es público en GitHub. La dirección
  retirada no se reproduce en ningún documento de esta revisión.
- Era la única ocurrencia restante del nombre del proveedor de correo en la preparación excluyendo
  `FINAL-REPORT-DRAFT-ORIGINAL.md`. Verificación final:
  la búsqueda insensible a mayúsculas del nombre del proveedor de correo en toda la preparación excluyendo
  `FINAL-REPORT-DRAFT-ORIGINAL.md` da **0 ocurrencias**.

## 2. Archivos sin cambios

No se modificaron en esta revisión:

- `README.md`
- `assets/argos-architecture.svg`
- `docs/architecture/ARCHITECTURE.md`
- `docs/competition/CORRECTIONS.md`
- `docs/competition/build-final.py` y `docs/competition/.build.py`
- `docs/competition/assets/banner-institucional.png`,
  `docs/competition/assets/vca-banner.png`,
  `docs/competition/assets/vca-icon.png`
- `docs/evidence/EVIDENCE.md` — salvo la constancia del §1.1 (único cambio)
- `docs/experiments/EXPERIMENT-LOG.md`, `docs/experiments/FINDINGS.md`,
  `docs/experiments/VERSION-HISTORY.md`
- `docs/governance/DECISIONS.md`, `docs/governance/ROADMAP.md`
- `docs/competition/FINAL-REPORT-DRAFT-ORIGINAL.md` — sin cambios por
  diseño (véase §3).

## 3. Exclusión de `FINAL-REPORT-DRAFT-ORIGINAL.md` de Dropbox

El archivo `docs/competition/FINAL-REPORT-DRAFT-ORIGINAL.md` **no se sube
a Dropbox** y no forma parte del paquete público.

- **Motivo:** es la copia de trabajo del borrador original y conserva en su
  línea 324 el identificador de correo y la dirección de correo retirados del paquete
  público en el punto 1. Subirlo reintroduciría en Dropbox los datos
  personales que esta revisión retiró.
- **Estado:** se conserva en la preparación local únicamente como referencia
  de trabajo y para el `diff` contra el original; no es un entregable.
- La única ocurrencia restante del nombre del proveedor de correo en la preparación está en este
  archivo (línea 324), por diseño y fuera del paquete subido.

## 4. Comprobación de coherencia cruzada (punto 4)

**Método:** texto del PDF regenerado extraído con `pdftotext` y comparado
con `README.md` y con todos los archivos `.md` de la preparación (el
borrador original queda fuera de la comparación por ser previo a las
correcciones; sus diferencias están documentadas en `CORRECTIONS.md`).

**Resultado: sin discrepancias.** Los valores coinciden en el PDF, en
`README.md` y en todos los documentos:

- **(a) Resultados:** privado puesto **4,005 de 7,142**, puntuación privada
  **0.13**; público puesto **3,402**, **0.17**; v1.0 privada **0.13**, v1.1
  privada **0.10**, v1.2 privada **0.10**, no seleccionada. Puntajes
  públicos: v0.8 0.06, v0.9 0.08, v1.0 0.17, v1.1 0.13, v1.2 0.13.
  Privados de los cinco envíos: v0.8 0.03, v0.9 0.03, v1.0 0.13, v1.1 0.10,
  v1.2 0.10. Top 3 privados: 0.22, 0.21, 0.21. Participación: 18,847
  inscritos, 71,720 envíos.
- **(b) Selección final:** **v1.0 + v1.1**, **2/2**, seleccionadas el 2 de
  diciembre de 2026 (14:47–14:48 CST) y verificadas el mismo día a las
  16:57 CST.
- **(c) Arquitectura:** Google ADK `LlmAgent`, **Gemma 4 31B QAT**, 5
  herramientas (`run_command`, `edit_file`, `write_file`, `get_status`,
  `submit_patch`), flujo **OBSERVE → REPRODUCE → EDIT → VERIFY → SUBMIT**,
  **sin** herramientas de grafos, **sin** recuperación semántica, **sin**
  sub-agentes.
- **(d) Limitaciones:** sin trayectorias reales ni telemetría por tarea,
  una sola evaluación por configuración, **12 h como límite de
  configuración, no causa demostrada**.

Comprobaciones adicionales:

- Las frases erróneas corregidas en la primera revisión siguen en
  0 ocurrencias en el MD, el HTML y el texto extraído del PDF.
- La discrepancia **0.24 frente a 0.29** del techo público sigue
  documentada como **sin resolver entre fuentes** en el §10, punto 5 del
  informe, en `FINDINGS.md` y en `CORRECTIONS.md`. No es una incoherencia
  entre los documentos de la preparación: todos la registran igual, como
  discrepancia entre fuentes externas.
- **No se corrigió ningún documento en el punto 4**: no se encontró
  ninguna discrepancia que corregir.

## 5. Nota sobre los saltos de página del PDF (para futuras regeneraciones)

El PDF se regeneró con **WeasyPrint 70.0** a partir de
`FINAL-REPORT.html` (generado por `build-final.py` desde
`FINAL-REPORT.md`): **22 páginas A4** (numeración de contenido 1–21 en el
pie de página), 568,204 bytes.

Los **10 encabezados h3** que inician página en el PDF regenerado,
recuperados del archivo HTML original del informe (archivo privado, conservado fuera del paquete entregable), son:

| Encabezado h3 | Página (pie del PDF) |
|---|---|
| 2.3 Fechas | 4 |
| 2.4 Qué se evalúa y cómo se puntúa | 5 |
| 2.5 Reglas relevantes para los envíos | 6 |
| 3.3 Configuración de generación | 8 |
| 3.5 Flujo de trabajo del agente | 9 |
| 4.2 Qué cambió entre versiones (auditoría) | 11 |
| 7.3 Limitaciones conocidas | 15 |
| 8.2 Archivos locales (evidencia de trabajo) | 17 |
| 8.3 GitHub (lectura, sin modificaciones) | 18 |
| Discrepancias entre fuentes | 21 |

Verificado en el texto extraído del PDF: cada uno de estos encabezados es
la primera línea de contenido de su página. Precisión: en el HTML original
no hay reglas `page-break-before` explícitas sobre estos encabezados (solo
las reglas genéricas `break-inside: avoid`); esta lista registra los
encabezados que efectivamente inician página en el PDF regenerado, para
reproducir la misma paginación en futuras regeneraciones.

## 6. Resumen de la revisión

| Punto | Estado |
|---|---|
| 1 — Retirada de datos personales del informe | Completado (por el agente anterior; verificado aquí: grep 0) |
| 2 — Nota de procedencia de la licencia | Completado; correo de autor corregido en esta revisión (§1.2) |
| 3 — Subida a Dropbox | Ver MANIFEST.md (carpeta `/VVC-ARGOS-documentacion/`, sin `FINAL-REPORT-DRAFT-ORIGINAL.md`) |
| 4 — Coherencia cruzada | Completado; sin discrepancias (§4) |

Pendiente de decisión expresa de Vladimir: la publicación del paquete y
la decisión sobre mantener Apache 2.0 (ver `LICENSE-NOTE.md` §4).
