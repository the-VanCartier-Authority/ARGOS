# MANIFEST-DELIVERY — VVC ARGOS, paquete entregable (Dropbox)

- **Fecha:** 8 de diciembre de 2026 (CST)
- **Fase:** B — Correcciones documentales obligatorias (Orden Ejecutiva de Cierre Definitivo — VVC ARGOS). Fase A (inventario y control de integridad) completada y verificada el 8 de diciembre de 2026.
- **Fase F (8 de diciembre de 2026):** actualización controlada en Dropbox — subida de los 16 archivos modificados/nuevos, retirada del viejo `MANIFEST.md` de Dropbox y re-verificación de todas las entradas contra los bytes efectivamente almacenados en Dropbox (21/21 OK; véase la nota de Fase F abajo).
- **Fase G (8 de diciembre de 2026):** informe de cierre y entrega — creación y subida de `CLOSURE-REPORT.md`, actualización de este manifiesto y de `MANIFEST-PREPARATION.md` a FINAL v2, y re-verificación de todas las entradas contra los bytes efectivamente almacenados en Dropbox (22/22 OK; véase la nota de Fase G abajo).
- **Remediación H-01 / D1–D3:** 8 de diciembre de 2026 (entre la Fase D y la Fase E): remediación de rutas locales privadas en los entregables (H-01), corrección de la localización en ROADMAP.md (D1), de la descripción de `agent.yaml` en FINAL-REPORT.md (D2), apéndice de Fase B en CORRECTIONS.md (D3) y armonización de una cita en FINDINGS.md (O1). Entradas de checksums actualizadas con hashes provisionales locales (véase la nota de remediación).
- **Alcance:** SOLO los archivos que realmente forman parte del paquete entregable de Dropbox (`/VVC-ARGOS-documentacion/`). Cada hash de este manifiesto se calculó sobre los bytes descargados de Dropbox en la Fase A (8 dic 2026), salvo el de `MANIFEST-PREPARATION.md` (véase nota abajo).
- **Estado:** FINAL v2 (Fase G, 8 de diciembre de 2026): todas las entradas re-verificadas contra los bytes efectivamente almacenados en Dropbox tras la subida final (22/22 OK). Ya no es borrador.
- **Manifiesto compañero:** `MANIFEST-PREPARATION.md` (archivos auxiliares y privados locales; NO es un archivo a comprobar contra Dropbox salvo su propia entrada aquí, porque SÍ se sube como parte de la entrega final).

## Cómo verificar

Descargar el contenido de `/VVC-ARGOS-documentacion/` conservando la estructura de subdirectorios, situarse en la raíz descargada y ejecutar:

```
sha256sum -c MANIFEST-DELIVERY.md
```

Todas las entradas deben dar OK. Las líneas de texto fuera de los bloques de código se ignoran con advertencia; eso es esperado.

## Nota sobre MANIFEST-PREPARATION.md (hash verificado en Fase F)

La entrada de `MANIFEST-PREPARATION.md` lleva el SHA-256 calculado sobre el archivo local una vez redactado. En la Fase A era `1fa1a58b007f5186f86b273fc0275dba5730d1f2387ebbd0b318136de9e4948c` (6508 bytes); la Fase B lo modificó (BORRADOR v2) y su hash se recalculó sobre el archivo local actualizado (véase la entrada de checksums siguiente). La Fase F lo modificó de nuevo (FINAL v1: §6 con el respaldo `_backup-2026-12-08/` y el estado final de la fase) y su entrada quedó actualizada con el hash del archivo subido a Dropbox: `eb39076a4f579d2650f07e619445134d446763e27f1f3a8deaaae0e8304f58a6` (12157 bytes), **verificado contra los bytes efectivamente almacenados en Dropbox** tras la subida final (véase la nota de Fase F abajo). La Fase G lo modificó de nuevo (FINAL v2: §7 con el informe de cierre) y su entrada quedó actualizada con el hash del archivo subido a Dropbox en la Fase G (véase la sección de checksums siguiente y la nota de Fase G).

## Nota sobre el viejo MANIFEST.md

