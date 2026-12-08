# MANIFEST-PREPARATION — VVC ARGOS, archivos auxiliares y privados locales

- **Fecha:** 8 de diciembre de 2026 (CST)
- **Fase:** B — Correcciones documentales obligatorias (Orden Ejecutiva de Cierre Definitivo — VVC ARGOS). Fase A (inventario y control de integridad) completada y verificada el 8 de diciembre de 2026.
- **Fase F (8 de diciembre de 2026):** actualización controlada en Dropbox — respaldo local de las versiones del 5 dic 2026 en `_backup-2026-12-08/` (§6), subida de los 16 archivos modificados/nuevos y retirada del viejo `MANIFEST.md` de Dropbox (§3). Los hashes de las §2.2 y §2.3 quedaron verificados contra los bytes efectivamente almacenados en Dropbox.
- **Fase G (8 de diciembre de 2026):** informe de cierre y entrega — creación y subida de `CLOSURE-REPORT.md` (§7) y actualización de este manifiesto a FINAL v2.
- **Remediación H-01 / D1–D3:** 8 de diciembre de 2026 (entre la Fase D y la Fase E): retirada de rutas absolutas locales, del nombre de los directorios privados y del SHA-256 del borrador privado de este manifiesto; véase el §1 y el §5.
- **Alcance:** archivos auxiliares de trabajo local, fuentes privadas y originales excluidos de la entrega. Este manifiesto describe LO QUE NO FORMA PARTE DEL PAQUETE ENTREGABLE o lo que solo existe como apoyo local. NO debe usarse para comprobar archivos en Dropbox: los archivos aquí listados no están (o no están todos) en Dropbox, y comprobarlos contra Dropbox daría errores esperados.
- **Directorio:** carpeta local de preparación (privada; no forma parte del paquete entregable).
- **Estado:** FINAL v2 (Fase G, 8 de diciembre de 2026): re-verificado contra los bytes de Dropbox tras la actualización controlada. El respaldo local `_backup-2026-12-08/` (§6) conserva las versiones anteriores del 5 dic 2026. El informe de cierre `CLOSURE-REPORT.md` (§7) es entregable y se lista en `MANIFEST-DELIVERY.md`.
- **Manifiesto compañero:** `MANIFEST-DELIVERY.md` (solo archivos del paquete entregable de Dropbox). Este archivo (`MANIFEST-PREPARATION.md`) SÍ forma parte de la entrega final y por eso aparece listado en `MANIFEST-DELIVERY.md` con su hash.

## 1. Archivos PRIVADOS — excluidos de la entrega

Estos archivos contienen datos privados retirados del paquete público. Se conservan ÚNICAMENTE en privado. NO se suben a Dropbox, NO se publican, NO se modifican.

| Archivo | Ubicación | Tamaño (bytes) | SHA-256 (calculado 8 dic 2026) | Nota |
|---|---|---|---|---|
| docs/competition/FINAL-REPORT-DRAFT-ORIGINAL.md | copia de trabajo local en `preparation/docs/competition/` | 30016 | registrado únicamente en el registro privado de auditoría local (`_audit/INVENTORY-2026-12-08.md`) | Copia de trabajo del borrador original. Verificado byte-idéntico al original (mismo SHA-256, registrado únicamente en el registro privado de auditoría local). NO está en Dropbox (verificado en Fase A por listado recursivo completo y por búsqueda). NO forma parte de la entrega. |
| INFORME-ARGOS-GEMMA-4.md | original privado, conservado fuera de la preparación local | 30016 | registrado únicamente en el registro privado de auditoría local (`_audit/INVENTORY-2026-12-08.md`) | Original privado. NO se modifica ni se sube. No forma parte de la entrega. (Existe además el PDF original `INFORME-ARGOS-GEMMA-4.pdf`, que tampoco forma parte de la entrega.) |

Distinción explícita: lo entregable es la versión corregida `docs/competition/FINAL-REPORT.md` (listada en `MANIFEST-DELIVERY.md`); lo privado es el borrador original aquí listado. Ningún archivo de esta sección aparece en `MANIFEST-DELIVERY.md`, y ninguna referencia en este manifiesto implica que un archivo privado forme parte de la entrega.

**Confirmación Fase B (8 de diciembre de 2026):** el SHA-256 de ambos archivos de esta sección se re-verificó con `sha256sum` sobre los archivos locales y coincide con el valor registrado en Fase A (valor registrado únicamente en el registro privado de auditoría local, `_audit/INVENTORY-2026-12-08.md`; copia y original son byte-idénticos). La exclusión de `docs/competition/FINAL-REPORT-DRAFT-ORIGINAL.md` de la entrega queda reflejada sin ambigüedad también en `MANIFEST-DELIVERY.md` (sección «Excluido de la entrega»): no aparece en ninguna lista de checksums de entrega, no está en Dropbox (verificado en Fase A por listado recursivo completo y por búsqueda) y se conserva únicamente en privado, sin modificaciones.

## 2. Archivos auxiliares de trabajo local

### 2.1 Auditoría de esta fase

| Archivo | Tamaño | Nota |
|---|---|---|
| _audit/INVENTORY-2026-12-08.md | (véase disco) | Inventario completo de Dropbox con rutas, tamaños, SHA-256 calculados y comparación con el manifiesto y con local. Trabajo interno de la Fase A; NO se sube a Dropbox. |

### 2.2 Scripts de build (auxiliares locales; también entregados)

Los scripts de build son auxiliares de trabajo local, pero FUERON subidos a Dropbox el 5 dic 2026 y por eso aparecen TAMBIÉN en `MANIFEST-DELIVERY.md` con sus hashes verificados contra los bytes de Dropbox. Se listan aquí por su función auxiliar, no como exclusivos de preparación:

| Archivo | Función | SHA-256 (calculado sobre bytes de Dropbox, 8 dic 2026) |
|---|---|---|
| docs/competition/build-final.py | Adaptación del build script que lee `FINAL-REPORT.md` y genera HTML/PDF | 05ccf6fd7e6e7261b7d7de039a1e2de6ee924f2a85912b017eeeb61f51b0f817 |
| docs/competition/.build.py | Copia del build script original (referencia); un comentario que citaba el nombre de la carpeta privada del informe original se generalizó en la remediación H-01 (8 dic 2026); el código no cambió | 1a639186d0068aba10c32d4f0adbd50a23390001d2577b0e9e2e585b38f2f93a |

### 2.3 Archivo derivado intermedio (auxiliar; también entregado)

| Archivo | Función | SHA-256 (calculado sobre bytes de Dropbox, 8 dic 2026) |
|---|---|---|
| docs/competition/FINAL-REPORT.html | Intermedio de construcción del PDF (no es entregable final por sí mismo, pero fue subido a Dropbox el 5 dic 2026 y forma parte del paquete entregado tal como está) | 70cc49862205cf31bec18c3a5bef6574e0037c58c6194986cecfc2aaaa639d6e |

**Nota de remediación H-01 (8 dic 2026):** los hashes de `docs/competition/.build.py` (§2.2) y `docs/competition/FINAL-REPORT.html` (§2.3) se recalcularon sobre los archivos locales tras la remediación; quedaron **verificados en la Fase F (8 dic 2026)** contra los bytes efectivamente subidos a Dropbox (véase §6).

## 3. El viejo MANIFEST.md — referencia histórica, NO entregable