El viejo `MANIFEST.md` (5 dic 2026) NO forma parte de este manifiesto de entrega ni del paquete final: mezclaba preparación local y entrega (incluía el archivo privado excluido y no se listaba a sí mismo). Se conserva intacto en local como referencia histórica (véase `MANIFEST-PREPARATION.md` §3) y fue retirado de Dropbox en la Fase F (8 dic 2026). Decisión confirmada sin cambios en la Fase B (8 dic 2026). Este manifiesto (`MANIFEST-DELIVERY.md`) lo sustituye como manifiesto de entrega y no se lista a sí mismo.

## Excluido de la entrega — FINAL-REPORT-DRAFT-ORIGINAL.md

El archivo privado `docs/competition/FINAL-REPORT-DRAFT-ORIGINAL.md` está **excluido de la entrega** y **no aparece en ninguna lista de checksums de este manifiesto**:

- **Ubicación privada (copia de trabajo local):** `preparation/docs/competition/FINAL-REPORT-DRAFT-ORIGINAL.md`.
- **Ubicación privada (original):** archivo original privado, conservado fuera de la preparación local; no se modifica ni se sube.
- **SHA-256 (ambos archivos, byte-idénticos):** registrado únicamente en el registro privado de auditoría local (`_audit/INVENTORY-2026-12-08.md`); no se reproduce en este manifiesto (remediación H-01, 8 dic 2026). Re-verificado con `sha256sum` sobre los archivos locales en la Fase B (8 dic 2026); coincide con el valor registrado en Fase A.
- **No está en Dropbox:** verificado en Fase A por listado recursivo completo y por búsqueda.
- **Se conserva únicamente en privado, sin modificaciones.** Lo entregable es la versión corregida `docs/competition/FINAL-REPORT.md` (listada arriba con su hash). Véase `MANIFEST-PREPARATION.md` §1, donde consta la misma exclusión con su referencia histórica.

## Nota de la Fase B — entradas pendientes de re-verificación en Fase F

La Fase B (8 dic 2026) modificó el contenido local de 8 archivos de este manifiesto (correcciones documentales obligatorias); sus entradas de checksums **siguen llevando los hashes de Fase A calculados sobre los bytes descargados de Dropbox** y, por tanto, ya no coinciden con los archivos locales. La Fase F deberá sustituir esas entradas por los hashes de los bytes efectivamente subidos a Dropbox tras la subida final. Archivos afectados: `README.md`, `docs/architecture/ARCHITECTURE.md`, `docs/competition/FINAL-REPORT.md`, `docs/experiments/VERSION-HISTORY.md`, `docs/experiments/EXPERIMENT-LOG.md`, `docs/experiments/FINDINGS.md`, `docs/governance/DECISIONS.md`, `docs/governance/ROADMAP.md`. Además, `docs/competition/FINAL-REPORT.pdf` y `docs/competition/FINAL-REPORT.html` se regenerarán en la Fase E a partir del `FINAL-REPORT.md` corregido, por lo que sus entradas también cambiarán en Fase F. La entrada de `MANIFEST-PREPARATION.md` es la única actualizada en esta fase (hash provisional local recalculado; véase la nota siguiente).

**Remediación H-01 / D1–D3 (8 dic 2026, entre Fase D y Fase E):** se recalcularon sobre los archivos locales y se actualizaron en este manifiesto las entradas de `docs/competition/CHANGES-REVIEW-2.md`, `docs/competition/CORRECTIONS.md`, `docs/competition/FINAL-REPORT.md`, `docs/competition/FINAL-REPORT.html`, `docs/competition/.build.py`, `docs/evidence/EVIDENCE.md`, `docs/experiments/EXPERIMENT-LOG.md`, `docs/experiments/FINDINGS.md`, `docs/experiments/VERSION-HISTORY.md`, `docs/governance/DECISIONS.md`, `docs/governance/ROADMAP.md` y `MANIFEST-PREPARATION.md`. Esos hashes son **provisionales** hasta la re-verificación de Fase F contra los bytes efectivamente subidos a Dropbox. Las entradas de `README.md` y `docs/architecture/ARCHITECTURE.md` siguen llevando los hashes de Fase A (bytes de Dropbox) y se actualizarán en Fase F. `docs/competition/FINAL-REPORT.pdf` no se modificó en esta remediación — su regeneración corresponde a la Fase E — y su entrada sigue siendo el hash de Fase A.

**Fase E (8 dic 2026, regeneración y pruebas):** se ampliaron en `docs/evidence/EVIDENCE.md` (§7, punto 4) y `docs/experiments/VERSION-HISTORY.md` (§2, v0.9→v1.0 y v1.0→v1.1) la enumeración de la descripción desactualizada de `agent.yaml` a «v1.0, v1.1 y v1.2» (D2); se regeneraron `docs/competition/FINAL-REPORT.html` (con `build-final.py` y los 10 saltos h3 documentados en `CHANGES-REVIEW-2.md` §5; 21 secciones, byte-idéntico al espejo manual de la remediación) y `docs/competition/FINAL-REPORT.pdf` (WeasyPrint 70.0; 22 págs. A4, 568,607 bytes). Se actualizaron en este manifiesto con hashes **provisionales locales** las entradas de `README.md`, `docs/architecture/ARCHITECTURE.md`, `docs/evidence/EVIDENCE.md`, `docs/experiments/VERSION-HISTORY.md` y `docs/competition/FINAL-REPORT.pdf` (la entrada de `FINAL-REPORT.html` ya coincidía: la regeneración produjo bytes idénticos al espejo manual). **Todos los hashes actualizados en Fase E son provisionales hasta la re-verificación de Fase F contra los bytes efectivamente subidos a Dropbox**; la comprobación local `sha256sum -c` sobre este manifiesto debe dar OK en las 21 entradas con los archivos locales actuales.

**Fase F (8 dic 2026, actualización controlada en Dropbox):** se subieron a `/VVC-ARGOS-documentacion/` los 16 archivos modificados/nuevos (los 14 archivos de contenido de las Fases B, remediación H-01/D1–D3 y E + `MANIFEST-DELIVERY.md` y `MANIFEST-PREPARATION.md`) y se retiró el viejo `MANIFEST.md` de Dropbox. Antes de subir, se respaldaron en local (`preparation/_backup-2026-12-08/`, solo local, no entregable) los bytes del 5 dic 2026 de los 14 archivos modificados. Tras la subida, los 14 archivos se volvieron a descargar de Dropbox y sus SHA-256 coinciden con los locales (14/14 OK, byte-exactos); las entradas de checksums de este manifiesto, que ya llevaban los hashes locales provisionales, quedan por tanto **verificadas contra los bytes efectivamente almacenados en Dropbox**. La entrada de `MANIFEST-PREPARATION.md` se actualizó con el hash del archivo subido (`eb39076a4f579d2650f07e619445134d446763e27f1f3a8deaaae0e8304f58a6`, 12157 bytes), verificado por descarga de Dropbox. Los 5 archivos sin cambios desde el 5 dic 2026 conservan sus entradas de Fase A (hashes de bytes de Dropbox). Comprobación final: `sha256sum -c MANIFEST-DELIVERY.md` contra los bytes descargados de Dropbox da **21/21 OK**. El paquete final en Dropbox tiene 22 archivos (21 entradas de este manifiesto + este propio manifiesto, que no se lista a sí mismo).

**Fase G (8 de diciembre de 2026, informe de cierre y entrega):** se creó `CLOSURE-REPORT.md` (informe de cierre de la Orden Ejecutiva, §§7.1–7.5) y se subió a `/VVC-ARGOS-documentacion/`; su entrada de checksum se añadió a este manifiesto con el hash de los bytes efectivamente almacenados en Dropbox (véase la entrada siguiente). Este manifiesto y `MANIFEST-PREPARATION.md` se actualizaron a FINAL v2 y se re-subieron a Dropbox. La entrada de `MANIFEST-PREPARATION.md` se actualizó con el hash del archivo subido en Fase G (véase la sección de checksums siguiente). Comprobación final: `sha256sum -c MANIFEST-DELIVERY.md` contra los bytes descargados de Dropbox da **22/22 OK**. El paquete final en Dropbox tiene 23 archivos (22 entradas de este manifiesto + este propio manifiesto, que no se lista a sí mismo).

## Checksums — archivos entregables (hashes calculados sobre los bytes descargados de Dropbox, 8 dic 2026)