- El archivo `MANIFEST.md` (preparación local, 5 dic 2026, 9862 bytes, SHA-256 `e349c41d4b8ce294b743553bbc6f0e4b9ca28571bdca441986a768dd5050b4ef`) **NO se incluye en `MANIFEST-DELIVERY.md`**.
- Motivo: ese manifiesto mezcla dos ámbitos — lista 21 archivos de preparación local (incluido el archivo privado `FINAL-REPORT-DRAFT-ORIGINAL.md`, que no está en Dropbox) y no se lista a sí mismo, aunque sí está subido a Dropbox. Mantenerlo como manifiesto de entrega induciría a comprobar contra Dropbox un archivo que no existe allí.
- Decisión de la Fase A: se deja **intacto en local** como referencia histórica de la segunda revisión (5 dic 2026). No se modifica, no se elimina. Fue retirado de Dropbox y sustituido por los dos manifiestos nuevos (`MANIFEST-DELIVERY.md` y `MANIFEST-PREPARATION.md`) en la Fase F (actualización controlada de Dropbox, 8 dic 2026; véase §6).
- **Confirmación Fase B (8 de diciembre de 2026):** decisión confirmada sin cambios — el viejo `MANIFEST.md` queda intacto en local como referencia histórica y será retirado de Dropbox en la Fase F; `MANIFEST-DELIVERY.md` lo sustituye como manifiesto de entrega y este `MANIFEST-PREPARATION.md` lo acompaña como manifiesto de preparación.
- **Fase F (8 de diciembre de 2026):** viejo `MANIFEST.md` retirado de Dropbox (borrado confirmado por listado posterior; el archivo queda en el área «Deleted files» de Dropbox, recuperable, y su copia local intacta como referencia histórica). El paquete final en Dropbox ya no lo contiene.
- Advertencia: mientras el viejo `MANIFEST.md` siga en Dropbox, un `sha256sum -c MANIFEST.md` ejecutado contra el contenido de Dropbox dará 20 OK y 1 `FAILED open or read` (el archivo privado ausente). Ese fallo es ESPERADO y no indica corrupción: es la consecuencia documentada de la mezcla de ámbitos que esta fase resuelve. (Advertencia histórica: tras la Fase F el viejo `MANIFEST.md` ya no está en Dropbox, por lo que esa comprobación ya no aplica al paquete final.)

## 4. Qué NO está en este manifiesto

- Ningún archivo del paquete entregable se lista aquí como entregable; para el paquete entregable véase `MANIFEST-DELIVERY.md`.
- Este manifiesto no lista a `MANIFEST-DELIVERY.md` (el manifiesto de entrega no es un auxiliar de preparación) ni se lista a sí mismo.
- No se reproduce aquí ningún dato privado contenido en los archivos de la §1 (ni valores, ni identificadores, ni direcciones, ni hashes de archivos privados). La identidad de los archivos de la §1 se verifica únicamente contra el registro privado de auditoría local (`_audit/INVENTORY-2026-12-08.md`).

## 5. Cómo verificar

Los archivos de la §1 se verifican SOLO en local (nunca contra Dropbox). Los comandos de verificación y el valor esperado del SHA-256 están registrados únicamente en el registro privado de auditoría local (`_audit/INVENTORY-2026-12-08.md`); no se reproducen en este manifiesto (remediación H-01, 8 dic 2026).

Los archivos de las §2.2 y §2.3 se verifican contra `MANIFEST-DELIVERY.md` (hashes calculados sobre los bytes descargados de Dropbox).

## 6. Fase F — Respaldo local y estado final de la actualización controlada (8 dic 2026)

### 6.1 Respaldo local `_backup-2026-12-08/` (NO entregable)

Antes de subir nada, la Fase F descargó de Dropbox los bytes entonces vigentes (5 dic 2026) de los 14 archivos que iban a modificarse y los conservó en la carpeta local `preparation/_backup-2026-12-08/`, con la misma estructura de subdirectorios. Esta carpeta es **SOLO local**: no se sube a Dropbox, no se incluye en ningún manifiesto de entrega y no forma parte del paquete final. Contenido (14 archivos, tamaños idénticos a los del listado de Dropbox del 5 dic 2026):