```
2e52e043aff2bc0e4bbc61a37e482fd779eaa5c4579915902c043264acd16c7b  ./CLOSURE-REPORT.md
2197862788a4c8024e05ed4e1d3d452ab3aebbece07e6f1b5e73d69db6720af2  ./README.md
14bd0d82aa4aa953e1c8c55d23095ecc664a18e186756877a8d1085f768a552b  ./assets/argos-architecture.svg
777224f75cec8b1aa8bbc3a39ca1d8e2f2f3f87a5a754e89990df8d19fdccb3c  ./docs/architecture/ARCHITECTURE.md
cf5fc6e41a62fd92a78e645792a255dcf66a2203690df28aecc663c70dba7312  ./docs/competition/CHANGES-REVIEW-2.md
c26668c447f9efa826bd1c26b42b8db7cb2c023cb6df7e6cb39d53372ee3c511  ./docs/competition/CORRECTIONS.md
f66a64725c4062e460f326e1358e7fbfe0615067f66241f1b1cd268d9fb932cd  ./docs/competition/FINAL-REPORT.md
c47dd2ac4cbe85c91cead74f8390b8269695a964daba006eaf8ef76b8a63d8e2  ./docs/competition/FINAL-REPORT.pdf
70cc49862205cf31bec18c3a5bef6574e0037c58c6194986cecfc2aaaa639d6e  ./docs/competition/FINAL-REPORT.html
05ccf6fd7e6e7261b7d7de039a1e2de6ee924f2a85912b017eeeb61f51b0f817  ./docs/competition/build-final.py
1a639186d0068aba10c32d4f0adbd50a23390001d2577b0e9e2e585b38f2f93a  ./docs/competition/.build.py
e1892dff89cfd321626a089994538bf6371075913b047d6931bd43d41de3a652  ./docs/competition/assets/banner-institucional.png
492ca4cf8181522de17834ce4e67afbe69f400e69d64c5e4d8d2ae3960edc716  ./docs/competition/assets/vca-banner.png
0dde2ed6e24ba69b5b7b2c4ba35502ab881ca67d7b24c2a20745d295c372cf97  ./docs/competition/assets/vca-icon.png
f5d0d5dbcc4fc3593c259a6ce9c4e0e9d8425a27a68ad5104b0df63e66b80833  ./docs/evidence/EVIDENCE.md
a380a041c4b67f3ce66754d46cc17d87fb79a0645f8871b60f5e29069925ac60  ./docs/experiments/EXPERIMENT-LOG.md
54788b939302b50457833e3130b89c18574b8a2e8b751dbd59b6e24692e72803  ./docs/experiments/FINDINGS.md
0590de098afba524e716f5eb6380c58538e9827e049d49023102dbbfe22454a7  ./docs/experiments/VERSION-HISTORY.md
7faa81478ee723237dfa4f4452fa1d6f1b44b41090241756021c6c846a7a3cd2  ./docs/governance/DECISIONS.md
1ef05c884e4b570338f8f461955c9136b2318c522a50c088643712ebbfc3fbf0  ./docs/governance/LICENSE-NOTE.md
feb980d9bce66475ffb443adefd58973f8b575426de1fe87da35b51cbe699328  ./docs/governance/ROADMAP.md
```

## Checksums — manifiesto de preparación (hash verificado contra bytes de Dropbox, Fase F; véase nota arriba)

```
2242840607d39d35ac92a0d57f6547806881da9782243b00fdbccc4c79a44db1  ./MANIFEST-PREPARATION.md
```

## Resumen

- **Entradas en este manifiesto:** 22 (21 archivos verificados en Dropbox + `MANIFEST-PREPARATION.md` verificado contra los bytes de Dropbox en la Fase G + `CLOSURE-REPORT.md` verificado contra los bytes de Dropbox en la Fase G).
- **Archivos verificados contra Dropbox en Fase G:** 22/22 OK (hash Dropbox = hash local, 0 discrepancias; comprobación por descarga y `sha256sum -c` el 8 dic 2026).
- **Total de archivos del paquete final en Dropbox tras la Fase G:** 23 (los 22 de este manifiesto + este propio `MANIFEST-DELIVERY.md`, que no se lista a sí mismo). El viejo `MANIFEST.md` fue retirado de Dropbox en la Fase F; el borrador original privado excluido sigue sin estar en Dropbox (véase la sección «Excluido de la entrega» arriba).
- **Excluido de la entrega:** el archivo privado `docs/competition/FINAL-REPORT-DRAFT-ORIGINAL.md` NO aparece en ninguna lista de checksums de este manifiesto y NO está en Dropbox (véase la sección «Excluido de la entrega» arriba, `MANIFEST-PREPARATION.md` §1 y `_audit/INVENTORY-2026-12-08.md` §2f). Exclusión confirmada y re-verificada (hash local) en la Fase B.