- `README.md` (4684 bytes)
- `docs/architecture/ARCHITECTURE.md` (9055 bytes)
- `docs/competition/FINAL-REPORT.md` (34412 bytes)
- `docs/competition/FINAL-REPORT.html` (698517 bytes)
- `docs/competition/FINAL-REPORT.pdf` (568204 bytes)
- `docs/experiments/VERSION-HISTORY.md` (14467 bytes)
- `docs/experiments/EXPERIMENT-LOG.md` (13310 bytes)
- `docs/experiments/FINDINGS.md` (12636 bytes)
- `docs/governance/DECISIONS.md` (13897 bytes)
- `docs/governance/ROADMAP.md` (13838 bytes)
- `docs/evidence/EVIDENCE.md` (17039 bytes)
- `docs/competition/CORRECTIONS.md` (15187 bytes)
- `docs/competition/CHANGES-REVIEW-2.md` (9687 bytes)
- `docs/competition/.build.py` (5778 bytes)

Los dos manifiestos nuevos (`MANIFEST-DELIVERY.md` y `MANIFEST-PREPARATION.md`) no existían en Dropbox antes de la Fase F, por lo que no tienen respaldo en esta carpeta. El viejo `MANIFEST.md` no se respaldó aquí: su copia local intacta (`preparation/MANIFEST.md`, 9862 bytes) es byte-idéntica a la versión que estaba en Dropbox (mismo SHA-256 registrado en §3) y queda como referencia histórica.

### 6.2 Estado final de la Fase F

- Subidos (reemplazo) a `/VVC-ARGOS-documentacion/`: los 14 archivos del §6.1, con los contenidos corregidos/regenerados de las Fases B, remediación H-01/D1–D3 y E.
- Subidos (nuevos) a `/VVC-ARGOS-documentacion/`: `MANIFEST-DELIVERY.md` y este `MANIFEST-PREPARATION.md`.
- Retirado de Dropbox: el viejo `MANIFEST.md` (única eliminación de la fase; recuperable desde el área «Deleted files» de Dropbox).
- Verificación post-subida: los 14 archivos subidos se volvieron a descargar de Dropbox y sus SHA-256 coinciden con los locales (14/14 OK, byte-exactos); los hashes verificados quedaron consignados en `MANIFEST-DELIVERY.md`. Los 5 archivos sin cambios desde el 5 dic 2026 (véase `MANIFEST-DELIVERY.md`) no se tocaron y conservan sus tamaños.
- Inventario final de Dropbox tras la Fase F: 22 archivos en 8 carpetas; sin viejo `MANIFEST.md`; sin `FINAL-REPORT-DRAFT-ORIGINAL.md` (excluido, §1).
- `CLOSURE-REPORT.md` NO forma parte de esta fase: lo crea la Fase G y se sube después.

## 7. Fase G — Informe de cierre y entrega (8 dic 2026)

- La Fase G creó `CLOSURE-REPORT.md` (informe de cierre de la Orden Ejecutiva de Cierre Definitivo — VVC ARGOS, §§7.1–7.5: resultado ejecutivo, registro de cambios por archivo, matriz de pruebas, deuda clasificada P0–P3 y declaración de cierre) en la raíz de la preparación local y lo subió a `/VVC-ARGOS-documentacion/` como entregable.
- `CLOSURE-REPORT.md` SÍ forma parte del paquete entregable: aparece listado con su SHA-256 en `MANIFEST-DELIVERY.md` (FINAL v2), verificado contra los bytes efectivamente almacenados en Dropbox tras la subida (22/22 OK en la comprobación final de la Fase G).
- Este manifiesto (`MANIFEST-PREPARATION.md`) se actualizó a FINAL v2 con esta sección y se re-subió a Dropbox; su nueva entrada de checksum consta en `MANIFEST-DELIVERY.md`.
- Inventario final de Dropbox tras la Fase G: 23 archivos en 8 carpetas; sin viejo `MANIFEST.md`; sin el borrador original privado excluido (§1).
- Con la Fase G queda cerrada la Orden Ejecutiva; véase la declaración de cierre en `CLOSURE-REPORT.md` §7.5.
